import shutil
import subprocess
from pathlib import Path


def build_make_release():
    build_dir = Path(__file__).resolve().parent / "build" / "Release"
    make_command = ["make", "-C", str(build_dir)]

    result = subprocess.run(make_command, capture_output=False, text=True)

    if result.returncode == 0:
        print("-- make success")

    else:
        print("-- make failed")


build_make_release()
