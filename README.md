# Threat-Model-Driven Assurance for IT/OT Boundaries

An open-source, containerized testbed demonstrating how misconfigured IT/OT boundary hosts enable lateral movement from enterprise networks into industrial control protocols (Modbus-TCP), paired with Infrastructure-as-Code (IaC) hardening and automated security assurance verification.

## Architecture (Purdue Model)

```mermaid
flowchart LR
    subgraph Z1[Enterprise IT 172.28.10.0/24 - Purdue Level 4]
        ITWS[it-workstation<br>172.28.10.10]
    end

    subgraph Z2[IT/OT Boundary - Purdue Level 3.5]
        JHost[ot-jump-host<br>IT: 172.28.10.20<br/>OT: 172.28.30.20]
    end

    subgraph Z3[ICS Control Network 172.28.30.0/24 - Purdue Level 1]
        PLC[plc-controller<br>172.28.30.30:502]
    end

    ITWS -->|SSH 22/tcp| JHost
    JHost -->|Modbus-TCP 502/tcp| PLC
```

## Quickstart
1. **Deploy Vulnerable Baseline & Run Red Team Pivot:** `docker compose up -d --build && ./scripts/red_team_simulate.sh`
2. **Apply Blue Team IaC Hardening & Audit:** `./scripts/blue_team_harden.sh && python3 scripts/verify_assurance.py`

## Documentation & Evidence
- [Threat Model & MITRE Mapping](docs/THREAT_MODEL.md)
- [Step-by-Step Experiment Walkthrough & Captured Logs](docs/EXPERIMENT_WALKTHROUGH.md)

## Limitations & Future Work
- **Protocol Fidelity:** This testbed uses a simulated Python Modbus-TCP server rather than physical PLC hardware or device-level firmware interlocks.
- **Network Detection Layer:** Current mitigations enforce preventive L3/L4 boundary controls; future iterations will integrate ICS-aware deep packet inspection (Zeek/Suricata) to alert on anomalous Modbus function codes (FC 0x06).
- **Identity & Key Management:** Production IT/OT boundaries should extend key-only SSH with short-lived SSH-CA bastion certificates and multi-factor authentication (MFA).
