import socket
import select
import sys

SERVER_IP = "172.232.38.92"
PORT = 45599

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((SERVER_IP, PORT))
    print("[client] connected. Type messages; 'quit' to exit.")
    print("You: ", end="", flush=True)

    while True:
        readable, _, _ = select.select([s, sys.stdin], [], [])

        for r in readable:
            if r is s:
                data = s.recv(1024)
                if not data:
                    print("\n[client] server disconnected")
                    raise SystemExit
                print("\nServer:", data.decode("utf-8", errors="replace"))
                print("You: ", end="", flush=True)

            elif r is sys.stdin:
                msg = sys.stdin.readline()
                if msg == "":
                    raise SystemExit  # stdin closed
                msg = msg.rstrip("\n")

                if msg.lower() == "quit":
                    raise SystemExit
                if msg == "":
                    print("You: ", end="", flush=True)
                    continue

                s.sendall(msg.encode("utf-8"))
                print("You: ", end="", flush=True)
