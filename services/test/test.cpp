#include "test.hpp"
#include "logger.hpp"
#include <filesystem>

test_web_app::test_web_app(std::string doc_root) {
  if (doc_root != "")
    this->m_doc_root = doc_root;

  DebugLog::logClassStatus(DebugLog::LOG_INFO, "Service Build");

  this->m_urls.insert({"/home", test_web_app::home});
}

std::string test_web_app::m_get_static(std::string doc_req) {

  std::filesystem::path file_path = this->m_doc_root + doc_req;

  if (fs::exists(file_path)) {
    return file_path.string();
  }

  return "";
}

std::string test_web_app::invoke_cb(std::string path) {
  DebugLog::logClassStatus(DebugLog::LOG_INFO, "Path Service url: " + path);
  std::string new_path(path.begin(), path.end() - 1);

  std::string url_response = "";
  if (this->m_urls.find(new_path) != this->m_urls.end()) {
    url_response = this->m_urls.at(new_path)(this->m_doc_root);

  } else {
    url_response = this->m_get_static(new_path);
  }
  return url_response;
}
