from fpdf import FPDF
import os

def generate_pdf(report,chart_path,ticker):

    pdf=FPDF()

    pdf.add_page()

    pdf.set_font("Arial",size=12)

    pdf.multi_cell(0,10,report)

    pdf.image(chart_path,x=10,y=150,w=180)

    os.makedirs("reports",exist_ok=True)

    path=f"reports/{ticker}_report.pdf"

    pdf.output(path)

    return path