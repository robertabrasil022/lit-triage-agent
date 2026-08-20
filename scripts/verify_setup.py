import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

response = client.messages.create(
    model="claude-haiku-4-5-20251001",  # modelo mais barato, serve só pra testar a chave
    max_tokens=20,
    messages=[{"role": "user", "content": "Responda só com a palavra: funcionando"}]
)

print(response.content[0].text)