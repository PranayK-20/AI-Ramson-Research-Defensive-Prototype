import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "incident_cases.csv"
REPORT = ROOT / "incident_impact_report.csv"


def main():
    results = []
    with SOURCE.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            downtime = float(row["downtime_hours"])
            hourly = float(row["recovery_cost_per_hour"])
            data_recovery = float(row["data_recovery_cost"])
            other = float(row["other_recovery_cost"])
            downtime_impact = downtime * hourly
            total = downtime_impact + data_recovery + other
            results.append({
                "case_id": row["case_id"],
                "downtime_impact": round(downtime_impact, 2),
                "data_recovery_cost": round(data_recovery, 2),
                "other_recovery_cost": round(other, 2),
                "estimated_total_impact": round(total, 2),
            })

    fields = ["case_id", "downtime_impact", "data_recovery_cost",
              "other_recovery_cost", "estimated_total_impact"]
    with REPORT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    print("FICTIONAL RANSOMWARE INCIDENT IMPACT ESTIMATOR")
    print("-" * 55)
    for item in results:
        print(f'{item["case_id"]}: estimated recovery impact = '
              f'{item["estimated_total_impact"]:,.2f} (illustrative units)')
    print(f"Report saved to: {REPORT}")
    print("\nThis estimates defensive recovery impact, not ransom pricing.")


if __name__ == "__main__":
    main()
