Title:
Python Recon Toolkit

Overview:
A Python-based reconnaissance toolkit that automates network scanning and domain WHOIS lookups.

Features:

Nmap automation with service detection

WHOIS registry querying using raw TCP sockets

Command-line interface with argparse

Custom output support

Technologies Used:

Python

Nmap

TCP/IP

Socket programming

Usage:

Scanner:
python src/scanner.py --target scanme.nmap.org

WHOIS:
python src/whois_lookup.py --domain google.com

Security Concepts Demonstrated:

Port scanning

Service enumeration

WHOIS protocol interaction

TCP socket communication
