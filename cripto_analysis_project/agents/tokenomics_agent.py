import pandas as pd
import datetime
import requests

class TokenomicsAgent:
    def run(self, context):
        coin_id = context["coin_id"]
        try:
            # Validamos que coin_id sea un string
            if not isinstance(coin_id, str):
                raise ValueError("coin_id debe ser una cadena de texto.")

            # Llamamos a la API de CoinGecko para obtener info básica de la moneda
            url_info = f"https://api.coingecko.com/api/v3/coins/{coin_id}"
            response_info = requests.get(url_info)
            if response_info.status_code != 200:
                raise Exception("No se pudo obtener la información del token.")

            coin_data = response_info.json()
            market_data = coin_data.get("market_data", {})

            info = {
                "current_price_usd": market_data.get("current_price", {}).get("usd", "N/A"),
                "market_cap": market_data.get("market_cap", {}).get("usd", "N/A"),
                "circulating_supply": market_data.get("circulating_supply", "N/A"),
                "total_supply": market_data.get("total_supply", "N/A")
            }

            # Obtenemos precios históricos (últimos 2 años)
            today = datetime.date.today()
            last_year = today - datetime.timedelta(days=365*2)
            url_history = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart?vs_currency=usd&days=max"
            response_history = requests.get(url_history)
            prices = []
            if response_history.status_code == 200:
                data = response_history.json()
                for price_point in data["prices"]:
                    dt = datetime.datetime.fromtimestamp(price_point[0] / 1000.0)
                    if dt.date() >= last_year:
                        prices.append({"date": dt.date(), "price": price_point[1]})
            prices_df = pd.DataFrame(prices)

            context["tokenomics"] = {
                "info": info,
                "tokenomics_summary": "",
                "historical_prices": prices_df
            }
            context["history"].append("tokenomics")
            return context

        except Exception as e:
            context["tokenomics"] = {
                "info": {},
                "tokenomics_summary": f"Error al obtener datos tokenómicos: {str(e)}",
                "historical_prices": pd.DataFrame()
            }
            context["history"].append("tokenomics:error")
            return context
