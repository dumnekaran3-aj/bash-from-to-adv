import scapy.all as scapy


def get_mac(ip):
    """Diye gaye IP address ka asli MAC address nikalta hai."""
    arp_request = scapy.ARP(pdst=ip)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast / arp_request
    answered_list = scapy.srp(arp_request_broadcast, timeout=1, verbose=False)[
        0
    ]

    if answered_list:
        return answered_list[0][1].hwsrc
    return None


def sniff(interface):
    """Network interface par ARP packets ko listen karta hai."""
    print(f"[*] Monitoring started on interface: {interface}...")
    scapy.sniff(iface=interface, store=False, prn=process_sniffed_packet)


def process_sniffed_packet(packet):
    """Har ARP response ko check karta hai ki MAC address match ho raha hai ya nahi."""
    if packet.haslayer(scapy.ARP) and packet[scapy.ARP].op == 2:
        try:
            real_mac = get_mac(packet[scapy.ARP].psrc)
            response_mac = packet[scapy.ARP].hwsrc

            if real_mac and real_mac != response_mac:
                print(
                    f"[!] ALERT: ARP Spoofing / MITM Attack Detected! IP: {packet[scapy.ARP].psrc}"
                )
                print(
                    f"    Real MAC: {real_mac} | Fake/Attacker MAC: {response_mac}\n"
                )
        except IndexError:
            pass


# Apne network interface ka naam dalein (jaise 'eth0', 'wlan0', ya Windows par 'Wi-Fi')
interface_name = "wlan0"
sniff(interface_name)
