import os
from openai import OpenAI
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from utils.fetch_data import get_top_reddit_titles

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

class MarketSentimentAgent:
    def run(self, context):
        coin_id = context["coin_id"]
        subreddit = f"{coin_id}crypto"
        html = get_top_reddit_titles(subreddit)
        if not html:
            context["sentiment"] = {
                "reddit_summary": "No se pudo obtener contenido de Reddit.",
                "reddit_thread": f"https://www.reddit.com/r/{subreddit}/top/?t=week"
            }
            context["history"].append("sentiment:error")
            return context
        soup = BeautifulSoup(html, "html.parser")
        titles = [tag.text for tag in soup.find_all("h3")][:10]
        combined_text = "\n".join(titles)
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": f"Resume el sentimiento general sobre {coin_id} en estas publicaciones:\n{combined_text}"}
                ]
            )
            summary = response.choices[0].message.content
        except Exception as e:
            summary = f"Error al analizar sentimiento con GPT: {str(e)}"
        context["sentiment"] = {
            "reddit_summary": summary,
            "reddit_thread": f"https://www.reddit.com/r/{subreddit}/top/?t=week"
        }
        context["history"].append("sentiment")
        return context