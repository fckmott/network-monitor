from scapy.all import ARP, Ether, srp, IP, ICMP, sr1
import ipaddress


def verify_hosts(network):
    user_network = ipaddress.ip_network(network)

    for ip in user_network.hosts():
