# AegisScan
**AegisScan** is an automated vulnerability assessment scanner built with **Python**, **Flask**, **Nmap**, and the **Vulners API**. It scans target hosts for open ports and running services, maps discovered versions to known CVEs, and generates styled PDF vulnerability reports through an interactive web interface.

## Features

- **Web-Based Interface (`advance/`):** Clean Flask web app to run scans and view results directly in the browser.
- **Port & Service Detection:** Powered by Nmap to identify open ports, services, and software versions.
- **Automated CVE Lookup:** Queries the Vulners API (`cve_lookup.py`) to match detected services against known vulnerabilities.
- **Styled PDF Reporting:** Automatically generates formatted PDF vulnerability reports (`generate_report.py`) with bundled DejaVu Sans fonts.
- **Lightweight CLI Scanner (`basic/`):** A standalone Python script for quick, basic network scanning.

## Project Structure

```text
AegisScan/
├── advance/
│   ├── app.py               # Flask web application entry point
│   ├── scanner.py           # Core Nmap scanning logic
│   ├── cve_lookup.py        # Vulners API CVE lookup integration
│   ├── generate_report.py   # PDF report generator
│   ├── requirements.txt     # Python dependencies
│   ├── fonts/               # Bundled DejaVu Sans fonts for PDF export
│   ├── static/
│   │   └── script.js        # Frontend JavaScript
│   └── templates/
│       └── index.html       # Web UI template
├── basic/
│   └── basic_scanner.py     # Standalone basic scanner script
└── .gitignore
```

## Tech Stack

- **Backend:** **Python 3.12**, **Flask**
- **Scanning & Threat Intel:** **Nmap**, **Vulners API**
- **Frontend:** **HTML**, **JavaScript**
- **Reporting:** PDF generation with custom **DejaVu Sans** typography

## Prerequisites

- **Python 3.12+**
- **Nmap** installed on your system and added to your system `PATH`

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Gunjan-chawda/AegisScan.git](https://github.com/Gunjan-chawda/AegisScan.git)
   cd AegisScan/advance
   ```

2. **Create and activate a virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the web application:**
   ```bash
   python app.py
   ```
   Open your browser and go to `http://127.0.0.1:5000`.

### Running the Basic Scanner

```bash
cd basic
python basic_scanner.py
```

## Disclaimer

This tool is intended strictly for **educational purposes and authorized security testing only**. Always obtain **explicit written permission** before scanning any network or system you do not own or manage.

## License

This project is licensed under the **MIT License**. See the [`LICENSE`](LICENSE) file for details.

## Author

**Gunjan Chawda**    
GitHub: [Gunjan-chawda](https://github.com/Gunjan-chawda)
