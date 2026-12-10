\# Failure Log



\## 1. Python SyntaxError in Serial Script

\*\*Problem:\*\* The Python script contained Markdown code fences, causing a SyntaxError.



\*\*Solution:\*\* Removed the Markdown code fences and kept only valid Python code.



\## 2. Sample Image FileNotFoundError

\*\*Problem:\*\* The script could not find the sample image because it was executed from the wrong working directory.



\*\*Solution:\*\* Copied the required data files into the shared Docker working directory and executed the script from the correct location.



\## 3. MPI Oversubscription

\*\*Problem:\*\* Open MPI could not allocate all requested processes using the default available slots.



\*\*Solution:\*\* Used the `--oversubscribe` option when running MPI.



\## 4. Correctness Test SyntaxError

\*\*Problem:\*\* The correctness test file contained Markdown code fences, causing a SyntaxError.



\*\*Solution:\*\* Removed the extra Markdown lines and ran the corrected file.



\## 5. MPI IndentationError

\*\*Problem:\*\* An indentation error occurred in the MPI script around the execution-time reduction.



\*\*Solution:\*\* Corrected the indentation and tested the script again.



\## 6. Benchmark Script Line Endings

\*\*Problem:\*\* The benchmark script failed because Windows CRLF line endings caused Bash errors.



\*\*Solution:\*\* Converted the file to Unix LF line endings using `sed`.



\## 7. Benchmark Results

\*\*Result:\*\* Successfully completed 12 benchmark runs using 1, 2, 4, and 6 MPI processes.



\*\*Observation:\*\* Two MPI processes achieved the best average execution time, with approximately 1.97x speedup compared with one MPI process.

