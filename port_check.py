import socket
for port in [22, 80, 443, 8022]:
    s = socket.socket()
    s.settimeout(1)
    result = s.connect_ex(("127.0.0.1", port))
    print(port, "open" if result == 0 else "closed")
    s.close()
