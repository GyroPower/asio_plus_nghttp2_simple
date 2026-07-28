import subprocess
import shutil
from pathlib import Path


# Build to use with ninja and clang
def run_process():
    command_conan = [
        "conan",
        "install",
        ".",
        "--build=missing",
        "-pr=clang_relCpp23",
    ]

    result = subprocess.run(command_conan, capture_output=False, text=True)

    if result.returncode == 0:
        print("--conan config done")
    else:
        print("--conan failed")
        return

    script_dir = Path(__file__).resolve().parent

    build_dir = script_dir / "build" / "Release"

    command = [
        "cmake",
        "-G",
        "Unix Makefiles",
        "-B",
        str(build_dir),
        "-DCMAKE_BUILD_TYPE=Release",
        "-DCMAKE_C_COMPILER=clang",
        "-DCMAKE_CXX_COMPILER=clang++",
        "-DCMAKE_CXX_STANDARD=23",
        "-DCMAKE_EXPORT_COMPILE_COMMANDS=On",
        "-DCMAKE_TOOLCHAIN_FILE=build/Release/generators/conan_toolchain.cmake",
    ]

    result = subprocess.run(command, capture_output=False, text=True)

    if result.returncode == 0:
        print("--cmake config done")
    else:
        print("--cmake failed")
        return

    # Copy compile_commands.json to root for clangd
    source = Path(build_dir / "compile_commands.json")

    if source.exists():
        destination = script_dir / source.name
        _ = shutil.copy2(source, destination)
        source.unlink(missing_ok=True)


run_process()
