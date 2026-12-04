import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "database_activity.csv"
REPORT = ROOT / "database_activity_report.csv"
BULK_CHANGE_THRESHOLD = 50


def main():
    flagged = []
    with SOURCE.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            count = int(row["records_affected"])
            operation = row["operation"].upper()
            if operation in {"UPDATE", "DELETE"} and count >= BULK_CHANGE_THRESHOLD:
                row["alert"] = "REVIEW: large simulated database change"
                flagged.append(row)
            else:
                row["alert"] = "No threshold alert"
    fields = ["timestamp", "table_name", "operation", "records_affected", "actor", "alert"]
    with REPORT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        # Re-read to preserve all rows in the report
        f_rows = []
        with SOURCE.open(newline="", encoding="utf-8") as source:
            for row in csv.DictReader(source):
                count = int(row["records_affected"])
                row["alert"] = (
                    "REVIEW: large simulated database change"
                    if row["operation"].upper() in {"UPDATE", "DELETE"} and count >= BULK_CHANGE_THRESHOLD
                    else "No threshold alert"
                )
                f_rows.append(row)
        writer.writerows(f_rows)

    print("DATABASE ACTIVITY REVIEW (fictional data)")
    print("-" * 55)
    if flagged:
        for row in flagged:
            print(f'ALERT: {row["operation"]} on {row["table_name"]}: '
                  f'{row["records_affected"]} records by {row["actor"]}')
    else:
        print("No activity exceeded the example threshold.")
    print(f"Report saved to: {REPORT}")


if __name__ == "__main__":
    main()
