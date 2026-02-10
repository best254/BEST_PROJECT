from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

# PDF output
pdf_file = "CV_Raddieh.pdf"
doc = SimpleDocTemplate(pdf_file, pagesize=A4)
styles = getSampleStyleSheet()
story = []

# Helper function to add section
def add_section(title, content):
    story.append(Paragraph(f"<b>{title}</b>", styles['Heading2']))
    story.append(Spacer(1, 6))
    story.append(Paragraph(content, styles['Normal']))
    story.append(Spacer(1, 12))

# Add sections
add_section("RADDIEH", "📍 Nairobi, Kenya\n📞 +254 XXXXXXXX\n✉️ your.email@example.com")

add_section("PROFESSIONAL SUMMARY",
"Disciplined, motivated, and reliable professional with hands-on experience in mechanical & electrical systems, IT & digital tools, customer service, sales, and team coordination. Adaptable, accountable, and quick to learn. Thrives under pressure and takes initiative.")

add_section("KEY SKILLS",
"- Mechanical systems & basic electrical work\n- IT & digital operations\n- Sales management & revenue tracking\n- Worker coordination & leadership\n- Problem-solving & decision-making\n- Customer engagement\n- Professionalism & integrity")

add_section("WORK EXPERIENCE",
"Super App – Nairobi | Operations & Sales | Jan 2026 – Present\n- Managed daily sales & digital payments (M-PESA, cash, mobile wallets)\n- Tracked revenue & inventory accurately\n- Coordinated workers & ensured targets were met\n- Provided professional customer service\n\nFreelance / Short-Term Technical Work | 2024 – 2025\n- Assisted with mechanical & electrical tasks\n- Troubleshot technical problems\n- Adapted to multiple workplace environments")

add_section("EDUCATION & CERTIFICATIONS",
"- Mechanical Engineering Training – PC Kinyanjui Technical Institute\n- Certificate in Business Management – [Institute Name]")

add_section("ACHIEVEMENTS",
"- Consistent sales & revenue growth\n- Trained & supervised workers efficiently\n- Recognized for leadership, reliability & problem-solving")

add_section("REFERENCES", "Available upon request")

# Build PDF
doc.build(story)
print(f"PDF created: {pdf_file}")
