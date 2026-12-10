from scapy.all import rdpcap, DNSQR

pkts = rdpcap("pcaps/session.pcap")

print("Total packets:", len(pkts))

dns_count = 0

for pkt in pkts:
    if pkt.haslayer(DNSQR):
        dns_count += 1
        print(pkt[DNSQR].qname.decode(errors="ignore"))

print("DNS packets:", dns_count)
