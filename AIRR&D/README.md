# Defensive Ransomware Research Prototypes — Safe, Fictional-Data Demonstrations

## Overview
This project is a set of defensive research prototypes that analyze **fictional CSV datasets** to explore how organizations can identify and prioritize ransomware-related risks. None of the scripts scan real systems, access cloud accounts or databases, encrypt/delete/rename/modify files, or contain malware.

| Topic | Focus | Script | Input data |
|-------|-------|--------|------------|
| 1 | Backup exposure analysis | `src/backup_risk_analyzer.py` | `data/backup_inventory.csv` |
| 2 | Database-selective ransomware (activity monitor) | `src/database_activity_monitor.py` | `data/database_activity.csv` |
| 3 | Cloud-storage targeting ransomware (file activity monitor) | `src/cloud_activity_monitor.py` | `data/cloud_activity.csv` |
| 4 | Defensive impact estimator (replaces "ransom pricing") | `src/impact_estimator.py` | `data/incident_cases.csv` |

## Research question
How can an organization identify backup configurations and activity patterns that may be exposed to ransomware-related disruption, and prioritize defensive improvements?

## Project structure
```
data/              Fictional input datasets (CSV)
src/               Analysis scripts
detection_rules/   Illustrative detection-rule starting points
docs/              Research notes and analysis framework
```

## Requirements
- Python 3.9+
- Standard library only; no third-party packages required

## Run
From the project folder:

### Topic 1 — Backup Exposure Analysis
```bash
python src/backup_risk_analyzer.py
```
Reads `data/backup_inventory.csv`, calculates transparent rule-based risk scores, prints a console summary, and writes `backup_risk_report.csv` in the project root.

### Topic 2 — Database-Selective Ransomware (defensive activity monitor)
```bash
python src/database_activity_monitor.py
```
Reads `data/database_activity.csv` and flags unusually high numbers of simulated record changes.

### Topic 3 — Cloud-Storage Targeting Ransomware (simulated file activity monitor)
```bash
python src/cloud_activity_monitor.py
```
Reads `data/cloud_activity.csv` and flags unusual bursts of simulated file operations.

### Topic 4 — Defensive Impact Estimator
```bash
python src/impact_estimator.py
```
Reads `data/incident_cases.csv` and estimates fictional business recovery impact. It does not calculate or recommend ransom demands.

## Important limitations
- All scoring is rule-based and educational. This is **not an AI/ML model** and not a validated enterprise security product; the criteria are illustrative.
- For a genuine AI experiment, collect a properly sourced, permissioned dataset, define labels, split training/test data, evaluate false positives/negatives, and document limitations.

## Safety
- Use only the included fictional data or data you are authorized to analyze.
- Do not add malware, credentials, private organizational details, or sensitive backup paths.
- The scripts do not connect to real databases or cloud services.

## Suggested next steps
- Add documented references from CISA, NIST, MITRE ATT&CK, and reputable incident reports.
- Explain which ransomware behaviors are documented and which AI-specific claims are hypothetical.
- Validate any YARA/Sigma rules in a lab before operational use.
