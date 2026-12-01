import os
from dotenv import load_dotenv
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = Groq(api_key=os.getenv("GROQ_API_KEY"))
client = Groq(api_key =  GROQ_API_KEY)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": "What is the PM of India?"}],
)
print(response.choices[0].message.content)


# Models that work on the free plan:
# openai/gpt-oss-20b