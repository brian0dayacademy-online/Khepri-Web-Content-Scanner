#!/usr/bin/env python3
"""
Example usage of Khepri for different scenarios
"""

import subprocess
import sys

def print_example(title, command):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")
    print(f"Command: {command}\n")

def main():
    examples = [
        ("Basic Directory Enumeration", 
         "python3 khepri.py -u http://example.com -w sample-wordlist.txt"),
        
        ("With File Extensions",
         "python3 khepri.py -u http://example.com -w sample-wordlist.txt -x php,html,js,txt"),
        
        ("Fast Scan with More Threads",
         "python3 khepri.py -u http://example.com -w sample-wordlist.txt -t 50"),
        
        ("Custom Status Codes",
         "python3 khepri.py -u http://example.com -w sample-wordlist.txt --status-codes 200,301,403"),
        
        ("Following Redirects",
         "python3 khepri.py -u http://example.com -w sample-wordlist.txt --follow-redirects"),
        
        ("Complete Scan",
         "python3 khepri.py -u http://example.com -w sample-wordlist.txt -t 20 -x php,asp,aspx,html,js --timeout 15"),
    ]
    
    print("""
 ____  __.__                        .__ 
|    |/ _|  |__   ____ _____________|__|
|      < |  |  \_/ __ \\____ \_  __ \  |
|    |  \|   Y  \  ___/|  |_> >  | \/  |
|____|__ \___|  /\___  >   __/|__|  |__|
        \/    \/     \/|__|             

Khepri - Example Usage Scenarios
""")
    
    for title, command in examples:
        print_example(title, command)
    
    print("\n" + "="*60)
    print("  Choose an example to run or create your own command")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()