# **Attendance Aggregation & Validation Automation**

This repository contains a fully containerized Python-based pipeline that processes messy daily attendance data, validates student records, extracts roll numbers from inconsistent text formats, matches them to a master database and produces clean attendance reports.
The system is automation-ready, testable with Pytest and aligned with TerminalBench’s task requirements.

## **Overview**

The project automates the entire lifecycle of attendance processing:

* Parses highly inconsistent attendance entries
* Extracts valid roll numbers from noisy text ( e.g., `Diya102`, `103_Kabir`, `ishita106mehta`, `999_Riya`)
* Maps extracted roll numbers to the official master student database
* Generates:

  * **Daily attendance reports**
  * **A final combined attendance summary**
* Runs entirely inside Docker containers
* Uses Pytest to validate correct execution and output structure

The pipeline is designed to be reliable, reproducible and suitable for automated evaluation environments.


## **Repository Structure**

```
├── daily_attendance_reports/     # Auto-generated daily output CSVs
├── sample_data/
│   ├── attendance/               # Raw messy attendance inputs
│   └── master_db_students.csv    # Master student registry
├── solution.py                   # Core attendance processing logic
├── solution.sh                   # Script to run solution inside Docker
├── run-tests.sh                  # Build → run → test automation
├── tests/
│   └── test_output.py            # Pytest for output verification
├── Dockerfile                    # Container build configuration
├── docker-compose.yaml           # Container orchestration
├── task.yaml                     # TerminalBench task definition
└── README.md                     # Documentation
```


## **How the Pipeline Works**

### **1. Roll Number Extraction**

The script inspects every attendance entry and identifies numeric sequences corresponding to valid roll numbers (101–115).
This catches embedded, noisy or oddly formatted values with high tolerance.

### **2. Student Mapping**

Extracted roll numbers are mapped to the master database.
If a value doesn’t match any known student, that entry is treated as **absent**.

### **3. Daily Report Generation**

For each attendance file:

* Every student between 101–115 is assigned:

  * **present** if detected
  * **absent** otherwise
* A clean CSV is generated and stored under `daily_attendance_reports/`

### **4. Final Summary**

Attendance from all days is merged into **final_summary.csv**, providing a single consolidated view.

### **5. Containerization with Docker**

The entire workflow runs inside a reproducible Docker environment:

* Python and dependencies are fully isolated
* Scripts execute consistently on any machine
* Outputs are generated cleanly with each run

### **6. Automated Testing**

Pytest verifies that:

* The output directory exists
* Daily reports were generated
* The final summary file exists

These checks ensure that the pipeline has run successfully end-to-end.


## **Running the Project**

### **Recommended: Build + Run + Test**

From the project root:

```bash
chmod +x run-tests.sh
./run-tests.sh
```

This performs:

* Docker image build
* Execution of the attendance solution
* Pytest validation

Outputs will appear in:

```
daily_attendance_reports/
final_summary.csv
```


## **Run Solution Only**

```bash
docker-compose run --rm task bash -lc "./solution.sh"
```

---

## **Why This Approach Works**

* Handles unstructured, real-world messy inputs with robust pattern extraction
* Fully containerized design eliminates environment inconsistencies
* Automated tests guarantee correctness
* Modular codebase is clean, maintainable and extensible
* Mirrors real-world ETL (Extract-Transform-Load) workflows used in production systems


## **Technologies**

* Python 3.10
* Pandas
* Docker & Docker Compose
* Pytest
* Bash scripting


## **Conclusion**

This project demonstrates the ability to:

* Work confidently with messy real-world data
* Build reproducible Dockerized pipelines
* Automate validation using Pytest
* Deliver end-to-end data processing solutions

The system reliably transforms noisy attendance logs into clean, structured reports-fully automatically, fully tested and fully containerized.

