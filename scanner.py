import nmap
import argparse

# Creates argument parser
parser = argparse.ArgumentParser(description="Simple Nmap Automation Tool")
parser.add_argument("--target", required=True, help="Target IP address or domain")
parser.add_argument("--output", default="scan_results", help="Output file name")

# Parses arguments
args = parser.parse_args()

# Initializes scanner
nm = nmap.PortScanner()

# Uses user-provided target
target = args.target

# Builds options string dynamically
options = f"-sV -sC -oN {args.output}"

# Runs scan
nm.scan(target, arguments=options)

# Prints results
for host in nm.all_hosts():
    print("Host: %s (%s)" % (host, nm[host].hostname()))
    print("State: %s" % nm[host].state())
    for protocol in nm[host].all_protocols():
        print("Protocol: %s" % protocol)
        port_info = nm[host][protocol]
        for port in port_info:
            print("Port: %s\tState: %s" % (port, port_info[port]['state']))

