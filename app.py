# app.py
"""Main entry point for the Sentiment Analysis Dashboard."""
import streamlit as st
from config import POSITIVE_EMOJI, NEGATIVE_EMOJI  # if needed for any extra logic
from model_loader import load_sentiment_pipeline
from ui_components import (
    setup_page, render_header, get_user_input,
    display_result, render_examples, render_footer
)

def main():
    # 1. Configure the page
    setup_page()
    
    # 2. Show header and description
    render_header()
    
    # 3. Load the model (cached)
    sentiment_pipeline = load_sentiment_pipeline()
    
    # 4. Get user input
    user_input = get_user_input()
    
    # 5. Analyze button
    if st.button("Analyze Sentiment", type="primary"):
        if user_input.strip():
            with st.spinner("Analyzing..."):
                result = sentiment_pipeline(user_input)[0]
            display_result(result['label'], result['score'])
        else:
            st.warning("Please enter some text to analyze.")
    
    # 6. Show examples (collapsible)
    render_examples()
    
    # 7. Footer
    render_footer()

if __name__ == "__main__":
    main()