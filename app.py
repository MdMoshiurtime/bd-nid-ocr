# Launcher for Hugging Face Spaces (Streamlit)
# Keeps your repo layout intact by importing the existing app module.
import os, sys
# If your code isn't in the working dir, adjust the path here.
sys.path.append(".")
from app.streamlit_app import *  # noqa
