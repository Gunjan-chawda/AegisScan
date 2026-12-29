# D:\AegisScan\advance\app.py

from flask import Flask, render_template, request, jsonify
import os
import sys
import webbrowser
from threading import Timer

# Import the functions directly from our other files
from scanner import scan_with_service_detection
from cve_lookup import search_cve
from generate_report import generate_pdf_report

app = Flask(__name__)

if not os.getenv("VULNERS_API_KEY"):
    print("[!] FATAL ERROR: VULNERS_API_KEY environment variable is not set.")
    print("[!] Please set it before running the app (e.g., set VULNERS_API_KEY=YOUR_KEY)")
    sys.exit(1)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan():
    try:
        data = request.json
        target = data['target']
        scan_type_choice = data.get('scan_type', '2')

        if not target:
            return jsonify({'error': 'Target cannot be empty'}), 400

        print(f"[+] Web UI received scan request for: {target} (Type: {scan_type_choice})")

        if scan_type_choice == '1':
            scan_args, scan_name = '-sV -F', "Fast Service Scan"
        elif scan_type_choice == '3':
            scan_args, scan_name = '-sV -sC -O', "Comprehensive Scan"
        else:
            scan_args, scan_name = '-sV', "Standard Service Scan"
            
        services, vulnerabilities = scan_with_service_detection(target, scan_args, scan_name)
        
        if not services:
            return jsonify(results=["No results found for this target."])

        static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
        pdf_filename = generate_pdf_report(target, services, vulnerabilities, static_dir)
        pdf_url = f"/static/{pdf_filename}"

        return jsonify(results=services, pdf_url=pdf_url)

    except Exception as e:
        print(f"[!] Error in /scan route: {e}")
        return jsonify({'error': str(e)}), 500

def open_browser():
      webbrowser.open_new('http://127.0.0.1:5000/')

if __name__ == '__main__':
    Timer(1, open_browser).start()
    app.run(debug=True, port=5000)