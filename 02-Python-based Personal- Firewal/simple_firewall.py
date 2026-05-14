from scapy.all import *

BLOCKED_IPS =["8.8.8.8"] # Example IP to block
BLOCKED_PORTS =[21, 23]       # Blocking FTP (21) and Telnet (23)

def packet_callback(packet):
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        
        # Check if the packet is from a blocked IP
        if src_ip in BLOCKED_IPS:
            print(f"[!] DROPPING packet from blocked IP: {src_ip}")
            return # This effectively "drops" the packet

        # Check for blocked ports in TCP/UDP
        if packet.haslayer(TCP) and packet[TCP].dport in BLOCKED_PORTS:
            print(f"[!] DROPPING packet to blocked port: {packet[TCP].dport}")
            return

    # If the packet is safe, print it
    print(f"[*] Forwarding packet: {packet.summary()}")

print("[*] Starting Personal Firewall...")
sniff(filter="ip", prn=packet_callback, store=0)