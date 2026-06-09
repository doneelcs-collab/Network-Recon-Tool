import socket
import subprocess
import sys
from datetime import datetime

TARGET_PORTS = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143,
                443, 445, 3306, 3389, 5900, 8080, 8443]


def resolve_host(target):
    try:
        ip = socket.gethostbyname(target)
        print(f"\ntarget: {target}")
        print(f"resolved to: {ip}")
        return ip
    except socket.gaierror:
        print(f"couldn't resolve {target}, check the address")
        sys.exit(1)


def port_scan(ip, ports):
    print(f"\nscanning {ip} ...")
    print(f"started: {datetime.now().strftime('%H:%M:%S')}\n")

    open_ports = []

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        res = s.connect_ex((ip, port))
        if res == 0:
            try:
                svc = socket.getservbyport(port)
            except:
                svc = "?"
            print(f"  {port} open  ({svc})")
            open_ports.append((port, svc))
        s.close()

    if not open_ports:
        print("  nothing open in that range")

    return open_ports


def run_nmap(target):
    print(f"\nrunning nmap on {target} ...")
    try:
        out = subprocess.run(
            ["nmap", "-sV", "-T4", target],
            capture_output=True,
            text=True,
            timeout=60
        )
        print(out.stdout)
    except FileNotFoundError:
        print("nmap not installed, skipping")
    except subprocess.TimeoutExpired:
        print("nmap took too long, gave up")


def save_report(target, ip, open_ports):
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    fname = f"recon_{target}_{ts}.txt"

    with open(fname, "w") as f:
        f.write(f"recon output\n")
        f.write(f"target: {target}\n")
        f.write(f"ip: {ip}\n")
        f.write(f"time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("open ports:\n")
        if open_ports:
            for port, svc in open_ports:
                f.write(f"  {port}  {svc}\n")
        else:
            f.write("  none\n")

    print(f"\nreport saved -> {fname}")


def main():
    if len(sys.argv) < 2:
        print("usage: python recon.py <target> [--nmap]")
        print("ex:    python recon.py 192.168.1.1 --nmap")
        sys.exit(1)

    target = sys.argv[1]
    use_nmap = "--nmap" in sys.argv

    ip = resolve_host(target)
    open_ports = port_scan(ip, TARGET_PORTS)

    if use_nmap:
        run_nmap(target)

    save_report(target, ip, open_ports)
    print("\ndone.")


if __name__ == "__main__":
    main()
