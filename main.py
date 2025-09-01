import os
import subprocess
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

# Import your modules
from Troubleshoot.cpu_report import generate_cpu_report
from Troubleshoot.gpu_report import generate_gpu_report
from Troubleshoot.memory_report import generate_memory_report
from Troubleshoot.disk_report import generate_disk_report

# ---------------- Aggregator ----------------
def generate_full_report():
    sections = [
        generate_cpu_report(),
        generate_gpu_report(),
        generate_memory_report(),
        generate_disk_report()
    ]
    return "\n\n".join(sections)

# ---------------- Ollama ----------------
def query_ollama(full_report):
    prompt = f"""
    You are an IT consultant. Rewrite this full system health report in plain English
    for a non-technical client. Include CPU, GPU, Memory, and Disk in your explanation.
    Point out what looks healthy, what may be problematic, and give recommendations.

    {full_report}
    """

    ollama_path = "/usr/local/bin/ollama"  # adjust if needed
    try:
        result = subprocess.run(
            [ollama_path, "run", "llama3", prompt],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return f"Ollama error: {e.stderr.strip() if e.stderr else str(e)}"

# ---------------- PDF Export ----------------
def save_pdf(client_text, raw_report):
    """Save the Ollama explanation (and raw stats) as a PDF on the Desktop."""
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    pdf_path = os.path.join(desktop_path, "System_Report.pdf")

    c = canvas.Canvas(pdf_path, pagesize=letter)
    width, height = letter

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1 * inch, height - 1 * inch, "Client-Friendly System Report")

    # Date
    c.setFont("Helvetica", 10)
    c.drawString(1 * inch, height - 1.2 * inch,
                 f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Explanation text
    c.setFont("Helvetica", 11)
    y = height - 1.6 * inch
    for line in client_text.splitlines():
        for chunk in [line[i:i+90] for i in range(0, len(line), 90)]:
            c.drawString(1 * inch, y, chunk)
            y -= 14
            if y < 1 * inch:
                c.showPage()
                c.setFont("Helvetica", 11)
                y = height - 1 * inch
        y -= 8

    # Add raw stats on a new page
    c.showPage()
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1 * inch, height - 1 * inch, "Technical System Stats")
    c.setFont("Helvetica", 11)
    y = height - 1.4 * inch
    for line in raw_report.splitlines():
        if line.strip():
            c.drawString(1 * inch, y, line.strip())
            y -= 14
            if y < 1 * inch:
                c.showPage()
                c.setFont("Helvetica", 11)
                y = height - 1 * inch

    c.save()
    return pdf_path

# ---------------- Main ----------------
def main():
    full_report = generate_full_report()
    client_text = query_ollama(full_report)
    pdf_path = save_pdf(client_text, full_report)
    print(f"\n✅ PDF saved to: {pdf_path}")

if __name__ == "__main__":
    main()
