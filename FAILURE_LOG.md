\# Failure Log



\## 1. Python SyntaxError in Serial Script



\*\*Problem:\*\*  

The script contained Markdown code fences (` ```python ` and ` ``` `), causing a SyntaxError.



\*\*Solution:\*\*  

Removed the Markdown fences and kept only valid Python code.



\## 2. Sample Image FileNotFoundError



\*\*Problem:\*\*  

The script could not find the sample image because it was executed from the wrong working directory.



\*\*Solution:\*\*  

Created the required data directory in the shared Docker volume and ran the script from `/home/student/work`.



\## 3. MPI Oversubscription



\*\*Problem:\*\*  

Open MPI could not allocate all requested processes using the default available slots.



\*\*Solution:\*\*  

Used the `--oversubscribe` option when running MPI with six processes.



\## 4. Correctness Test SyntaxError



\*\*Problem:\*\*  

The correctness test contained Markdown code fences, causing a Python SyntaxError.



\*\*Solution:\*\*  

Removed the extra Markdown lines, copied the corrected file into the Docker shared volume, and ran the test again.



\## 5. Correctness Test Result



\*\*Result:\*\*  

Both Serial and MPI implementations passed the accuracy threshold of 1%.



\- Serial error: 0.3897%

\- MPI error: 0.2705%

\- Final status: PASS

