#!/usr/bin/env bash
set -euo pipefail
echo "[BLUE TEAM] Deploying CIS-hardened boundary IaC..."
docker compose -f docker-compose.hardened.yml up -d --build ot-jump-host plc-controller
docker compose -f docker-compose.hardened.yml restart plc-controller
echo "[BLUE TEAM] Boundary hardened and PLC registers reset."
