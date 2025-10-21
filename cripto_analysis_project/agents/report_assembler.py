import os
from dotenv import load_dotenv
from openai import OpenAI
from docx import Document
from docx.shared import Inches
import matplotlib.pyplot as plt

# ✅ Cargar clave desde .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("❌ No se encontró la variable OPENAI_API_KEY en el archivo .env")

# ✅ Inicializar cliente
client = OpenAI(api_key=api_key)

class ReportAssemblerAgent:
    def __init__(self):
        self.output_dir = "output_reports"
        os.makedirs(self.output_dir, exist_ok=True)

    def build_report(self, nombre_cripto=None, fundamental=None, tokenomics=None, sentiment=None, security=None, technical=None, regulatory=None, context=None):
        """
        Si se pasa 'context', extrae los datos de ahí. Si no, usa los argumentos individuales.
        """
        if context is not None:
            nombre_cripto = context.get("coin_id")
            fundamental = context.get("fundamental", {})
            tokenomics = context.get("tokenomics", {})
            sentiment = context.get("sentiment", {})
            security = context.get("security", {})
            technical = context.get("technical", {})
            regulatory = context.get("regulatory", {})
            executive_summary = context.get("executive_summary", None)
        else:
            executive_summary = None

        print(f"📝 Generando informe Word de {nombre_cripto}...")
        doc = Document()
        doc.add_heading(f'Informe de Análisis: {nombre_cripto.upper()}', 0)

        # Resumen ejecutivo
        if executive_summary:
            doc.add_heading('Resumen Ejecutivo', level=0)
            doc.add_paragraph(executive_summary)

        # 1. Fundamentos
        doc.add_heading('1. Fundamentos del Proyecto', level=1)
        doc.add_paragraph(fundamental.get("whitepaper_summary", "Sin resumen."))
        doc.add_paragraph(fundamental.get("team_info", ""))
        doc.add_paragraph(fundamental.get("roadmap_info", ""))

        # 2. Tokenomics
        doc.add_heading('2. Tokenomics', level=1)
        info = tokenomics.get("info", {})
        for k, v in info.items():
            doc.add_paragraph(f"{k.capitalize().replace('_', ' ')}: {v}")
        doc.add_paragraph(tokenomics.get("tokenomics_summary", ""))

        # Gráfico de precios
        prices = tokenomics.get("historical_prices")
        if prices is not None and not prices.empty:
            fig, ax = plt.subplots(figsize=(6, 3))
            ax.plot(prices["date"], prices["price"], label="Precio USD")
            ax.set_title(f"Historial de Precio de {nombre_cripto.upper()}")
            ax.set_xlabel("Fecha")
            ax.set_ylabel("Precio (USD)")
            ax.legend()
            chart_path = os.path.join(self.output_dir, f"{nombre_cripto}_price_chart.png")
            fig.tight_layout()
            plt.savefig(chart_path)
            plt.close(fig)
            doc.add_picture(chart_path, width=Inches(6))

        # 3. Sentimiento
        doc.add_heading('3. Sentimiento del Mercado', level=1)
        doc.add_paragraph(sentiment.get("reddit_summary", ""))
        doc.add_paragraph(f"📍 Fuente Reddit: {sentiment.get('reddit_thread', '')}")

        # 4. Seguridad
        doc.add_heading('4. Seguridad y Auditoría', level=1)
        doc.add_paragraph(security.get("security_summary", ""))
        doc.add_paragraph(security.get("auditoria", ""))
        doc.add_paragraph(security.get("hacks_previos", ""))

        # 5. Tecnología
        doc.add_heading('5. Tecnología y Escalabilidad', level=1)
        doc.add_paragraph(technical.get("technical_summary", ""))

        # 6. Regulación
        doc.add_heading('6. Cumplimiento Legal y Regulatorio', level=1)
        doc.add_paragraph(regulatory.get("regulatory_summary", ""))
        doc.add_paragraph(f"📍 Noticias relacionadas: {regulatory.get('noticias_relacionadas', '')}")

        # Guardar
        output_path = os.path.join(self.output_dir, f"{nombre_cripto}_informe.docx")
        doc.save(output_path)
        print(f"✅ Informe guardado en: {output_path}")
        return output_path
