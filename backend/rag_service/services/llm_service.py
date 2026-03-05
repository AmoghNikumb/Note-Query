import requests
import json
from config import Config

class LLMService:
    @staticmethod
    def query_llm(prompt: str):
        payload = {
            "model": Config.LLM_MODEL_NAME,
            "messages": [
                {"role": "system", "content": "You answer questions using provided documents."},
                {"role": "user", "content": prompt}
            ],
            "temperature": Config.LLM_TEMPERATURE
        }

        try:
            response = requests.post(
                Config.LM_STUDIO_API_URL,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            print(f"Error communicating with LM Studio: {e}")
            return "I encountered an error while trying to generate an answer."
        except (KeyError, IndexError) as e:
            print(f"Error parsing LLM response: {e}")
            return "Error parsing response from LLM."

llm_service = LLMService()
