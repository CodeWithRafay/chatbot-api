import requests

API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.1"
HEADERS = {"Authorization": "Bearer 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"}

def generate_response(prompt):
    formatted_prompt = f"""
    You are a professional cybersecurity assistant.
    Answer clearly and step-by-step.

    Question: {prompt}
    Answer:
    """

    response = requests.post(API_URL, headers=HEADERS, json={"inputs": formatted_prompt})
    return response.json()[0]["generated_text"]
