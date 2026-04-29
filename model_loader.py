"""Handle loading and caching of the sentiment analysis model."""

from transformers import pipeline
import streamlit as st 
from config import MODEL_NAME

@st.cache_resource
def load_sentiment_pipeline():
    """
    Load the sentiment analysis pipeline with caching.
    The model is downloaded only once and reused across sessions.
    """
    return pipeline(
        "sentiment-analysis",
        model=MODEL_NAME
    )