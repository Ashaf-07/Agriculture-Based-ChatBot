# chatbot_logic.py

import os
import requests
from dotenv import load_dotenv
from data_loader import search_data

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")  
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama3-8b-8192"

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set! Please set it in your environment or .env file.")

headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

def get_chat_response(query):
    context_info = search_data(query)

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are an expert assistant in agriculture and weather forecasting."},
            {"role": "user", "content": f"{context_info}\n\nQuestion: {query}"}
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()
        return result['choices'][0]['message']['content']
    except requests.exceptions.RequestException as e:
        return f"Error: {str(e)}"
    except KeyError:
        return "Error: Unexpected response from GROQ API."
