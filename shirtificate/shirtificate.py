from fpdf import FPDF

pdf = FPDF()
pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.add_page()
pdf.set_font("helvetica", style="B", size=30)
page_width = pdf.w

def txt_centre(txt, txt_y):
    text_width = pdf.get_string_width(txt)
    txt_x = (page_width - text_width) / 2
    pdf.text(txt_x, txt_y, txt)

txt_centre("CS50 Shirtificate", 20)

# Image
img_w = 170
img_x = (page_width - img_w) / 2
pdf.image("shirtificate.png", x=img_x, y=30, w=img_w)

# Overlay text
over_txt = f"{input("Name: ")} took CS50"
pdf.set_text_color(255, 255, 255)   # white
pdf.set_font("helvetica", style="B", size=25)
txt_centre(over_txt, 75)

pdf.output("shirtificate.pdf")
