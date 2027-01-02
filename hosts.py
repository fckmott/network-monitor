from scapy.all import ARP, Ether, srp, IP, ICMP, sr1
import ipaddress


def verify_hosts(network):
    user_network = ipaddress.ip_network(network)

    for ip in user_network.hosts():
        pacote = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst = str(ip))
        response, noresponse = srp(pacote, timeout=3, verbose=False)
        for sent, received in response:
            ip = received[ARP].psrc
            mac = received[ARP].hwsrc

            print(f"[+]device detected | ip = {ip} | MAC = {mac}")
