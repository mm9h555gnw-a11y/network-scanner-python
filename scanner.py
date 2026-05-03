import socket

target = input("type IP ou Host: ")
ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445]

print(f"\nEscaneando {target}...\n")

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((target, port))
    if result == 0:
        print(f"[+] porta {port} aberta")

    sock.close()