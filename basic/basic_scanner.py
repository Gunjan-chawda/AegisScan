# D:\AegisScan\basic\basic_scanner.py

import socket
import threading
from queue import Queue

print_lock = threading.Lock()

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target, port))
        if result == 0:
            banner = ""
            try:
                banner_bytes = s.recv(1024)
                banner = banner_bytes.decode('utf-8', errors='ignore').strip()
            except socket.timeout:
                banner = "No banner response"
            with print_lock:
                print(f"    [OPEN] Port {port:<5} | Service: {banner}")
    except Exception:
        pass
    finally:
        s.close()

def worker(target, q):
    while not q.empty():
        port = q.get()
        scan_port(target, port)
        q.task_done()

def main():
    try:
        target_host = input("Enter target IP/domain: ")
        start_port = int(input("Enter starting port: "))
        end_port = int(input("Enter ending port: "))
        thread_count = 50
        
        target_ip = socket.gethostbyname(target_host)
        print(f"\n[+] Scanning Target: {target_ip}")
        print(f"[i] Using {thread_count} threads...")
        print("-" * 50)

        q = Queue()
        for port in range(start_port, end_port + 1):
            q.put(port)

        for _ in range(thread_count):
            thread = threading.Thread(target=worker, args=(target_ip, q))
            thread.daemon = True
            thread.start()
        
        q.join()
        print("-" * 50)
        print("[+] Scan Finished.")
    except socket.gaierror:
        print("[!] Error: Hostname could not be resolved.")
    except KeyboardInterrupt:
        print("\n[!] Exiting Program.")

if __name__ == "__main__":
    main()