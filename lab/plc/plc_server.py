import socket, struct, threading
registers = [1500, 1, 0, 0, 0, 0, 0, 0, 0, 0]
lock = threading.Lock()
def handle(conn, addr):
    print(f"[PLC] Connection from {addr[0]}:{addr[1]}", flush=True)
    try:
        while True:
            data = conn.recv(1024)
            if len(data) < 12: break
            tid, pid, length, uid, fn, a, b = struct.unpack(">HHHBBHH", data[:12])
            if fn == 3:
                with lock: vals = registers[a:a+b]
                body = struct.pack(">BB", 3, len(vals)*2) + b"".join(struct.pack(">H", v) for v in vals)
                conn.sendall(struct.pack(">HHHB", tid, pid, len(body)+1, uid) + body)
                print(f"[PLC] READ HR[{a}:{a+b}] -> {vals} by {addr[0]}", flush=True)
            elif fn == 6:
                with lock: old, registers[a] = registers[a], b
                conn.sendall(data[:12])
                print(f"[PLC] WRITE HR[{a}]: {old} -> {b} by {addr[0]}", flush=True)
    finally:
        conn.close()
srv = socket.socket()
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(("0.0.0.0", 502))
srv.listen(5)
print("[PLC] Ready on 0.0.0.0:502 | HR[0]=1500, HR[1]=1", flush=True)
while True:
    c, a = srv.accept()
    threading.Thread(target=handle, args=(c, a), daemon=True).start()
