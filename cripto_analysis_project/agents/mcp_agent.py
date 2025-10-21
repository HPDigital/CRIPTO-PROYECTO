# Model Context Protocol (MCP) - Estructura y utilidades

import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def init_mcp_context(coin_id):
    """
    Inicializa el contexto MCP estándar para el flujo de agentes.
    """
    return {
        "mcp_version": "1.1",
        "coin_id": coin_id,
        "fundamental": {},
        "tokenomics": {},
        "sentiment": {},
        "security": {},
        "technical": {},
        "regulatory": {},
        "executive_summary": "",
        "history": []  # Opcional: registro de pasos previos
    }

from agents.analista_fundamental import AnalistaFundamentalAgent
from agents.tokenomics_agent import TokenomicsAgent
from agents.market_sentiment_agent import MarketSentimentAgent
from agents.security_agent import SecurityAgent
from agents.technical_agent import TechnicalAgent
from agents.regulatory_agent import RegulatoryAgent
from agents.report_assembler import ReportAssemblerAgent

class MCPAgent:
    def __init__(self):
        self.agents = [
            AnalistaFundamentalAgent(),
            TokenomicsAgent(),
            MarketSentimentAgent(),
            SecurityAgent(),
            TechnicalAgent(),
            RegulatoryAgent()
        ]
        self.report_assembler = ReportAssemblerAgent()

    def log_step(self, step, context):
        print(f"[MCP] Paso: {step}")
        context["history"].append(step)

    def generate_executive_summary(self, context):
        print("[MCP] Generando resumen ejecutivo con OpenAI...")
        try:
            # Construir un prompt con los resultados de los agentes
            prompt = (
                f"Eres un analista senior. Resume en 5-8 líneas, para un directivo, los puntos clave del análisis de la criptomoneda {context['coin_id']}\n"
                f"Fundamentos: {context['fundamental']}\n"
                f"Tokenomics: {context['tokenomics']}\n"
                f"Sentimiento: {context['sentiment']}\n"
                f"Seguridad: {context['security']}\n"
                f"Tecnología: {context['technical']}\n"
                f"Regulación: {context['regulatory']}\n"
            )
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )
            summary = response.choices[0].message.content
            context["executive_summary"] = summary
            self.log_step("executive_summary", context)
        except Exception as e:
            context["executive_summary"] = f"Error al generar resumen ejecutivo: {str(e)}"
            self.log_step("executive_summary:error", context)
        return context

    def run(self, coin_id):
        context = init_mcp_context(coin_id)
        for agent in self.agents:
            agent_name = agent.__class__.__name__
            print(f"[MCP] Ejecutando agente: {agent_name}")
            context = agent.run(context)
            self.log_step(agent_name, context)
        # Resumen ejecutivo avanzado
        context = self.generate_executive_summary(context)
        # Ensamblar el informe final
        output_path = self.report_assembler.build_report(
            nombre_cripto=context["coin_id"],
            fundamental=context["fundamental"],
            tokenomics=context["tokenomics"],
            sentiment=context["sentiment"],
            security=context["security"],
            technical=context["technical"],
            regulatory=context["regulatory"],
            context=context
        )
        return output_path, context 