from flask import Flask, render_template, request, send_file
from fpdf import FPDF

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/gerar", methods=["POST"])
def gerar_pdf():
    nome = request.form["nome"]
    telefone = request.form["telefone"]
    email = request.form["email"]
    resumo = request.form["resumo"]
    experiencia = request.form["experiencia"]
    formacao = request.form["formacao"]

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # ===== CABEÇALHO =====
    pdf.set_text_color(37, 99, 235)  # Azul profissional
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 10, nome, ln=True)

    pdf.set_draw_color(37, 99, 235)
    pdf.set_line_width(1)
    pdf.line(10, 30, 200, 30)

    pdf.ln(8)

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", size=11)
    pdf.cell(0, 8, f"Telefone: {telefone} | Email: {email}", ln=True)

    pdf.ln(6)

    # ===== FUNÇÃO DE SEÇÃO =====
    def secao(titulo, texto):
        pdf.set_text_color(37, 99, 235)
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, titulo, ln=True)

        pdf.set_text_color(0, 0, 0)
        pdf.set_font("Helvetica", size=11)
        pdf.multi_cell(0, 8, texto)
        pdf.ln(4)

    secao("Resumo Profissional", resumo)
    secao("Experiência Profissional", experiencia)
    secao("Formação Acadêmica", formacao)

    caminho = "curriculo_profissional.pdf"
    pdf.output(caminho)

    return send_file(caminho, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

