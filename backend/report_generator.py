from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
import os

REPORT_FILE = "../reports/USB_Security_Report.pdf"

os.makedirs("../reports", exist_ok=True)

doc = SimpleDocTemplate(REPORT_FILE)

styles = getSampleStyleSheet()

elements = []

title = Paragraph(
    "USB Device Control & Monitoring Security Report",
    styles['Title']
)

elements.append(title)
elements.append(Spacer(1, 20))

date = Paragraph(
    f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
    styles['Normal']
)

elements.append(date)
elements.append(Spacer(1, 20))

heading = Paragraph(
    "USB Activity Audit Logs",
    styles['Heading2']
)

elements.append(heading)
elements.append(Spacer(1, 10))

try:

    with open("../logs/usb_logs.txt", "r", encoding="utf-8") as file:

        logs = file.readlines()

    for log in logs:

        p = Paragraph(log.strip(), styles['BodyText'])

        elements.append(p)

        elements.append(Spacer(1, 5))

except Exception:

    p = Paragraph("No Logs Found", styles['BodyText'])

    elements.append(p)

doc.build(elements)

print("PDF Security Report Generated Successfully")