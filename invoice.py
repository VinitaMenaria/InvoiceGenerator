from database import connect_db
from datetime import date
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
def generate_pdf(invoice_id, client, amount):
    if not os.path.exists("pdfs"):
        os.makedirs("pdfs")

    file_name = f"pdfs/invoice_{invoice_id}.pdf"

    pdf = canvas.Canvas(file_name, pagesize=A4)

    pdf.setFont("Helvetica", 14)
    pdf.drawString(50, 800, "INVOICE")

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, 760, f"Invoice ID: {invoice_id}")
    pdf.drawString(50, 740, f"Client Name: {client}")
    pdf.drawString(50, 720, f"Amount: Rs. {amount}")
    pdf.drawString(50, 700, f"Date: {date.today()}")
    pdf.line(50, 690, 550, 690)
    pdf.drawString(50, 660, "Thank you for your business!")

    pdf.save()
def save_invoice(client, amount):
    conn = connect_db()
    cursor = conn.cursor()
    amount = float(amount)
    cursor.execute(
        "INSERT INTO invoices (client, amount, date) VALUES (?, ?, ?)",
        (client, amount, date.today())
    )
    invoice_id = cursor.lastrowid
    conn.commit()
    conn.close()
    generate_pdf(invoice_id, client, amount)
