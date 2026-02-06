from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(results, overall):
    doc = SimpleDocTemplate("contract_report.pdf")
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph("Contract Risk Report", styles['Title']))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"Overall Risk: {overall}", styles['Heading2']))
    for r in results:
        story.append(Spacer(1, 12))
        story.append(Paragraph(f"Clause {r['Clause ID']}", styles['Heading3']))
        story.append(Paragraph(f"Risk: {r['Risk Level']}", styles['Normal']))
        story.append(Paragraph(r["Explanation"], styles['Normal']))
    doc.build(story)
