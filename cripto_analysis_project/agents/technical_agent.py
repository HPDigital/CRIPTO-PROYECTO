import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

class TechnicalAgent:
    def run(self, context):
        coin_id = context["coin_id"]
        try:
            prompt = f"Analiza la tecnología y escalabilidad del proyecto {coin_id}. Incluye consenso, velocidad, fees, compatibilidad con otras redes, etc."
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            context["technical"] = {
                "technical_summary": response.choices[0].message.content
            }
            context["history"].append("technical")
            return context
        except Exception as e:
            context["technical"] = {
                "technical_summary": f"Error al generar resumen técnico con GPT: {str(e)}"
            }
            context["history"].append("technical:error")
            return context