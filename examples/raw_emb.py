from openai import OpenAI

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPEN_API_KEY", None)

if not api_key:
    raise Exception("Open API key not set! Please check your env or your .env file")

client = OpenAI(api_key=api_key)

responseA = client.embeddings.create(
    input="Michael Jackson", model="text-embedding-3-small"
)

responseB = client.embeddings.create(
    input="King of pop", model="text-embedding-3-small"
)

print(responseA.data[0].embedding[0])
print(responseB.data[0].embedding[0])
