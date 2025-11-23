# import requests
# from .config import GROQ_API_KEY, GROQ_MODEL

# def generate_sql_from_llm(prompt: str) -> str:
#     """Send natural language prompt to Groq LLM and get SQL."""
    
#     url = "https://api.groq.com/openai/v1/chat/completions"

#     headers = {
#         "Authorization": f"Bearer {GROQ_API_KEY}",
#         "Content-Type": "application/json"
#     }

#     payload = {
#         "model": GROQ_MODEL,
#         "messages": [
#             {
#                 "role": "user",
#                 "content": f"Generate only SQL query for this request: {prompt}"
#             }
#         ]
#     }

#     response = requests.post(url, headers=headers, json=payload)
#     response.raise_for_status()

#     return response.json()["choices"][0]["message"]["content"].strip()


import requests
from .config import GROQ_API_KEY, GROQ_MODEL

def clean_sql(text: str):
    """Remove ```sql markdown formatting."""
    text = text.replace("```sql", "")
    text = text.replace("```", "")
    return text.strip()

def generate_sql_from_llm(prompt: str):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "user", "content": f"Write only SQL for: {prompt}"}
        ]
    }

    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()

    raw_sql = response.json()["choices"][0]["message"]["content"].strip()
    return clean_sql(raw_sql)