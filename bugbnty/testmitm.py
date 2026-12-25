from scapy.all import ARP, sendp
sendp(ARP(pdst="192.168.1.90"), iface="eth2")
