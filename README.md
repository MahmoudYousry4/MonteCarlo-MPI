# Monte Carlo Area Estimation using MPI

## 1. Project Information

- **Project Name:** Monte Carlo Area Estimation using MPI
- **Course:** Distributed Computing
- **Project Type:** Team Project
- **Programming Language:** Python
- **Parallel Computing:** MPI (mpi4py)

## 2. Project Problem

Estimating the area of irregular shapes in black-and-white images can be difficult using traditional mathematical formulas.

For example, measuring the area of lakes, farmland, or irregular regions in scanned maps.

This project uses the Monte Carlo method to estimate the area of a black shape inside an image by generating random points and counting how many points fall inside the black region.

## 3. Project Objectives

- Estimate the area of an irregular black shape.
- Implement a serial Monte Carlo solution.
- Implement a distributed MPI solution.
- Compare the estimated area with the exact pixel area.
- Study accuracy and execution time.
- Analyze speedup using different numbers of MPI processes.

## 4. Course Concepts

- Monte Carlo Simulation
- Random Sampling
- Distributed Computing
- MPI Communication
- MPI Reduce
- Parallel Performance Analysis
- Speedup

## 5. Project Methodology

The program generates random points inside the image boundaries.

Each MPI process counts the points that fall inside the black shape.

MPI Reduce combines the local counts from all processes.

The estimated area is calculated using:

**Estimated Area = (Points Inside / Total Random Points) × Image Area**

The estimated result is compared with the exact number of black pixels.

## 6. Team Members

| Name | Gmail |
|---|---|
| Mahmoud Mohamed Yousry | mahmoudyousry1242@gmail.com |
| Mohamed Hany Mahfouz | Mh2505299@gmail.com |
| Mostafa Mohamed Abdelnaby | allamzeko@gmail.com |
| Mohamed Elshafei | Mohamedalshafei88@gmail.com |
| Youssef Gomaa | yoyogomaa9@gmail.com |

## 7. Project Implementation

The project contains:

- **Serial Implementation:** A single-process Monte Carlo solution.
- **MPI Implementation:** A distributed solution using multiple MPI processes.
- **Correctness Test:** Compares serial and MPI results.
- **Benchmarking:** Measures execution time with different process counts.
- **Performance Analysis:** Calculates speedup and compares results.

## 8. Our Extension

We study how changing the number of MPI processes affects execution time and performance.

We test the program using:

- 1 MPI process
- 2 MPI processes
- 4 MPI processes
- 6 MPI processes

We also compare execution time and estimation error across different configurations.

## 9. Benchmark Results

- **Image Size:** 512 × 512
- **Total Random Points:** 1,000,000
- **Exact Area:** 81,333 pixels
- **MPI Processes Tested:** 1, 2, 4, 6
- **Best Performance:** 2 MPI processes
- **Achieved Speedup:** 1.97x

Detailed results are available in:

- `results.csv`
- `docs/benchmark_results.md`
- `docs/speedup.png`

### Speedup Graph

![Speedup Graph](docs/speedup.png)

## 10. Project Status

- [x] Stage 0: Repository Setup
- [x] Stage 1: Serial Implementation
- [x] Stage 2: Distributed MPI Implementation
- [x] Stage 3: Benchmarking and Performance Analysis

## 11. Repository Structure

```text
MonteCarlo-MPI/
│
├── config/
├── data/
│   └── sample/
├── docs/
│   ├── benchmark_results.md
│   ├── speedup.png
│   └── FAILURE_LOG.md
├── src/
│   ├── serial/
│   ├── mpi/
│   └── distributed/
├── tests/
├── benchmarks/
├── results.csv
├── CONTRIBUTIONS.md
├── FAILURE_LOG.md
└── README.md
```

---

**Distributed Computing Course Project**