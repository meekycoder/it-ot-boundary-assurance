#!/bin/bash
set -e
iptables -F
iptables -P FORWARD DROP
iptables -A OUTPUT -o eth1 -p tcp --dport 502 -j DROP
exec /usr/sbin/sshd -D
