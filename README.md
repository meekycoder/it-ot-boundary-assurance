# Threat-Model-Driven Assurance for IT/OT Boundaries

Containerized testbed demonstrating how misconfigured IT/OT boundary hosts enable lateral movement into Modbus-TCP industrial control systems, paired with Infrastructure-as-Code (IaC) hardening and automated security assurance verification.

## Architecture
- `it-workstation` (172.28.10.10, Purdue L4) -> `ot-jump-host` (172.28.10.20 / 172.28.30.20, Purdue L3.5) -> `plc-controller` (172.28.30.30:502, Purdue L0)

## Quickstart
1. **Deploy Vulnerable Baseline & Run Red Team Pivot:** `docker compose up -d --build && ./scripts/red_team_simulate.sh`
2. **Apply Blue Team IaC Hardening & Audit:** `./scripts/blue_team_harden.sh && python3 scripts/verify_assurance.py`

## Documentation & Evidence
- [Threat Model & MITRE Mapping](docs/THREAT_MODEL.md)
- [Step-by-Step Experiment Walkthrough & Captured Logs](docs/EXPERIMENT_WALKTHROAGH.md)
