from model import analyze_text_with_gemini  # Importing model function to interact with API
from view import create_interface  # Importing view function to create UI
import streamlit as st

# This function orchestrates the whole process
def run_app():
    # Step 1: Get user input from Streamlit UI
    user_input = create_interface()
    
    # Step 2: If user input is provided, proceed with the analysis
    if user_input:
        with st.spinner('Analyzing your input...'):
            # Step 3: Call the model to analyze the input
            output = analyze_text_with_gemini(user_input)
        
            # Step 4: Display the output or handle errors
            if output:
                st.subheader("Analysis Output:")
                st.write(output)  # Display the result from the model
            else:
                st.error("An error occurred while processing your request. Please try again.")
    else:
        # Step 5: Handle case where no input is provided
        st.warning("Please enter some details about your company to get analysis.")
