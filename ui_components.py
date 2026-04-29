# ui_components.py
"""Define reusable UI components to keep app.py clean."""
import streamlit as st
from config import (
    PAGE_TITLE, PAGE_ICON, LAYOUT, APP_DESCRIPTION,
    POSITIVE_EMOJI, NEGATIVE_EMOJI, POSITIVE_COLOR, NEGATIVE_COLOR
)

def setup_page():
    """Configure Streamlit page (must be called first)."""
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
        layout=LAYOUT
    )

def render_header():
    """Display title and description."""
    st.title(f"{PAGE_ICON} {PAGE_TITLE}")
    st.markdown(APP_DESCRIPTION)

def get_user_input():
    """Create text area and return user input."""
    return st.text_area(
        "Enter your text here:",
        height=150,
        placeholder="e.g., I absolutely loved this movie! It was fantastic."
    )

def display_result(label, score):
    """
    Show sentiment result with appropriate emoji, color, and progress bar.
    
    Args:
        label (str): 'POSITIVE' or 'NEGATIVE'
        score (float): confidence between 0 and 1
    """
    if label == "POSITIVE":
        emoji = POSITIVE_EMOJI
        color = POSITIVE_COLOR
    else:
        emoji = NEGATIVE_EMOJI
        color = NEGATIVE_COLOR
    
    # Use HTML to color the text (optional, but works with st.markdown)
    st.success(f"**Sentiment:** {emoji} {label}")
    st.metric("Confidence Score", f"{score:.2%}")
    st.progress(score)
    st.caption(f"The model is {score:.1%} confident that the sentiment is {label.lower()}.")

def render_examples():
    """Show collapsible section with example texts."""
    with st.expander("📝 Example texts to try"):
        st.markdown("""
        **Positive examples:**
        - "I am very happy with this product!"
        - "The weather today is beautiful and sunny."
        - "What a wonderful performance, truly inspiring."
        
        **Negative examples:**
        - "This is the worst meal I've ever had."
        - "I'm feeling very sad and disappointed."
        - "The service was terrible and rude."
        """)

def render_footer():
    """Display footer at the bottom of the app."""
    st.markdown("---")
    st.caption("Built with ❤️ using Streamlit & Hugging Face Transformers (DistilBERT)")