\# Monte Carlo MPI - Benchmark Results



\## 1. Project Configuration



\- Image dimensions: 512 x 512

\- Exact black pixel area: 81,333

\- Total random points: 1,000,000

\- MPI processes tested: 2, 3, and 6



\## 2. Serial Results



| Number of Points | Error Percentage | Execution Time |

|---:|---:|---:|

| 1,000 | 1.5275% | 0.000235 s |

| 10,000 | 1.9787% | 0.000433 s |

| 100,000 | 0.3897% | 0.004531 s |

| 1,000,000 | 0.4123% | 0.043366 s |



\## 3. MPI Benchmark Results



Three experiments were performed for each process count.



| Processes | Run 1 (s) | Run 2 (s) | Run 3 (s) | Average (s) |

|---:|---:|---:|---:|---:|

| 2 | 0.014818 | 0.025285 | 0.016112 | 0.018738 |

| 3 | 0.010502 | 0.021566 | 0.053654 | 0.028574 |

| 6 | 0.019272 | 0.048469 | 0.021003 | 0.029581 |



\## 4. Accuracy Results



| Processes | Estimated Area | Exact Area | Error Percentage |

|---:|---:|---:|---:|

| 2 | 81,234.76 | 81,333 | 0.1208% |

| 3 | 81,254.68 | 81,333 | 0.0963% |

| 6 | 81,336.21 | 81,333 | 0.0039% |



\## 5. Performance Analysis



The Serial implementation took 0.043366 seconds for one million random points.



The MPI implementation with two processes achieved an average execution time of 0.018738 seconds.



The measured speedup using two processes is approximately 2.31x.



Increasing the number of MPI processes did not improve the average execution time in this Docker environment. Communication overhead and resource contention may affect the results.



\## 6. Conclusion



The project successfully implemented Monte Carlo area estimation using both Serial Python and MPI.



The MPI implementation distributes random sampling among multiple processes and combines local hit counts using MPI Reduce.



The experiments demonstrate that Monte Carlo accuracy generally improves with larger sample sizes, although individual random runs may produce different errors.



The best average performance in our current experiments was achieved using two MPI processes.

