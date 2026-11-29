#pragma once
#include <filesystem>

namespace cycode {
// Machine-wide standalone Core state belongs to the invoking user's data area.
// Existing per-user installs and official portables retain <root>/data.
std::filesystem::path coreDataDirectory(const std::filesystem::path& installation);
}
