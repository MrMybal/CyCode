#include "Internal.h"
#include <cycode/Paths.h>
#include <cymcp/insight.hpp>
#include <algorithm>
#include <array>

namespace cycode::automation {
namespace {
std::string fileUri(const std::filesystem::path& path) {
    const auto text = pathUtf8(std::filesystem::absolute(path).lexically_normal());
    std::string uri = "file://";
    if (text.empty() || (text.front() != '/' && text.front() != '\\')) uri += '/';
    constexpr char hex[] = "0123456789ABCDEF";
    for (unsigned char c : text) {
        if (c == '\\') c = '/';
        if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9') ||
            c == '/' || c == ':' || c == '-' || c == '_' || c == '.' || c == '~') uri += static_cast<char>(c);
        else { uri += '%'; uri += hex[c >> 4]; uri += hex[c & 15]; }
    }
    return uri;
}
struct TextSnapshot {
    std::filesystem::path file;
    std::uintmax_t size;
    std::filesystem::file_time_type modified;
    std::mutex mutex;
    std::shared_ptr<const std::string> bytes;

    TextSnapshot(std::filesystem::path path, std::size_t maximum) : file(std::filesystem::canonical(path)) {
        if (!std::filesystem::is_regular_file(file))
            throw cymcp::Error("InvalidDocumentation", "Documentation resources must be regular text files");
        size = std::filesystem::file_size(file);
        if (!maximum || size > maximum)
            throw cymcp::Error("InvalidDocumentation", "Documentation resource exceeds its host-selected limit");
        modified = std::filesystem::last_write_time(file);
    }
    std::string read(std::size_t offset, std::size_t length, const cymcp::CallContext& context) {
        CYMCP_INSIGHT_SCOPE("CyCode.Automation/DocumentationRead");
        context.cancellation.check();
        std::lock_guard lock(mutex);
        if (!bytes) {
            auto unchanged = [&] {
                return std::filesystem::file_size(file) == size && std::filesystem::last_write_time(file) == modified;
            };
            if (!unchanged()) throw cymcp::Error("DocumentationChanged", "Restart the host to publish a changed documentation snapshot");
            std::ifstream input(file, std::ios::binary);
            if (!input) throw cymcp::Error("DocumentationUnavailable", "Cannot open the selected documentation resource");
            std::string text;
            text.reserve(static_cast<std::size_t>(size));
            std::array<char, 65536> buffer;
            while (text.size() < size) {
                context.cancellation.check();
                const auto count = static_cast<std::streamsize>(std::min<std::uintmax_t>(buffer.size(), size - text.size()));
                input.read(buffer.data(), count);
                if (input.gcount() != count) throw cymcp::Error("DocumentationChanged", "Documentation snapshot changed while reading");
                text.append(buffer.data(), static_cast<std::size_t>(count));
            }
            if (!unchanged() || input.peek() != std::char_traits<char>::eof())
                throw cymcp::Error("DocumentationChanged", "Documentation snapshot changed while reading");
            try { (void)Json(text).dump(); }
            catch (const Json::exception&) { throw cymcp::Error("InvalidDocumentation", "Documentation resources must contain valid UTF-8 text"); }
            bytes = std::make_shared<const std::string>(std::move(text));
        }
        return offset < bytes->size() ? bytes->substr(offset, length) : std::string{};
    }
};
}

void configureDocumentation(Options& options, const std::filesystem::path& index) {
    const auto config = readJson(index, 4 * 1024 * 1024);
    if (config.value("format", "") != "cycode-documentation-index/1" || !config.contains("entries") ||
        !config.at("entries").is_array() || config.at("entries").size() > 1024)
        throw cymcp::Error("InvalidDocumentation", "Choose a cycode-documentation-index/1 configuration");
    std::vector<cymcp::DocumentationLink> links;
    std::vector<DocumentationSource> sources;
    for (const auto& entry : config.at("entries")) {
        cymcp::DocumentationLink link;
        link.id = entry.at("id"); link.title = entry.at("title"); link.uri = entry.at("uri");
        link.kind = entry.value("kind", "app"); link.format = entry.value("format", "link");
        link.mime_type = entry.value("mimeType", ""); link.description = entry.value("description", "");
        link.language = entry.value("language", ""); link.version = entry.value("version", "");
        links.push_back(link);
        if (entry.contains("file")) {
            auto file = utf8Path(entry.at("file").get<std::string>());
            if (file.is_relative()) file = std::filesystem::absolute(index).parent_path() / file;
            const auto maximum = entry.value("maximumBytes", std::size_t(4 * 1024 * 1024));
            if (!maximum || maximum > 32 * 1024 * 1024)
                throw cymcp::Error("InvalidDocumentation", "Text documentation limit must be between 1 byte and 32 MiB");
            sources.push_back({link, file.lexically_normal(), maximum});
        }
    }
    // Validate SDK metadata before changing an already configured Options value.
    auto gatewayOptions = options.gateway;
    gatewayOptions.documentation = links;
    cymcp::ToolGateway checked(std::make_shared<cymcp::Registry>(cymcp::Policy::allow_all()), gatewayOptions);
    options.gateway.documentation = std::move(links);
    options.documentationSources = std::move(sources);
}

void configureDefaultDocumentation(Options& options, const std::filesystem::path& documentation) {
    cymcp::DocumentationLink ai;
    ai.id = "ai-guide"; ai.title = "CyCodeCore AI guide"; ai.kind = "ai";
    ai.uri = fileUri(documentation / "DocAI.md"); ai.format = "markdown";
    ai.mime_type = "text/markdown"; ai.language = "en"; ai.version = CYCODE_DISTRIBUTION_VERSION;
    std::vector<cymcp::DocumentationLink> links{ai};
    std::vector<DocumentationSource> sources;
    if (std::filesystem::is_regular_file(documentation / "DocAI.md")) sources.push_back({ai, documentation / "DocAI.md"});
    for (const auto* language : {"en", "fr"}) {
        cymcp::DocumentationLink manual;
        manual.id = std::string("manual-") + language; manual.title = std::string("CyCodeCore manual (") + language + ")";
        manual.uri = fileUri(documentation / "Documentation.html") + "#/" + language + "/overview";
        manual.format = "cydoc"; manual.mime_type = "text/html"; manual.language = language;
        manual.version = CYCODE_DISTRIBUTION_VERSION; links.push_back(std::move(manual));
    }
    options.gateway.documentation = std::move(links);
    options.documentationSources = std::move(sources);
}

void registerDocumentation(const Options& options, const std::shared_ptr<cymcp::ResourceRegistry>& resources) {
    for (const auto& selected : options.documentationSources) {
        const auto found = std::find_if(options.gateway.documentation.begin(), options.gateway.documentation.end(),
            [&](const auto& link) { return link.id == selected.link.id && link.uri == selected.link.uri; });
        if (found == options.gateway.documentation.end())
            throw cymcp::Error("InvalidDocumentation", "A documentation resource must belong to the configured index");
        auto snapshot = std::make_shared<TextSnapshot>(selected.file, selected.maximumBytes);
        cymcp::Resource resource;
        resource.uri = selected.link.uri; resource.name = selected.link.title;
        resource.description = "Explicit host-selected documentation; content is loaded only on first read";
        resource.mime_type = selected.link.mime_type.empty() ? "text/plain" : selected.link.mime_type;
        resource.size = static_cast<std::size_t>(snapshot->size); resource.cache_ttl = options.cacheTtl;
        resource.read = [snapshot](std::size_t offset, std::size_t length, const cymcp::CallContext& context) {
            return snapshot->read(offset, length, context);
        };
        resources->add(std::move(resource));
    }
}
} // namespace cycode::automation
