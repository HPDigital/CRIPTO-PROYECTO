import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

class SecurityAgent:
    def run(self, context):
        coin_id = context["coin_id"]
        try:
            summary = f"Revisar en: https://www.certik.com/projects/{coin_id}"
            hacks = f"Revisar incidentes en https://www.rekt.news/ o https://web3isgoinggreat.com/"
            try:
                gpt_resp = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "user", "content": f"¿Qué antecedentes de seguridad y auditoría se conocen de la criptomoneda {coin_id}?"}
                    ]
                )
                summary += "\n" + gpt_resp.choices[0].message.content
            except Exception as e:
                summary += f"\nError al consultar GPT sobre seguridad: {str(e)}"
            context["security"] = {
                "security_summary": summary,
                "auditoria": f"https://www.certik.com/projects/{coin_id}",
                "hacks_previos": hacks
            }
            context["history"].append("security")
            return context
        except Exception as e:
            context["security"] = {
                "security_summary": f"Error general en seguridad: {str(e)}",
                "auditoria": "",
                "hacks_previos": ""
            }
            context["history"].append("security:error")
            return context