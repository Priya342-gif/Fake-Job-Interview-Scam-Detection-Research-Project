#!/usr/bin/env python3
"""Convert README to PDF"""

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
    from reportlab.lib import colors
    import textwrap
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call(['pip', 'install', 'reportlab', '-q'])
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
    from reportlab.lib import colors

# Read README
with open('README_COMPLETE.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Create PDF
pdf_file = "FraudGuard_Pro_README.pdf"
doc = SimpleDocTemplate(pdf_file, pagesize=A4,
                       rightMargin=72, leftMargin=72,
                       topMargin=72, bottomMargin=18)

# Container for PDF elements
elements = []

# Styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#64242F'),
    spaceAfter=30,
    alignment=1  # Center
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#B44446'),
    spaceAfter=12,
    spaceBefore=12
)

normal_style = ParagraphStyle(
    'CustomNormal',
    parent=styles['Normal'],
    fontSize=10,
    spaceAfter=6,
    alignment=4  # Justify
)

# Title
elements.append(Paragraph("🛡️ FraudGuard Pro", title_style))
elements.append(Paragraph("Job Fraud Detection & Verification System", styles['Normal']))
elements.append(Spacer(1, 0.3*inch))

# Parse content and add to PDF
lines = content.split('\n')
for line in lines:
    if line.startswith('# '):
        elements.append(Spacer(1, 0.2*inch))
        elements.append(Paragraph(line[2:], title_style))
        elements.append(Spacer(1, 0.1*inch))
    elif line.startswith('## '):
        elements.append(Spacer(1, 0.15*inch))
        elements.append(Paragraph(line[3:], heading_style))
    elif line.startswith('### '):
        elements.append(Paragraph("▸ " + line[4:], heading_style))
    elif line.startswith('- '):
        elements.append(Paragraph("• " + line[2:], normal_style))
    elif line.startswith('- [ ]'):
        elements.append(Paragraph("☐ " + line[6:], normal_style))
    elif line.startswith('- [x]'):
        elements.append(Paragraph("☑ " + line[6:], normal_style))
    elif line.strip() == '':
        elements.append(Spacer(1, 0.05*inch))
    elif line.startswith('```'):
        continue
    elif line.strip():
        elements.append(Paragraph(line.strip(), normal_style))

# Build PDF
print(f"Converting to PDF...")
doc.build(elements)
print(f"✅ PDF created: {pdf_file}")
print(f"📁 Location: c:\\Users\\HP\\OneDrive\\Pictures\\Documents\\fraudDetction\\{pdf_file}")
