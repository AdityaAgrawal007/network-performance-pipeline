import os
import subprocess


def run_ping(target):
    output_dir = "raw_data/ping/"
    os.makedirs(output_dir, exist_ok=True)
    log_path = os.path.join(output_dir, f"{target}.log")
    command = ["ping", "-i", "10", "-D", target]
    with open(log_path, "a") as file:
        subprocess.run(command, stdout=file, stderr=subprocess.STDOUT)
