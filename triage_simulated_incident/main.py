import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "output"
EVIDENCE_DIR = BASE_DIR / "evidence"


def classify_incident(row):
    event = row["event_type"].lower()
    severity = row["severity"].lower()
    failed = int(row["failed_logins"])

    if "malware" in event or severity == "critical":
        return "CRITICAL", "Immediate analyst review"

    if "multiple_login_failures" in event and failed >= 10:
        return "HIGH", "Investigate repeated login failures"

    if severity == "high":
        return "HIGH", "Review high-severity alert"

    if "port_scan" in event:
        return "MEDIUM", "Review unusual connection activity"

    return "LOW", "Routine monitoring"


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    EVIDENCE_DIR.mkdir(exist_ok=True)

    if not INPUT_FILE.exists():
        print("ERROR: Input CSV file not found.")
        return

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        incidents = list(csv.DictReader(file))

    if not incidents:
        print("ERROR: No incident records found.")
        return

    results = []

    for row in incidents:
        priority, action = classify_incident(row)

        results.append({
            **row,
            "priority": priority,
            "recommended_action": action
        })

    output_file = OUTPUT_DIR / "triage_results.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    validation_file = EVIDENCE_DIR / "validation_results.txt"

    tests = [
        ("Critical malware alert", "CRITICAL",
         classify_incident({
             "event_type": "Malware_Alert",
             "severity": "Critical",
             "failed_logins": "0"
         })[0]),

        ("Repeated login failures", "HIGH",
         classify_incident({
             "event_type": "Multiple_Login_Failures",
             "severity": "High",
             "failed_logins": "15"
         })[0]),

        ("Normal login", "LOW",
         classify_incident({
             "event_type": "Normal_Login",
             "severity": "Low",
             "failed_logins": "0"
         })[0])
    ]

    with open(validation_file, "w", encoding="utf-8") as file:
        for name, expected, observed in tests:
            status = "PASS" if expected == observed else "FAIL"
            file.write(
                f"{name}: Expected={expected}, "
                f"Observed={observed}, Result={status}\n"
            )

    print("INCIDENT TRIAGE COMPLETED")
    print("Total incidents:", len(results))
    print("Output:", output_file)
    print("Validation:", validation_file)


if __name__ == "__main__":
    main()