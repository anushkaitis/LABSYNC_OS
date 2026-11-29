# LabSync 2.0 — Phase 2, 3 and 4
Educational operating-systems algorithm simulator.

## Setup (Windows PowerShell)
1. Open the project folder in VS Code.
2. `python -m venv venv`
3. ` .\venv\Scripts\Activate.ps1` (remove the space before dot if copying: `\.\venv` is not intended; use ` .\venv`? The actual command is `\.\venv` without leading space.)
4. If blocked: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and retry activation.
5. `pip install -r requirements.txt`
6. `python main.py`

## Testing
`python -m unittest discover -s tests -v`

CPU algorithms: FCFS, non-preemptive SJF, SRTF, Round Robin, Priority (lower number means higher priority).
Memory algorithms: First Fit, Best Fit, Worst Fit, Paging.
Deadlock: Banker's safety algorithm.
Disk: FCFS, SSTF, SCAN, C-SCAN.
Phase 3: metrics comparison and charts across shared workload dataset.
Phase 4: input handling, error handling, activity logging, and automated tests.

All workloads/resource allocations are simulated. This project does not manipulate the Windows kernel or real processes.
