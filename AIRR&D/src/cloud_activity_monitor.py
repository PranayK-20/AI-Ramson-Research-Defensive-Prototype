import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "cloud_activity.csv"
REPORT = ROOT / "cloud_activity_report.csv"
BURST_THRESHOLD = 50


def main():
    rows = []
    with SOURCE.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            count = int(row["files_affected"])
            operation = row["operation"].upper()
            if operation in {"MODIFY", "RENAME", "DELETE"} and count >= BURST_THRESHOLD:
                row["alert"] = "REVIEW: unusual simulated file-operation volume"
            else:
                row["alert"] = "No threshold alert"
            rows.append(row)

    fields = ["timestamp", "storage_area", "operation", "files_affected", "actor", "alert"]
    with REPORT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print("SIMULATED CLOUD FILE ACTIVITY REVIEW")
    print("-" * 55)
    alerts = [r for r in rows if r["alert"].startswith("REVIEW")]
    if alerts:
        for row in alerts:
            print(f'ALERT: {row["operation"]} affected {row["files_affected"]} files '
                  f'in {row["storage_area"]} (actor: {row["actor"]})')
    else:
        print("No activity exceeded the example threshold.")
    print(f"Report saved to: {REPORT}")


if __name__ == "__main__":
    main()
