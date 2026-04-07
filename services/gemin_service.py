from google import genai
from config import Config

client = genai.Client(api_key=Config.GEMINI_API_KEY)

def get_eco_plan(destination_description, activities):
    prompt = f"""
    Destination : {destination_description}
    Activités prévues : {activities}

    Pour chaque activité, propose une alternative plus écologique.
    """

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",  # modèle valide
        contents=prompt
    )

    return {
        "destination": destination_description,
        "suggestions": response.text
    }
