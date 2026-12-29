# D:\AegisScan\advance\scanner.py

import os
import sys
import nmap
from generate_report import generate_pdf_report
from cve_lookup import search_cve

def select_scan_type():
    print("\nSelect Scan Type:")
    print("  [1] Fast Service Scan (-sV -F)")
    print("  [2] Standard Scan     (-sV)")
    print("  [3] Comprehensive Scan(-sV -sC -O)")
    
    choice = input("Enter your choice [1-3]: ").strip()
    
    if choice == '1':
        return '-sV -F', "Fast Service Scan"
    elif choice == '3':
        return '-sV -sC -O', "Comprehensive Scan" 
    else: 
        return '-sV', "Standard Service Scan"

def scan_with_service_detection(target, arguments, scan_name):
    scanner = nmap.PortScanner()
    
    print(f"\n[+] Starting a '{scan_name}' on {target}.")
    if "Comprehensive" in scan_name:
        print("[i] This may take several minutes. Please be patient.")
    print("-" * 60)

    try:
        scanner.scan(hosts=target, arguments=arguments)
    except nmap.PortScannerError as e:
        print(f"[!] Scan failed: {e}. (Is Nmap installed and in your system PATH?)")
        return [], []

    services_found = []
    all_cves = []

    for host in scanner.all_hosts():
        print(f"Host: {host} ({scanner[host].hostname()})")
        print(f"State: {scanner[host].state()}")

        for proto in scanner[host].all_protocols():
            print(f"\nProtocol: {proto}")
            ports = scanner[host][proto].keys()
            for port in sorted(ports):
                serv = scanner[host][proto][port]
                info = f"    [OPEN] Port {port} | Service: {serv.get('name', '')} | {serv.get('product', '')} {serv.get('version', '')}"
                print(info)
                services_found.append(info)
        
                product = serv.get('product', '')
                version = serv.get('version', '')
                if product and version:
                    cves = search_cve(product, version)
                    if cves:
                        for cve in cves:
                            line = f"    [CVE] {cve['id']} | {cve['title']} | CVSS: {cve['cvss']}"
                            print("    " + line)
                            services_found.append(line)
                            all_cves.append(cve)
                    else:
                        print("        No CVEs found for this service.")

        if 'osmatch' in scanner[host] and scanner[host]['osmatch']:
            os_info = scanner[host]['osmatch'][0]
            os_line = f"[OS] {os_info['name']} (Accuracy: {os_info['accuracy']}%)"
            print(f"\n{os_line}")
            services_found.append(os_line)
    
    if not services_found:
        print("\n[!] No open services found for this host.")

    return services_found, all_cves

if __name__ == "__main__":
    
   
    
    target = input("\nEnter target IP/domain: ")
    scan_args, scan_name = select_scan_type()
    
    services, vulnerabilities = scan_with_service_detection(target, scan_args, scan_name)

    if services:
        choice = input("\nDo you want to generate a PDF report? (yes/no): ").strip().lower()
        if choice in ["yes", "y"]:
            generate_pdf_report(target, services, vulnerabilities)
        else:
            print("\n[i] Skipped PDF generation.")