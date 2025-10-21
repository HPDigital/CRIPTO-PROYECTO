
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

class RegulatoryAgent:
    def run(self, context):
        coin_id = context["coin_id"]
        try:
            prompt = f"¿Qué riesgos legales o regulatorios existen para el proyecto de criptomoneda {coin_id} en diferentes países?"
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            context["regulatory"] = {
                "regulatory_summary": response.choices[0].message.content,
                "noticias_relacionadas": f"https://cointelegraph.com/tags/{coin_id}"
            }
            context["history"].append("regulatory")
            return context
        except Exception as e:
            context["regulatory"] = {
                "regulatory_summary": f"Error al generar análisis regulatorio con GPT: {str(e)}",
                "noticias_relacionadas": f"https://cointelegraph.com/tags/{coin_id}"
            }
            context["history"].append("regulatory:error")
            return context