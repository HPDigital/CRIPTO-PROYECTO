# Re-crear fetch_data.py tras reinicio de entorno
import os
import requests
from dotenv import load_dotenv

# Cargar API Key si se necesita en futuras extensiones
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

def get_coin_info_from_coingecko(coin_id):
    """
    Obtiene información general de una criptomoneda desde CoinGecko.
    """
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            return {"error": f"Criptomoneda no encontrada: {coin_id}"}
        else:
            return {"error": f"Error {response.status_code} al consultar CoinGecko"}
    except Exception as e:
        return {"error": f"Excepción al consultar CoinGecko: {str(e)}"}

def get_top_reddit_titles(subreddit, limit=10):
    """
    Simula un scraping básico de títulos populares en un subreddit de criptomonedas.
    (Usar con BeautifulSoup desde el agente de sentimiento)
    """
    url = f"https://www.reddit.com/r/{subreddit}/top/?t=week"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.text
        else:
            return ""
    except Exception:
        return ""