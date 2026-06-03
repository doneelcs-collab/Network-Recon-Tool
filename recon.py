import socket
import subprocess
import sys
from datetime import datetime


def banner():
    print("=" * 50)
    print("       Network Recon Tool")
    print("       For lab and educational use only")
    print("=" * 50)


def resolve_host(target):
    try:
        ip = socket.gethostbyname(target)
        print(f"\n[+] Target: {target}")
        print(f"[+] Resolved IP: {ip}")
        return ip
    except socket.gaierror:
        print(f"[-] Could not resolve host: {target}")
        sys.exit(1)


def port_scan(ip, ports):
    print(f"\n[*] Scanning ports on {ip}...")
    print(f"[*] Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    open_ports = []

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "unknown"
            print(f"  [OPEN] Port {port} -- {service}")
            open_ports.append((port, service))
        sock.close()

    if not open_ports:
        print("  No open ports found in range.")

    return open_ports


def run_nmap(target):
    print(f"\n[*] Running Nmap scan on {target}...")
    try:
        result = subprocess.run(
            ["nmap", "-sV", "-T4", target],
            capture_output=True,
            text=True,
            timeout=60
        )
        print(result.stdout)
    except FileNotFoundError:
        print("[-] Nmap not found. Install nmap to use this feature.")
    except subprocess.TimeoutExpired:
        print("[-] Nmap scan timed out.")


def save_report(target, ip, open_ports):
    filename = f"report_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w") as f:
        f.write(f"Recon Report\n")
        f.write(f"Target: {target}\n")
        f.write(f"IP: {ip}\n")
        f.write(f"Scan Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("Open Ports:\n")
        if open_ports:
            for port, service in open_ports:
                f.write(f"  Port {port} -- {service}\n")
        else:
            f.write("  None found\n")
    print(f"\n[+] Report saved to {filename}")


def main():
    banner()

    if len(sys.argv) < 2:
        print("\nUsage: python recon.py <target> [--nmap]")
        print("Example: python recon.py 192.168.1.1")
        print("         python recon.py 192.168.1.1 --nmap")
        sys.exit(1)

    target = sys.argv[1]
    use_nmap = "--nmap" in sys.argv

    # Common ports to scan
    common_ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143,
                    443, 445, 3306, 3389, 5900, 8080, 8443]

    ip = resolve_host(target)
    open_ports = port_scan(ip, common_ports)

    if use_nmap:
        run_nmap(target)

    save_report(target, ip, open_ports)

    print(f"\n[*] Scan complete.")


if __name__ == "__main__":
    main()
