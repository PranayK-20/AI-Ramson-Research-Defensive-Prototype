# Attack-chain analysis template

Use this as a research framework. Do not present every stage as confirmed for every incident.

| Stage | Research question | Defensive telemetry |
|---|---|---|
| Initial access | How could an intruder enter the environment? | Identity, VPN, email, endpoint logs |
| Discovery | What backup assets and policies are visible? | Asset inventory, admin audit logs |
| Privilege/access abuse | Were backup privileges misused? | Authentication and privilege-change logs |
| Impact | Were backup copies or recovery controls impaired? | Backup deletion, retention changes, failed jobs |
| Recovery | Could the organization restore clean data? | Restore-test records, recovery metrics |

For each stage, label evidence as **documented**, **inferred**, or **hypothetical** and cite the source.
