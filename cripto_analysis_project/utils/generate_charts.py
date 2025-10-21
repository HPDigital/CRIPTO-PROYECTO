
import os
import matplotlib.pyplot as plt

def plot_price_chart(prices_df, crypto_name, output_dir="output_reports"):
    """
    Genera y guarda un gráfico de línea con el historial de precios.
    """
    if prices_df is None or prices_df.empty:
        print("⚠️ No hay datos de precios disponibles para graficar.")
        return None

    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot(prices_df["date"], prices_df["price"], label="Precio USD", color="blue")
    ax.set_title(f"Historial de Precio de {crypto_name.upper()}")
    ax.set_xlabel("Fecha")
    ax.set_ylabel("Precio (USD)")
    ax.legend()

    os.makedirs(output_dir, exist_ok=True)
    chart_path = os.path.join(output_dir, f"{crypto_name}_price_chart.png")
    fig.tight_layout()
    plt.savefig(chart_path)
    plt.close(fig)

    print(f"📈 Gráfico de precios guardado en: {chart_path}")
    return chart_path