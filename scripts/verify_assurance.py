#!/usr/bin/env python3
import subprocess, json, datetime
def run(cmd):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()
checks = []
for name, cmd, exp in [
    ("CIS-3.1.1 IPv4 Forwarding Disabled", "docker exec ot-jump-host sysctl -n net.ipv4.ip_forward", "0"),
    ("CIS-5.2.8 PermitRootLogin Disabled", "docker exec ot-jump-host sshd -T | grep -i ^permitrootlogin", "permitrootlogin no"),
    ("CIS-5.2.11 PasswordAuthentication Disabled", "docker exec ot-jump-host sshd -T | grep -i ^passwordauthentication", "passwordauthentication no"),
    ("CIS-6.1.3 /etc/shadow Mode 640", "docker exec ot-jump-host stat -c %a /etc/shadow", "640"),
    ("Boundary Firewall FORWARD Default DROP", "docker exec ot-jump-host iptables -S FORWARD | head -n 1", "-P FORWARD DROP"),
]:
    _, out = run(cmd)
    checks.append({"control": name, "expected": exp, "actual": out, "pass": out == exp})
rc, out = run("./scripts/red_team_simulate.sh")
last_line = out.splitlines()[-1] if out else "blocked"
checks.append({"control": "Attack Replay: Red Team Pivot + Modbus Tamper Blocked", "expected": "Non-zero exit (SSH authentication denied)", "actual": f"rc={rc} | {last_line}", "pass": rc != 0 and "After Write" not in out})
report = {"timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "overall_status": "PASS" if all(c["pass"] for c in checks) else "FAIL", "checks": checks}
print(json.dumps(report, indent=2))
open("evidence/phase3_assurance_report.json", "w").write(json.dumps(report, indent=2) + "\n")
