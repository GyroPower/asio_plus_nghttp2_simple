from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout


class server_client_recepie(ConanFile):
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeToolchain", "CMakeDeps"

    def requirements(self):
        self.requires("openssl/3.6.3")
        self.requires("asio/1.38.0")
        self.requires("libnghttp2/1.68.1")

    def configure(self):
        self.options["libnghttp2/1.68.1"].with_app = True

    def build(self):
        cmake = CMake(self)
        cmake.configure()

    def layout(self):
        cmake_layout(self)
