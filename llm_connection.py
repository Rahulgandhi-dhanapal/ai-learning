from openai import OpenAI
from dotenv import load_dotenv
import os
import requests

#loading environment variables from .env file
current_dir = os.path.dirname(__file__)
base_dir = (os.path.join(current_dir, 'config/.env'))
load_dotenv(dotenv_path=base_dir)

provider = os.getenv("provider")
api_key = os.getenv("openai_api_key")
openai_model = os.getenv("openai_model")
ollama_model = os.getenv("ollama_model")
client = OpenAI(api_key=api_key)

#variable to hold the response from the llm provider
message = []

def llm_hub(prompt):
    if provider == "openai":
        return call_openai(prompt)
    elif provider == "ollama":
        return call_ollama(prompt)

def call_openai(messages):
    response = client.chat.completions.create(
        model=openai_model,
        messages=messages)
    return response.choices[0].message.content

def call_ollama(messages):
    url = "http://localhost:11434/api/generate"
    
    prompt=""
    for msg in messages:
        prompt += f"{msg['role']}: {msg['content']}\n"
        
    data = {
        "model": ollama_model,
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(url, json=data)
    return response.json()["response"]
        
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    message.append({"role": "user", "content": user_input})
    response = llm_hub(message)
    message.append({"role": "assistant", "content": response})
    print("AI: ", response)