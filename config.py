# config.py
"""Store all configuration variables in one place."""

# Streamlit page settings
PAGE_TITLE = "Sentiment Analysis Dashboard"
PAGE_ICON = "😊"
LAYOUT = "centered"

# Model settings
MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"

# UI texts
APP_DESCRIPTION = """
This app uses a **pre-trained transformer model** from Hugging Face to analyze the sentiment of your text.
Just type or paste text below and see the result instantly.
"""

POSITIVE_EMOJI = "✅"
NEGATIVE_EMOJI = "❌"
POSITIVE_COLOR = "green"
NEGATIVE_COLOR = "red"