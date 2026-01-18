import socket
import select
import sys

HOST = "0.0.0.0"
PORT = 5050

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(1)
    print(f"[server] Listening on {HOST}:{PORT}")

    conn, addr = s.accept()
    print(f"[server] Connected by {addr}")

    with conn:
        while True:
            # Wait until either the socket has data OR the user typed a line.
            readable, _, _ = select.select([conn, sys.stdin], [], [])

            for r in readable:
                if r is conn:
                    data = conn.recv(1024)
                    if not data:
                        print("[server] Client disconnected")
                        raise SystemExit
                    print("Client:", data.decode("utf-8", errors="replace"))

                elif r is sys.stdin:
                    msg = sys.stdin.readline()
                    if msg == "":  # stdin closed (rare)
                        raise SystemExit

                    msg = msg.rstrip("\n")
                    if msg == "":
                        continue  # don't send empty messages
                    if msg.lower() == "quit":
                        raise SystemExit

                    conn.sendall(msg.encode("utf-8"))
