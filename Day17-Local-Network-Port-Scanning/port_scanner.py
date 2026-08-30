import socket
import time

def scan_local_ports(host,port):
    print(f"Scanning ports of {host} ")

    for port in ports :
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #
        sock.settimeout(1)

        result = sock.connect_ex((host, port))

        if result == 0:
            print(f"[+] OPEN: {port}")

        sock.close()

ports = [22, 80, 443, 135, 445, 5040, 7680, 8080, 5432]

scan_local_ports("127.0.0.1", ports)