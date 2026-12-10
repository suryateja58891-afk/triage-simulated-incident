Cyber Security Internship – Task 03

Triage Simulated Incident

1. Project Overview

This project demonstrates a Python-based simulated security incident triage system using synthetic CSV data.

2. Objectives

- Analyse simulated security incidents.
- Classify incidents by priority.
- Generate incident triage results.
- Perform validation using test cases.

3. Technologies Used

- Python 3
- CSV
- Visual Studio Code

4. Project Structure

- input/ – Input practice CSV file
- output/ – Generated triage results
- evidence/ – Validation results
- main.py – Python incident triage program

5. Workflow

1. Read incident records from CSV.
2. Analyse event type and severity.
3. Assign incident priority.
4. Generate triage_results.csv.
5. Run three validation tests.

6. Validation

Three sample validation cases were executed:

- Critical malware alert
- Repeated login failures
- Normal login

All three sample tests passed.

7. Assumptions and Limitations

- The current demonstration uses synthetic sample data.
- Priority is assigned using simple predefined rules.
- Results require analyst review.
- No real accounts or production systems were accessed.
- The official SWYNEX dataset and validation file must be tested separately before final submission.

8. Execution

Run the program using:

"py main.py"

9. Conclusion

The project demonstrates a basic automated incident triage workflow using Python and CSV files.