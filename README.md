\# Monte Carlo Area Estimation using MPI



\## Project Overview

This project estimates the area of an irregular black shape in a black-and-white image using the Monte Carlo method.



\## Problem

Measuring irregular areas in images, such as lakes, farmland, and regions in scanned maps, where no simple mathematical formula exists.



\## Course Concepts

\- Monte Carlo Simulation

\- Random Sampling

\- MPI Parallel Computing

\- MPI\_Reduce



\## Implementation

\- Serial implementation

\- Distributed MPI implementation

\- Comparison between estimated area and exact black pixel count

\- Performance and speedup evaluation



\## Team

Individual Project



\## Our Extension

We will study how the number of random points affects estimation accuracy and how the number of MPI processes affects execution time and speedup.



\## Project Status

\- Stage 1: Serial implementation completed.

\- Stage 2: Distributed MPI implementation and correctness testing completed.

\- Stage 3: Benchmarking and speedup analysis completed.



\## Benchmark Summary



\- Image size: 512 x 512

\- Random points: 1,000,000

\- MPI processes tested: 1, 2, 4, and 6

\- Best performance: 2 MPI processes

\- Achieved speedup: 1.97x



See `docs/benchmark\_results.md` for detailed results and `docs/speedup.png` for the speedup chart.

