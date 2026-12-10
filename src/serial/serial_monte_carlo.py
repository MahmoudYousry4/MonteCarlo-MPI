import numpy as np
import time
import argparse


def estimate_area(image, num_points):
    height, width = image.shape

    # Generate random points
    rng = np.random.default_rng(42)

    x = rng.integers(0, width, size=num_points)
    y = rng.integers(0, height, size=num_points)

    # Check whether each point is inside the black shape
    hits = image[y, x] == 1

    hit_count = np.count_nonzero(hits)

    # Monte Carlo area estimation
    total_pixels = width * height
    estimated_area = (hit_count / num_points) * total_pixels

    return estimated_area, hit_count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--points", type=int, default=100000)
    args = parser.parse_args()

    image = np.load("data/sample/sample_image.npy")

    exact_area = int(np.sum(image))

    start_time = time.perf_counter()

    estimated_area, hits = estimate_area(image, args.points)

    end_time = time.perf_counter()

    error = abs(estimated_area - exact_area)
    error_percentage = (error / exact_area) * 100

    print("=== Serial Monte Carlo Results ===")
    print(f"Image size: {image.shape[1]} x {image.shape[0]}")
    print(f"Number of random points: {args.points}")
    print(f"Points inside black shape: {hits}")
    print(f"Estimated area: {estimated_area:.2f}")
    print(f"Exact area: {exact_area}")
    print(f"Absolute error: {error:.2f}")
    print(f"Error percentage: {error_percentage:.4f}%")
    print(f"Execution time: {end_time - start_time:.6f} seconds")


if __name__ == "__main__":
    main()