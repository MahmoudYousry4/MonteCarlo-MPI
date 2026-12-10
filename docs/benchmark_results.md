\# Monte Carlo MPI - Benchmark Results



\## 1. Project Configuration



\- Image dimensions: 512 x 512

\- Exact black pixel area: 81,333

\- Total random points: 1,000,000

\- MPI processes tested: 1, 2, 4, and 6

\- Number of runs per configuration: 3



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

| 1 | 0.045621 | 0.018470 | 0.025798 | 0.029963 |

| 2 | 0.016576 | 0.014112 | 0.014904 | 0.015197 |

| 4 | 0.024749 | 0.039243 | 0.020952 | 0.028315 |

| 6 | 0.044341 | 0.054512 | 0.048899 | 0.049251 |



\## 4. Accuracy Results



| Processes | Estimated Area | Exact Area | Error Percentage |

|---:|---:|---:|---:|

| 1 | 81,668.34 | 81,333 | 0.4123% |

| 2 | 81,234.76 | 81,333 | 0.1208% |

| 4 | 81,222.70 | 81,333 | 0.1356% |

| 6 | 81,336.21 | 81,333 | 0.0039% |



\## 5. Speedup Analysis



Speedup is calculated using the average execution time of one MPI process as the baseline.



| Processes | Average Time (s) | Speedup |

|---:|---:|---:|

| 1 | 0.029963 | 1.00x |

| 2 | 0.015197 | 1.97x |

| 4 | 0.028315 | 1.06x |

| 6 | 0.049251 | 0.61x |



The best average performance was achieved using two MPI processes, with a speedup of approximately 1.97x.



Using four processes provided only a small improvement, while six processes were slower than the one-process baseline.



Communication overhead and Docker resource contention may explain why adding more processes did not always improve performance.



\## 6. Conclusion



The project successfully implemented Monte Carlo area estimation using Serial Python and MPI.



The MPI implementation distributes random sampling among processes and combines local hit counts using MPI Reduce.



The experiments show that estimation accuracy can vary with random sampling, while larger sample sizes generally provide more reliable estimates.



The benchmark results show that two MPI processes achieved the best average execution time in our Docker environment.

