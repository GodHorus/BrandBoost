import os
from google import genai
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Get the API key from the environment variable
api_key = os.getenv("GOOGLE_API_KEY")

# Function to interact with Google Gemini API
def analyze_text_with_gemini(text):
    # Initialize the Gemini client with the loaded API key
    client = genai.Client(api_key=api_key)

    # Call the Gemini model to generate content based on the input text
    response = client.models.generate_content(
        model="gemini-2.5-flash",  # Model used for generating content
        contents=text,
    )

    return response.text  # Return the generated response text
