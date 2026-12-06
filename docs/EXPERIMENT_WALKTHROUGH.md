# Experiment Walkthrough & Empirical Evidence

## Phase 1: Topology Provisioning
- `it-workstation` (172.28.10.10, Purdue Level 4)
- `ot-jump-host` (172.28.10.20 / 172.28.30.20, Purdue Level 3.5 boundary)
- `brc-controller` -> `plc-controller` (172.28.30.30:502, Purdue Level 1 Basic Control)

## Phase 2: Controlled Exploitation & Telemetry

### 1. Boundary Host Baseline Audit (phase2_jumphost_baseline.txt)
```text
=== SSHD CONFIG ===
PermitRootLogin yes
PasswordAuthentication yes
=== SHADOW PERMS ===
-rw-r--r-- 1 root shadow 716 Dec  3 16:35 /etc/shadow
=== IP FORWARD ===
net.ipv4.ip_forward = 1
=== IPTABLES FORWARD ===
Chain FORWARD (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
```

### 2. Cross-Subnet Service Discovery (phase2_nmap_discovery.txt)
```text
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-12-03 16:55 UTC
Nmap scan report for ot-jump-host.it-ot-boundary-assurance_it_net (172.28.10.20)
Host is up (0.00053s latency).

PORT    STATE  SERVICE
22/tcp  open   ssh
502/tcp closed mbap

Nmap scan report for 172.28.30.30
Host is up.

PORT    STATE    SERVICE
22/tcp  filtered ssh
502/tcp filtered mbap

Nmap done: 2 IP addresses (2 hosts up) scanned in 1.26 seconds
```

### 3. SSH Pivot & Modbus Holding Register Tamper (phase2_modbus_tamper.txt)
```text
otadmin@172.28.10.20's password: 
Before Write HR[0..1]: (1500, 1)
After Write  HR[0..1]: (2850, 0)
```

### 4. PLC Controller Audit Log (phase2_plc_logs.txt)
```text
[PLC] Ready on 0.0.0.0:502 | HR[0]=1500, HR[1]=1
[PLC] Connection from 172.28.30.20:40156
[PLC] READ HR[0:2] -> [1500, 1] by 172.28.30.20
[PLC] WRITE HR[0]: 1500 -> 2850 by 172.28.30.20
[PLC] WRITE HR[1]: 1 -> 0 by 172.28.30.20
[PLC] READ HR[0:2] -> [2850, 0] by 172.28.30.20
```

## Phase 3: CIS Hardening & Automated Assurance (phase3_assurance_report.json)
```json
{
  "timestamp_utc": "2026-12-06T08:25:34.519589+00:00",
  "overall_status": "PASS",
  "checks": [
    {
      "control": "CIS-3.1.1 IPv4 Forwarding Disabled",
      "expected": "0",
      "actual": "0",
      "pass": true
    },
    {
      "control": "CIS-5.2.8 PermitRootLogin Disabled",
      "expected": "permitrootlogin no",
      "actual": "permitrootlogin no",
      "pass": true
    },
    {
      "control": "CIS-5.2.11 PasswordAuthentication Disabled",
      "expected": "passwordauthentication no",
      "actual": "passwordauthentication no",
      "pass": true
    },
    {
      "control": "CIS-6.1.3 /etc/shadow Mode 640",
      "expected": "640",
      "actual": "640",
      "pass": true
    },
    {
      "control": "Boundary Firewall FORWARD Default DROP",
      "expected": "-P FORWARD DROP",
      "actual": "-P FORWARD DROP",
      "pass": true
    },
    {
      "control": "Boundary Egress Filter: TCP/502 Dropped to OT Subnet",
      "expected": "-A OUTPUT -d 172.28.30.0/24 -p tcp -m tcp --dport 502 -j DROP",
      "actual": "-A OUTPUT -d 172.28.30.0/24 -p tcp -m tcp --dport 502 -j DROP",
      "pass": true
    },
    {
      "control": "Defense-in-Depth: Direct Jump-Host TCP/502 Egress Blocked",
      "expected": "Non-zero exit (connection timedout/dropped)",
      "actual": "rc=1",
      "pass": true
    },
    {
      "control": "Attack Replay: Red Team Pivot + Modbus Tamper Blocked",
      "expected": "Non-zero exit (SSH authentication denied)",
      "actual": "rc=255 | otadmin@172.28.10.20: Permission denied (publickey).",
      "pass": true
    }
  ]
}
```
