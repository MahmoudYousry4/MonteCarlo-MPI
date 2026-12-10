#!/bin/bash

set -e

POINTS=1000000
RESULTS_FILE="results.csv"

echo "workers,run,points,estimated_area,exact_area,error_percentage,execution_time" > "$RESULTS_FILE"

for workers in 1 2 4 6
do
    for run in 1 2 3
    do
        echo "Running: Workers=$workers, Run=$run"

        output=$(mpirun --oversubscribe \
            --host node0,node1,node2 \
            -np "$workers" \
            python3 mpi_monte_carlo.py \
            --points "$POINTS")

        estimated=$(echo "$output" | awk -F': ' '/Estimated area:/ {print $2}')
        exact=$(echo "$output" | awk -F': ' '/Exact area:/ {print $2}')
        error=$(echo "$output" | awk -F': ' '/Error percentage:/ {gsub("%","",$2); print $2}')
        elapsed=$(echo "$output" | awk -F': ' '/Execution time:/ {print $2}' | awk '{print $1}')

        echo "$workers,$run,$POINTS,$estimated,$exact,$error,$elapsed" >> "$RESULTS_FILE"

        echo "Time: $elapsed seconds"
    done
done

echo "================================"
echo "All benchmarks completed!"
echo "Results saved in $RESULTS_FILE"