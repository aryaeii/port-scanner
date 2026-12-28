
import socket
import time
from concurrent.futures import ThreadPoolExecutor


def scan_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            result = sock.connect_ex((ip, port))

            if result == 0:
                print(f"Port {port} is OPEN")

    except OSError as error:
        print(f"Error scanning port {port}: {error}")


def scan_ports(ip, start_port, end_port):
    with ThreadPoolExecutor(max_workers=50) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, ip, port)


def main():
    ip = input("Enter the target IP address(ipv4) or hostname: ")

    try:
        ip = socket.gethostbyname(ip)
        print(f"Scanning {ip}")
    except socket.gaierror:
        print("Invalid hostname or IP.")
        return

    try:
        start_port = int(input("Enter the start port: "))
        end_port = int(input("Enter the end port: "))
    except ValueError:
        print("Please enter valid port numbers.")
        return

    if not (1 <= start_port <= end_port <= 65535):
        print("Invalid port range.")
        return

    start = time.time()

    scan_ports(ip, start_port, end_port)

    print(f"Finished in {time.time() - start:.2f} seconds")


if __name__ == "__main__":
    main()
