import io
from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from docx import Document


def export_docx(text: str) -> bytes:
    """Create DOCX bytes from plain text resume."""
    doc = Document()
    for line in text.splitlines():
        doc.add_paragraph(line)

    output = io.BytesIO()
    doc.save(output)
    return output.getvalue()


def export_pdf(text: str) -> bytes:
    """Create PDF bytes from plain text resume in ATS-friendly single column."""
    output = io.BytesIO()
    pdf = canvas.Canvas(output, pagesize=LETTER)

    width, height = LETTER
    x_margin = 50
    y = height - 50
    line_height = 14

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            y -= line_height
            continue

        while line:
            chunk = line[:110]
            line = line[110:]
            pdf.drawString(x_margin, y, chunk)
            y -= line_height
            if y < 50:
                pdf.showPage()
                y = height - 50

    pdf.save()
    return output.getvalue()
