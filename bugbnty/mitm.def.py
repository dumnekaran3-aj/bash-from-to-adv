import subprocess
import sys

from scapy.all import ARP, conf, getmacbyip, sniff

iface, _, gateway_ip = conf.route.route("0.0.0.0")
trusted_mac = sys.argv[1] if len(sys.argv) > 1 else getmacbyip(gateway_ip)

if not trusted_mac:
    sys.exit("Could not find gateway MAC")

trusted_mac = trusted_mac.lower()


def lock_gateway():
    subprocess.run(
        ["ip", "neigh", "replace", gateway_ip, "lladdr", trusted_mac,
         "nud", "permanent", "dev", iface],
        check=True,
    )


def check(packet):
    arp = packet[ARP]
    if arp.psrc == gateway_ip and arp.hwsrc.lower() != trusted_mac:
        print(f"[ALERT] ARP spoofing: {arp.hwsrc} claims to be {gateway_ip}")
        lock_gateway()


lock_gateway()
print(f"Protecting {gateway_ip} ({trusted_mac}) on {iface}")
sniff(iface=iface, filter="arp", prn=check, store=False)


