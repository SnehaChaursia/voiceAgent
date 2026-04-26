import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def list_models():
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    models = client.models.list()
    for model in models.data:
        print(model.id)

if __name__ == "__main__":
    list_models()
