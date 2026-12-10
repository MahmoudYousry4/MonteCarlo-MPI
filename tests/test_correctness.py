import subprocess
import sys
import re

NUM_POINTS = 100000
MAX_ERROR_PERCENT = 1.0


def run_command(command):
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )
    print(result.stdout)
    return result.stdout


def get_error(output):
    match = re.search(r"Error percentage:\s*([\d.]+)%", output)

    if not match:
        raise ValueError("Could not find error percentage in output")

    return float(match.group(1))


def main():
    print("=== Serial Correctness Test ===")

    serial_output = run_command([
        sys.executable,
        "serial_monte_carlo.py",
        "--points",
        str(NUM_POINTS)
    ])

    print("=== MPI Correctness Test ===")

    mpi_output = run_command([
        "mpirun",
        "--oversubscribe",
        "--host",
        "node0,node1,node2",
        "-np",
        "2",
        sys.executable,
        "mpi_monte_carlo.py",
        "--points",
        str(NUM_POINTS)
    ])

    serial_error = get_error(serial_output)
    mpi_error = get_error(mpi_output)

    print("=== Correctness Summary ===")
    print(f"Serial error: {serial_error:.4f}%")
    print(f"MPI error: {mpi_error:.4f}%")

    if serial_error <= MAX_ERROR_PERCENT and mpi_error <= MAX_ERROR_PERCENT:
        print("PASS: Both implementations are within the accepted error.")
    else:
        print("FAIL: At least one implementation exceeded the error limit.")


if __name__ == "__main__":
    main()