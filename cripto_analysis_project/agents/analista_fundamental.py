import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

class AnalistaFundamentalAgent:
    def run(self, context):
        coin_id = context["coin_id"]
        try:
            name = coin_id if isinstance(coin_id, str) else "proyecto"
            whitepaper_summary = f"No se encontró whitepaper para {name}."
            homepage = f"https://www.coingecko.com/es/monedas/{name}"
            team_info = f"Consulta CoinGecko o la página oficial para información del equipo de {name}."
            roadmap_info = f"Consulta el roadmap oficial de {name} si está disponible en su sitio web."

            context["fundamental"] = {
                "whitepaper_summary": whitepaper_summary,
                "team_info": team_info,
                "roadmap_info": roadmap_info,
                "homepage": homepage
            }
            context["history"].append("fundamental")
            return context
        except Exception as e:
            context["fundamental"] = {
                "whitepaper_summary": f"Error al analizar fundamentos: {str(e)}",
                "team_info": "",
                "roadmap_info": "",
                "homepage": ""
            }
            context["history"].append("fundamental:error")
            return context
