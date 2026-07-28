#ifndef _TEST_HPP_
#define _TEST_HPP_
#include <filesystem>
#include <functional>
#include <map>
#include <string>

namespace fs = std::filesystem;
class test_web_app {
private:
  std::map<std::string, std::function<std::string(std::string)>> m_urls;
  std::string m_doc_root = "views";

  std::string m_get_static(std::string doc_req);

public:
  test_web_app(std::string doc_root = "");
  std::string m_get_doc_root();

  std::string invoke_cb(std::string path);

  static std::string home(std::string doc_root) {
    std::filesystem::path file_path = doc_root + "/home.html";

    if (fs::exists(file_path))
      return file_path.string();

    return "";
  }
};

#endif
