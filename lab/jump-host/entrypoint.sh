#!/bin/bash
set -e
iptables -F
iptables -P FORWARD DROP
iptables -A OUTPUT -d 172.28.30.0/24 -p tcp --dport 502 -j DROP
exec /usr/sbin/sshd -D
