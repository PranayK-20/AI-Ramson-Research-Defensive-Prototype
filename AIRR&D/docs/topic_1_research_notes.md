# Topic 1 — AI Backup-Exposure Analysis Ransomware

## 1. Research objective
Study how ransomware incidents can disrupt backup availability and evaluate how defensive analytics can prioritize exposed backup configurations.

## 2. Terminology
- **Backup exposure:** Conditions that may allow an attacker or destructive event to affect backup copies.
- **Offline backup:** A copy not continuously reachable from the production network.
- **Immutable backup:** A copy protected from alteration or deletion for a defined retention period.
- **Recovery test:** A test that verifies data can actually be restored.

## 3. Evidence versus hypothesis
Documented ransomware incidents have included attempts to delete or impair backups and recovery mechanisms. Do not claim that a specific “AI Backup-Exposure Analysis Ransomware” family exists unless you find verifiable evidence from a credible source.

The use of AI to analyze backup configuration risk is treated in this project as a **defensive research concept**, not an established capability of a named malware family.

## 4. Safe demonstration
The included Python program evaluates fictional rows from a CSV. It uses transparent rules, not machine learning. It does not connect to or alter any backup system.

## 5. Example risk factors
- Backup stored on the same host as production data.
- Backup is continuously reachable and not immutable.
- Backup administration uses the same credentials as production.
- Recovery testing is stale or absent.
- No monitored alerting for mass deletion or retention changes.

## 6. Defensive recommendations
- Maintain offline and/or immutable backup copies.
- Separate backup administration identities and privileges.
- Apply MFA and least privilege to backup consoles.
- Monitor backup deletion, retention-policy changes, and unusual administrative activity.
- Regularly test restoration and document recovery objectives.
- Keep a protected copy of recovery procedures.

## 7. Limitations
The sample score is educational and has not been calibrated against real incidents. A high score is a prioritization hint, not proof of compromise. A low score does not guarantee safety.

## 8. Research sources to consult
Use and cite the current versions of:
- CISA StopRansomware guidance: https://www.cisa.gov/stopransomware
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
- MITRE ATT&CK: https://attack.mitre.org/
- CISA #StopRansomware Guide: https://www.cisa.gov/stopransomware/ransomware-guide

Record the exact page title, publisher, publication/update date, access date, and the specific claim supported by each source.
