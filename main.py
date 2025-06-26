from app.controller import run_app
import streamlit as st
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))


if __name__ == "__main__":
    run_app()  # Calls the controller's run_app() function to start the app
