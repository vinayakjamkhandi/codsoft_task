from scapy.all import sniff,IP,TCP,UDP,ICMP,Raw,DNS

def analyze_packet(packet):
    #check whether the packet contains an IPv4 layer
       if not packet.haslayer(IP):
          return
       source = packet[IP].src
       destination = packet[IP].dst

	  #identify TCP Traffic
       if packet.haslayer(TCP):
          protocol = "TCP"
          source_port = packet[TCP].sport
          destination_port = packet[TCP].dport

	  #identify UDP Traffic
       elif packet.haslayer(UDP):
            protocol = "UDP"
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

	  #identify ICMP Traffic
       elif packet.haslayer(ICMP):
            protocol = "ICMP"
            source_port = "N/A"
            destination_port = "N/A"

	  #other IPv4 Traffic
       else:
             protocol = "other"
             source_port = "N/A"
             destination_port = "N/A"


	  ##Display Packet Information
       print("\n==================PACKET DETAILS=====================")
       print("Source IP:", source)
       print("Destination IP:", destination)
       print("Protocol:", protocol)
       print("Source Port:", source_port)
       print("Destination Port:", destination_port)

	  #Display ICMP-Specific Information
       if protocol == "ICMP":
          print("ICMP Type:", packet[ICMP].type)
          print("ICMP Code:", packet[ICMP].code)

	#DNS inspection
       if packet.haslayer(DNS):
          print("DNS Packet Detected")

          if packet[DNS].qd:
             print("DNS Query:",packet[DNS].qd.qname)

          if packet[DNS].an:
             print("DNS Answer:",packet[DNS].an.rdata)

	#Payload size inspection
       if packet.haslayer(TCP) and len(packet[TCP].payload) > 0:
          print("TCP Payload Size:",len(packet[TCP].payload),"bytes")

       elif packet.haslayer(UDP) and len(packet[UDP].payload) > 0:
           print("UDP Payload Size:",len(packet[UDP].payload),"bytes")

       elif packet.haslayer(ICMP) and len(packet[ICMP].payload) > 0:
           print("ICMP Payload Size",len(packet[ICMP].payload),"bytes")

       else:
          print("No Application Payload")
       print("========================================================")
#Starting capturing 10 packets on eth0
print("Starting Network Packet Analyzer..")
print("Capturing 10 packets on eth0...\n")

sniff(
iface="eth0",
count=10,
prn=analyze_packet
)
print("\nPacket Capture Completed.")
