import streamlit as st
from agents.mcp_agent import MCPAgent

st.set_page_config(page_title="Cripto Analysis MCP", layout="centered")
st.title("🔎 Análisis Colaborativo de Criptomonedas (MCP)")

coin_id = st.text_input("ID de la criptomoneda (CoinGecko)", value="solana")
run_btn = st.button("Generar Informe")

if run_btn and coin_id:
    with st.spinner("Ejecutando análisis colaborativo..."):
        mcp = MCPAgent()
        output_path, context = mcp.run(coin_id)
    st.success(f"Informe generado para {coin_id}!")
    if context.get("executive_summary"):
        st.subheader("Resumen Ejecutivo")
        st.write(context["executive_summary"])
    with open(output_path, "rb") as file:
        st.download_button(
            label="📥 Descargar Informe Word",
            data=file,
            file_name=f"{coin_id}_informe.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
    st.json(context["history"])
else:
    st.info("Ingresa el ID de la criptomoneda y haz clic en 'Generar Informe'. Ejemplo: solana, bitcoin, ethereum")
