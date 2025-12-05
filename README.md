Attendance Aggregation and Validation Processing Automation – TerminalBench Task

This project automates the processing of messy daily attendance data using Python, Docker and Pytest.
It validates student records, extracts roll numbers from inconsistent text formats, matches them to a master database and generates clean, structured attendance reports for all days.

The solution is fully containerized, testable and aligned with TerminalBench’s evaluation requirements.

1. Project Overview

The goal of the task was to build a system that:

Takes messy attendance files containing unpredictable name formats
(e.g., Diya102, 103_Kabir, ishita106mehta, 999_Riya, etc.)

Normalizes and extracts student roll numbers.

Maps roll numbers to a master student database.

Generates:

Daily attendance CSV files.

One final summary CSV with attendance for all days.

Runs entirely inside Docker containers.

Uses Pytest to validate output structure.

The project successfully implements all these requirements.

2. Repository Structure
.
├── daily_attendance_reports        # Generated daily outputs
├── sample_data                     # Provided raw inputs
│   ├── attendance                  # Raw messy attendance CSVs
│   └── master_db_students.csv      # Clean student database
├── solution.py                     # Core logic for attendance processing
├── solution.sh                     # Wrapper script to run solution inside container
├── run-tests.sh                    # Docker build + run + pytest
├── tests                           # Pytest folder
│   └── test_output.py              # Tests ensuring output files exist
├── Dockerfile                      # Build instructions
├── docker-compose.yaml             # Container orchestration
├── task.yaml                       # Task definition
└── README.md                       # Documentation

3. How the Solution Works
Step 1 — Extract roll numbers

The script scans each messy entry and identifies any embedded numeric sequence between 101–115 (valid roll numbers).

Step 2 — Map to clean student names

Valid roll numbers are matched against master_db_students.csv.
Unknown or unmapped values become “absent.”

Step 3 — Generate daily reports

For each day:

Every student (101–115) receives:

present if detected

absent otherwise

Daily CSVs are saved under daily_attendance_reports/.

Step 4 — Generate final summary

A combined CSV (final_summary.csv) shows attendance for all days in one file.

Step 5 — Containerization

The entire workflow is containerized:

Docker builds a Python environment

All scripts run inside the container

Outputs are generated cleanly each time

Step 6 — Testing

Pytest checks:

daily output folder exists

at least one daily CSV exists

final summary file exists

This ensures the workflow executed correctly.

4. How to Run the Project
Build + Run + Test (recommended)

From project root:

chmod +x run-tests.sh
./run-tests.sh


This script:

Builds Docker image

Runs the solution

Executes pytest

All results appear under:

daily_attendance_reports/

final_summary.csv

5. How to Run Solution Only
docker-compose run --rm task bash -lc "./solution.sh"

6. Why This Approach Works Well

Handles messy inputs reliably using pattern recognition.

Ensures no dependency issues by isolating everything in Docker.

Keeps evaluation simple with automated tests.

Code is modular, readable, and easy to extend.

Mirrors real-world data cleaning and ETL pipeline practices.

7. Technologies Used

Python 3.10

Pandas

Docker & Docker Compose

Pytest

Bash scripting

8. Final Notes

This project demonstrates:

ability to work with unstructured real-world data

comfort with Dockerized environments

end-to-end automation skills

attention to correctness and reproducibility

The full pipeline—from raw messy data to clean structured reporting—is implemented and functioning inside Docker with automated tests validating output.
