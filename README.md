![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Automation-darkgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-yellow)

 # IP Allow List Automation

## Project Overview

This project simulates a real-world cybersecurity task by automating the maintenance of an authorized IP allow list.

The script reads a list of authorized IP addresses and a second list containing revoked IPs. It compares both files, removes revoked addresses from the allow list, and generates an updated file while preserving the original data.

This type of automation is commonly used to simplify repetitive administrative tasks and reduce manual errors in access control processes.

---

## Objectives

- Read authorized IP addresses from a text file.
- Read revoked IP addresses from a second file.
- Compare both datasets.
- Remove revoked IP addresses automatically.
- Generate a new updated allow list.
- Preserve the original allow list.
- Display execution statistics in the terminal.

---

## Technologies Used

- Python
- File Handling
- Data Processing
- List Manipulation
- Pathlib
- String Methods (split, join)
- Exception Handling (try/except)

---

## Project Structure

```
IP-Allow-List-Automation/
│
├── src/
│   └── allow_list_manager.py
│
├── input/
│   ├── allow_list.txt
│   └── remove_list.txt
│
├── output/
│   └── updated_allow_list.txt
│
├── images/
│
├── documentation/
│
└── README.md
```
---

## Architecture

The following diagram illustrates the workflow of the automation process.

![Architecture](images/architecture.png)


---

## Workflow

1. Load the authorized IP allow list.
2. Load the revoked IP list.
3. Compare both lists.
4. Remove revoked IP addresses.
5. Generate a new updated allow list.
6. Display execution statistics.

---

## Repository Highlights

- Automated IP allow list management using Python.
- Preserved the original dataset while generating an updated version.
- Applied file handling, data filtering, and automation concepts.
- Implemented a clean project structure following GitHub best practices.

---

## Example Execution

The following screenshot shows the successful execution of the automation script.

![Execution](images/execution.png)

---

## Example Output

```
=============================================
 IP Allow List Automation
=============================================

Authorized IPs : 40
Revoked IPs    : 8
Removed IPs    : 8
Remaining IPs  : 32

Output file created successfully:
updated_allow_list.txt
=============================================
```

---

## Skills Demonstrated

| Category | Skills |
|----------|--------|
| Programming | Python |
| File Handling | Read / Write Operations |
| Data Processing | List Manipulation |
| Automation | Access Control Automation |
| Cybersecurity | IP Allow List Management |
| Problem Solving | Data Filtering |

---

## Future Improvements

- Validate IP address format.
- Log execution results to a log file.
- Support CSV input files.
- Add command-line arguments.
- Export execution reports.
- Build a graphical user interface.

---

## Author

**Roberto Almaguer**

Software Engineer | Aspiring SOC Analyst

This project is part of my Cybersecurity Portfolio and demonstrates Python automation applied to cybersecurity tasks.
