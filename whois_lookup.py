import socket
import argparse

# Command line argument for domain
parser = argparse.ArgumentParser(description="WHOIS Lookup Tool")
parser.add_argument("--domain", required=True, help="Domain name to query")
args = parser.parse_args()

def whois_lookup(domain):
    # Connect to Verisign WHOIS server
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("whois.verisign-grs.com", 43))
    # Send the domain query
    s.send(f"{domain}\r\n".encode())
    # Receive server response (up to 4096 bytes)
    response = s.recv(4096).decode()
    s.close()
    return response

# Run lookup and print results
print(whois_lookup(args.domain))

