import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "backup_inventory.csv"
OUTPUT_FILE = PROJECT_ROOT / "backup_risk_report.csv"


def score_backup(row):
    """Return an illustrative, explainable risk score and reasons."""
    score = 0
    reasons = []

    location = row["storage_location"].strip().lower()
    offline = row["offline_or_immutable"].strip().lower() == "yes"
    separated = row["access_separated"].strip().lower() == "yes"
    days = int(row["last_tested_days"])

    if location == "same_server":
        score += 40
        reasons.append("Backup is stored on the same server as primary workloads")
    elif location == "network_share":
        score += 20
        reasons.append("Network-share backup may be reachable from connected systems")

    if not offline:
        score += 25
        reasons.append("Backup is not marked offline or immutable")

    if not separated:
        score += 25
        reasons.append("Backup access is not separated")

    if days > 180:
        score += 10
        reasons.append("Recovery test is more than 180 days old")
    elif days > 90:
        score += 5
        reasons.append("Recovery test is more than 90 days old")

    score = min(score, 100)
    if score >= 60:
        level = "HIGH"
    elif score >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    if not reasons:
        reasons.append("No exposure conditions in this simple checklist were flagged")

    return score, level, "; ".join(reasons)


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input dataset not found: {INPUT_FILE}")

    results = []
    with INPUT_FILE.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {
            "backup_id", "storage_location", "offline_or_immutable",
            "access_separated", "last_tested_days"
        }
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"CSV must contain columns: {sorted(required)}")

        for row in reader:
            score, level, reasons = score_backup(row)
            results.append({
                "backup_id": row["backup_id"],
                "risk_score": score,
                "risk_level": level,
                "findings": reasons
            })

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["backup_id", "risk_score", "risk_level", "findings"]
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nBACKUP EXPOSURE REVIEW (fictional sample data)")
    print("-" * 58)
    for item in results:
        print(
            f'{item["backup_id"]}: {item["risk_level"]} '
            f'({item["risk_score"]}/100)'
        )
        print(f'  Findings: {item["findings"]}')
    print(f"\nReport saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
