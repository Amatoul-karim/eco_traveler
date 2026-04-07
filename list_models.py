from google import genai
from config import Config

# Créer le client Gemini avec ta clé API
client = genai.Client(api_key=Config.GEMINI_API_KEY)

# Lister les modèles disponibles
for model in client.models.list():
    print(model.name)
