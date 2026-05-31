from reportlab.lib.pagesizes import landscape
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import qrcode
import datetime
import random

def generate_certificate(
    student_name,
    course_name
):

    certificate_id = (
        "EDU-" +
        str(random.randint(100000,999999))
    )

    filename = (
        f"{student_name}_certificate.pdf"
    )

    qr = qrcode.make(
        certificate_id
    )

    qr.save("temp_qr.png")

    pdf = canvas.Canvas(
        filename,
        pagesize=landscape((1000,700))
    )

    width = 1000
    height = 700

    # Outer Border
    pdf.setStrokeColor(
        colors.gold
    )

    pdf.setLineWidth(8)

    pdf.rect(
        20,
        20,
        width-40,
        height-40
    )

    # Inner Border

    pdf.setStrokeColor(
        colors.darkblue
    )

    pdf.setLineWidth(2)

    pdf.rect(
        35,
        35,
        width-70,
        height-70
    )

    # Logo

    try:

        pdf.drawImage(
            "assets/logo.png",
            430,
            560,
            width=120,
            height=80
        )

    except:
        pass

    # Title

    pdf.setFont(
        "Helvetica-Bold",
        30
    )

    pdf.drawCentredString(
        width/2,
        520,
        "CERTIFICATE OF COMPLETION"
    )

    # Text

    pdf.setFont(
        "Helvetica",
        18
    )

    pdf.drawCentredString(
        width/2,
        460,
        "This Certificate is Proudly Presented To"
    )

    # Student

    pdf.setFont(
        "Helvetica-Bold",
        32
    )

    pdf.setFillColor(
        colors.darkblue
    )

    pdf.drawCentredString(
        width/2,
        400,
        student_name
    )

    pdf.setFillColor(
        colors.black
    )

    # Course

    pdf.setFont(
        "Helvetica",
        18
    )

    pdf.drawCentredString(
        width/2,
        340,
        "For Successfully Completing"
    )

    pdf.setFont(
        "Helvetica-Bold",
        24
    )

    pdf.drawCentredString(
        width/2,
        300,
        course_name
    )

    # Date

    today = datetime.date.today()

    pdf.setFont(
        "Helvetica",
        14
    )

    pdf.drawString(
        80,
        150,
        f"Completion Date: {today}"
    )

    # Certificate ID

    pdf.drawString(
        80,
        120,
        f"Certificate ID: {certificate_id}"
    )

    # Signature

    pdf.line(
        700,
        150,
        900,
        150
    )

    pdf.drawString(
        750,
        130,
        "Instructor Signature"
    )

    # QR

    pdf.drawImage(
        "temp_qr.png",
        820,
        60,
        width=100,
        height=100
    )

    # Footer

    pdf.setFont(
        "Helvetica-Bold",
        14
    )

    pdf.drawCentredString(
        width/2,
        80,
        "EduLearn AI Learning Platform"
    )

    pdf.save()

    return filename