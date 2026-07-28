import subprocess


def run_process():
    command_h2load = [
        "h2load",
        "-n",
        "1000000",
        "-c",
        "100",
        "-m",
        "40",
        "-t",
        "4",
        "https://localhost:8082/home",
    ]

    result = subprocess.run(command_h2load, capture_output=False, text=True)

    if result.returncode == 0:
        print("Success")


run_process()
