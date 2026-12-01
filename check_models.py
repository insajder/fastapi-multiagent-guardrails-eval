import os
from groq import Groq

if not os.environ.get("GROQ_API_KEY"):
  print("ERROR: GROQ_API_KEY environment variable is not set!")
  exit()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

print("=== Fetching available models from Groq API ===")

try:
  models = client.models.list()

  print(f"\nFound {len(models.data)} available models on your account:\n")
  for model in models.data:
    print(f"- {model.id}")

except Exception as e:
  print(f"Error fetching models: {e}")