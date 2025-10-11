import os
from google import genai
from dotenv import load_dotenv
import streamlit as st

# Load environment variables from the .env file
load_dotenv()

# Get the API key from the environment variable
# api_key = os.getenv("GOOGLE_API_KEY")

api_key = st.secrets["api_keys"]["GOOGLE_API_KEY"]

# Function to interact with Google Gemini API
def analyze_text_with_gemini(text):
    try:
        # Ensure that the API key is loaded
        if not api_key:
            raise ValueError("API Key is missing. Please check your .env file.")
        
        # Initialize the Gemini client with the loaded API key
        client = genai.Client(api_key=api_key)
        
        # Call the Gemini model to generate content based on the input text
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # Model used for generating content
            contents=text,
        )

        # Check if the response is successful
        if response and hasattr(response, 'text'):
            return response.text  # Return the generated response text
        else:
            raise ValueError("Invalid response from the Gemini API.")
    
    except Exception as e:
        # Return a friendly error message
        return f"Error: {str(e)}"
