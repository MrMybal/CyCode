#include "Internal.h"
#include <cymcp/insight.hpp>
#include <limits>

namespace cycode::automation {
namespace {
std::string discoveryName(const std::string& name) {
    if (name.find('.') != std::string::npos) return name;
    if (name.starts_with("core_job_")) return "jobs." + name.substr(9);
    if (name.starts_with("cy_")) return "runtime." + name.substr(3);
    const auto separator = name.find('_');
    if (separator == std::string::npos) return "core." + name;
    return name.substr(0, separator) + "." + name.substr(separator + 1);
}
cymcp::Operation forwardingOperation(const Json& definition, std::string name,
                                    std::function<Json(const Json&, const cymcp::CallContext&)> handler) {
    cymcp::Operation result;
    result.name = std::move(name);
    result.description = definition.value("description", "");
    result.input_schema = definition.at("inputSchema");
    result.output_schema = definition.value("outputSchema", Json::object());
    result.read_only = definition.value("annotations", Json::object()).value("readOnlyHint", false);
    result.handler = std::move(handler);
    return result;
}
}

std::string canonicalToolName(const std::string& name) {
    if (name.starts_with("runtime.")) return "cy_" + name.substr(8);
    if (name.starts_with("jobs.")) return "core_job_" + name.substr(5);
    const auto separator = name.find('.');
    if (separator == std::string::npos) return name;
    auto result = name;
    result[separator] = '_';
    return result;
}

struct DiscoveryView::Impl {
    std::shared_ptr<cymcp::Registry> source, view;
    std::mutex mutex;
    std::uint64_t revision = std::numeric_limits<std::uint64_t>::max();
    std::map<std::string, Json> definitions;

    explicit Impl(std::shared_ptr<cymcp::Registry> registry)
        : source(std::move(registry)), view(std::make_shared<cymcp::Registry>(cymcp::Policy::allow_all())) {}

    void refresh() {
        CYMCP_INSIGHT_SCOPE("CyCode.Automation/DiscoveryRefresh");
        std::lock_guard lock(mutex);
        const auto observed = source->revision();
        if (revision == observed) return;
        const auto catalogue = source->catalogue();
        std::map<std::string, Json> next;
        for (const auto& operation : *catalogue) {
            const auto name = discoveryName(operation.at("name"));
            if (!next.emplace(name, operation).second)
                throw cymcp::Error("InvalidState", "Conflicting categorized operation names");
        }
        for (const auto& [name, definition] : definitions)
            if (!next.contains(name)) view->remove(name);
        for (const auto& [name, definition] : next) {
            const auto previous = definitions.find(name);
            if (previous != definitions.end() && previous->second == definition) continue;
            auto operation = forwardingOperation(definition, name,
                [registry = source, original = definition.at("name").get<std::string>()]
                (const Json& parameters, const cymcp::CallContext& context) {
                    // This is the original registry's invocation, including its current policy.
                    return registry->invoke(original, parameters, context);
                });
            operation.description += " Canonical ID: " + definition.at("name").get<std::string>() + ".";
            if (previous == definitions.end()) view->add(std::move(operation));
            else view->replace(std::move(operation));
        }
        definitions = std::move(next);
        // A concurrent source change causes another refresh at the next request boundary.
        revision = observed;
    }
};

DiscoveryView::DiscoveryView(std::shared_ptr<cymcp::Registry> source)
    : impl_(std::make_shared<Impl>(std::move(source))) { impl_->refresh(); }
std::shared_ptr<cymcp::Registry> DiscoveryView::tools() const { return impl_->view; }
std::shared_ptr<const cymcp::Registry> DiscoveryView::compatible(std::shared_ptr<const cymcp::Registry> gateway) const {
    auto exposed = std::make_shared<cymcp::Registry>(cymcp::Policy::allow_all());
    for (const auto& definition : *gateway->catalogue()) {
        const auto operation = definition.at("name").get<std::string>();
        exposed->add(forwardingOperation(definition, operation,
            [state = impl_, gateway, operation](const Json& parameters, const cymcp::CallContext& context) {
                state->refresh();
                auto input = parameters;
                if ((operation == "cy_tools_describe" || operation == "cy_tools_call") &&
                    input.contains("name") && input.at("name").is_string()) {
                    const auto name = input.at("name").get<std::string>();
                    // Keep the historical underscore calls without duplicating discovery rows.
                    if (name.find('.') == std::string::npos) input["name"] = discoveryName(name);
                }
                return gateway->invoke(operation, input, context);
            }));
    }
    return exposed;
}
} // namespace cycode::automation
