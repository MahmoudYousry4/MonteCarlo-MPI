import numpy as np
from mpi4py import MPI
import time
import argparse


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    parser = argparse.ArgumentParser()
    parser.add_argument("--points", type=int, default=100000)
    args = parser.parse_args()

    total_points = args.points

    image = np.load("data/sample/sample_image.npy")
    height, width = image.shape

    exact_area = int(np.sum(image))

    # Divide points among MPI processes
    points_per_rank = total_points // size
    remainder = total_points % size

    local_points = points_per_rank + (1 if rank < remainder else 0)

    comm.Barrier()
    start_time = MPI.Wtime()

    # Each process generates its own random points
    rng = np.random.default_rng(42 + rank)

    x = rng.integers(0, width, size=local_points)
    y = rng.integers(0, height, size=local_points)

    local_hits = int(np.count_nonzero(image[y, x] == 1))

    # Combine hits from all processes
    total_hits = comm.reduce(local_hits, op=MPI.SUM, root=0)

    local_elapsed = MPI.Wtime() - start_time

    max_elapsed = comm.reduce(
        local_elapsed,
        op=MPI.MAX,
        root=0
    )

       
               
      

    if rank == 0:
        estimated_area = (total_hits / total_points) * (width * height)
        error = abs(estimated_area - exact_area)
        error_percentage = (error / exact_area) * 100

        print("=== MPI Monte Carlo Results ===")
        print(f"Number of MPI processes: {size}")
        print(f"Image size: {width} x {height}")
        print(f"Number of random points: {total_points}")
        print(f"Points inside black shape: {total_hits}")
        print(f"Estimated area: {estimated_area:.2f}")
        print(f"Exact area: {exact_area}")
        print(f"Absolute error: {error:.2f}")
        print(f"Error percentage: {error_percentage:.4f}%")
        print(f"Execution time: {max_elapsed:.6f} seconds")


if __name__ == "__main__":
    main()