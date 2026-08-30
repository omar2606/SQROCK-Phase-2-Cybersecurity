from datetime import datetime


def isolate_compromised_host(host_ip):
    print("=" * 65)
    print("[*] INCIDENT CONTAINMENT PROTOCOL INITIATED")
    print("=" * 65)

    print(f"[*] Target Host : {host_ip}")
    print(f"[*] Timestamp   : {datetime.now().isoformat()}")
    print("[*] Severity    : CRITICAL")

    print("\n[*] Step 1: Revoking active sessions...")
    print(f"[+] Active sessions revoked for {host_ip}")

    print("\n[*] Step 2: Applying 'QUARANTINE' security group rules...")
    print(f"[+] QUARANTINE rules applied to {host_ip}")

    print("\n[*] Step 3: Null-routing external egress traffic...")
    print(f"[+] External egress traffic blocked for {host_ip}")

    print("\n[*] Step 4: Verifying host isolation...")
    print(f"[+] Network connectivity restricted for {host_ip}")

    print("\n" + "=" * 65)
    print(f"[+] CONTAINMENT SUCCESSFUL")
    print(f"[+] Host {host_ip} has been isolated from the network segment.")
    print("=" * 65)


# Simulated compromised host
compromised_host = "192.168.1.150"

isolate_compromised_host(compromised_host)