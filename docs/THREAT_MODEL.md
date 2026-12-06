# Threat Model & MITRE ATT&CK / ATT&CK for ICS Mapping

| Stage | Technique | MITRE Mapping | Vulnerable Baseline | Hardened Assurance Control |
| :--- | :--- | :--- | :--- | :--- |
| 1. Discovery | Cross-subnet port scan (22/tcp, 502/tcp) | ATT&CK T1046 / ICS T0846 | net.ipv4.ip_forward=1, open FORWARD policy | net.ipv4.ip_forward=0 (CIS 3.1.1) + iptables -P FORWARD DROP |
| 2. Lateral Pivot | SSH authentication via weak boundary credentials | ATT&CK T1078 / ICS T0886 | PermitRootLogin yes, PasswordAuthentication yes, /etc/shadow 0644 | Key-only SSH (PermitRootLogin no, PasswordAuthentication no, /etc/shadow 0640) |
| 3. Process Tamper | Unauthorized Modbus FC 0x06 writes (HR[0]: 1500->2850, HR[1]: 1->0) | ICS T0801, T0836, T0831 | Unauthenticated cleartext writes accepted from jump host | Boundary egress filter dropping unauthorized TCP/502 on eth1 |
