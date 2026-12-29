# D:\AegisScan\advance\generate_report.py

import socket
from fpdf import FPDF
import os
from datetime import datetime

class PDFReport(FPDF):
    def __init__(self):
        super().__init__()
        script_dir = os.path.dirname(os.path.abspath(__file__))
        
        font_regular = os.path.join(script_dir, "fonts", "DejaVuSans.ttf")
        font_bold = os.path.join(script_dir, "fonts", "DejaVuSans-Bold.ttf")
        font_italic = os.path.join(script_dir, "fonts", "DejaVuSans-Oblique.ttf")
        
        if os.path.exists(font_regular) and os.path.exists(font_bold) and os.path.exists(font_italic):
            self.add_font("DejaVu", "", font_regular, uni=True)
            self.add_font("DejaVu", "B", font_bold, uni=True)
            self.add_font("DejaVu", "I", font_italic, uni=True)
            self.set_font("DejaVu", "", 12) # This is a clean, professional font
        else:
            print("[!] FATAL ERROR: Fonts not found.")
            self.set_font("Arial", "", 12)

    # --- UPGRADED HEADER (Dark Blue & White) ---
    def header(self):
        self.set_font(self.font_family, "B", 20)
        # Use the same dark navy blue as your web app's sidebar
        self.set_fill_color(44, 62, 80) # (44, 62, 80) is RGB for #2c3e50
        self.set_text_color(255, 255, 255) # White text
        self.cell(0, 15, "AegisScan Vulnerability Report", 1, 1, 'C', True)
        self.set_text_color(0, 0, 0) # Reset to black
        self.ln(10) # Add a 10mm break

    def footer(self):
        self.set_y(-15)
        self.set_font(self.font_family, "I", 8)
        self.set_text_color(128, 128, 128) # Grey text
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, 'C')

    # --- UPGRADED SECTION TITLE (Black) ---
    def section_title(self, title):
        self.set_font(self.font_family, 'B', 14)
        self.set_text_color(0, 0, 0) # Black text
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(4)

    # --- UPGRADED SUMMARY TABLE (Cleaned up) ---
    def create_summary_table(self, data):
        self.set_font(self.font_family, '', 11)
        self.set_draw_color(221, 221, 221) # Light grey border
        col_width = self.w / 2.2
        line_height = 8
        
        for row in data:
            self.set_font(self.font_family, 'B', 11)
            self.cell(col_width, line_height, row[0], border=1)
            self.set_font(self.font_family, '', 11)
            self.cell(col_width, line_height, str(row[1]), border=1)
            self.ln()
        self.ln(10) # Add space after table

def generate_pdf_report(target, services, vulnerabilities, output_dir=None):
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"AegisScan_Report_{target}_{timestamp}.pdf"
    
    if output_dir:
        output_path = os.path.join(output_dir, filename)
    else:
        output_path = filename

    pdf = PDFReport()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_text_color(0, 0, 0) # Default text to black
    
    # --- Scan Details Table ---
    pdf.section_title("Scan Details")
    scan_details = [
        ("Target:", target),
        ("Resolved IP:", socket.gethostbyname(target) if target else "N/A"),
        ("Date:", now.strftime('%Y-%m-%d %H:%M:%S')),
        ("Author:", "AegisScan"), 
    ]
    pdf.create_summary_table(scan_details)

    # --- Vulnerability Summary Table ---
    pdf.section_title("Vulnerability Summary")
    scores = [vuln['cvss'] for vuln in vulnerabilities if vuln['cvss'] > 0]
    if not scores:
        overall_risk = "LOW"
    else:
        avg = sum(scores) / len(scores)
        if avg >= 9: overall_risk = "CRITICAL"
        elif avg >= 7: overall_risk = "HIGH"
        elif avg >= 4: overall_risk = "MEDIUM"
        else: overall_risk = "LOW"
    
    critical_count = sum(1 for v in vulnerabilities if v['cvss'] >= 9.0)
    high_count = sum(1 for v in vulnerabilities if 7.0 <= v['cvss'] < 9.0)
    medium_count = sum(1 for v in vulnerabilities if 4.0 <= v['cvss'] < 7.0)
    
    summary_data = [
        ("Overall Risk Level:", overall_risk),
        ("Critical Vulnerabilities Found:", critical_count),
        ("High Vulnerabilities Found:", high_count),
        ("Medium Vulnerabilities Found:", medium_count),
    ]
    pdf.create_summary_table(summary_data)

    # --- Detailed Findings Section ---
    pdf.section_title("Detailed Findings")
    if services:
        pdf.set_font(pdf.font_family, "", 10)
        for line in services:
            if line.strip():
                if "[CVE]" in line:
                    pdf.set_text_color(200, 0, 0) # Keep CVEs red for high visibility
                    pdf.multi_cell(0, 5, "    " + line.strip(), 0, 'L')
                    pdf.set_text_color(0, 0, 0) # Reset to black
                elif "[OPEN]" in line:
                    pdf.set_font(pdf.font_family, 'B', 10) # Bold for open ports
                    pdf.multi_cell(0, 5, line.strip(), 0, 'L')
                    pdf.set_font(pdf.font_family, '', 10) # Reset to regular
                else:
                    pdf.multi_cell(0, 5, line.strip(), 0, 'L')
    else:
        pdf.set_font(pdf.font_family, "", 10)
        pdf.cell(0, 10, "No services or findings to report.", 0, 1, 'L')

    pdf.output(output_path)
    print(f"\n[+] Report generated successfully: {output_path}")
    return filename