from agents.analista_fundamental import AnalistaFundamentalAgent
from agents.tokenomics_agent import TokenomicsAgent
from agents.market_sentiment_agent import MarketSentimentAgent
from agents.security_agent import SecurityAgent
from agents.technical_agent import TechnicalAgent
from agents.regulatory_agent import RegulatoryAgent
from agents.report_assembler import ReportAssemblerAgent
from agents.mcp_agent import MCPAgent

def analizar_cripto(nombre_cripto):
    print(f"🚀 Iniciando análisis completo de la criptomoneda: {nombre_cripto.capitalize()}")

    fundamental = AnalistaFundamentalAgent().run(nombre_cripto)
    tokenomics = TokenomicsAgent().run(nombre_cripto)
    sentiment = MarketSentimentAgent().run(nombre_cripto)
    security = SecurityAgent().run(nombre_cripto)
    technical = TechnicalAgent().run(nombre_cripto)
    regulatory = RegulatoryAgent().run(nombre_cripto)

    output_path = ReportAssemblerAgent().build_report(
        nombre_cripto,
        fundamental,
        tokenomics,
        sentiment,
        security,
        technical,
        regulatory
    )

    print(f"📄 Informe generado exitosamente en: {output_path}")

def main():
    import sys
    if len(sys.argv) < 2:
        print("Uso: python main.py <coin_id>")
        return
    coin_id = sys.argv[1]
    mcp = MCPAgent()
    output_path, context = mcp.run(coin_id)
    print(f"Informe generado: {output_path}")

if __name__ == "__main__":
    main()
