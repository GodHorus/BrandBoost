from model import analyze_text_with_gemini  # Importing model function to interact with API
from view import create_interface  # Importing view function to create UI
import streamlit as st

# This function orchestrates the whole process
def run_app():
    user_input = create_interface()  # Get user input from Streamlit UI
    
    if user_input:  # If the user entered text
        output = analyze_text_with_gemini(user_input)  # Call the model to analyze the input
        
        if output:
            st.subheader("Analysis Output:")
            st.write(output)  # Display the result from the model
        else:
            st.error("No response from the model.")
