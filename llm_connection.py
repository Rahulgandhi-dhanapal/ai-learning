from openai import OpenAI
from dotenv import load_dotenv
import os

#loading environment variables from .env file
load_dotenv()

api_key = os.getenv("openai_api_key")
print("api_key", api_key)

client = OpenAI(api_key=api_key)
print("OpenAI client initialized successfully!")
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "send the samlest response to test the connection with OpenAI"}
    ])
print("raw response from OpenAI:", response)
print("Response from OpenAI:", response.choices[0].message.content)
print("LLM connection test completed successfully!")