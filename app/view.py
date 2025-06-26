import streamlit as st

# Creates the Streamlit UI for user input
def create_interface():
    st.title("Text Analysis with Google Gemini")
    user_input = st.text_area("Enter text to analyze:", "")

    if st.button("Analyze"):
        if user_input:
            return user_input
        else:
            st.error("Please enter some text.")  # Error if no input is provided
            return None
