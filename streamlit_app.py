import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Vaishnavi's First Job", page_icon="🏛️", layout="wide", initial_sidebar_state="collapsed")

# The museum is a self-contained page in ./static, served by Streamlit's static file serving.
# Make its frame fill the whole window and hide Streamlit's own chrome.
st.markdown(
    """
    <style>
      header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {display:none !important;}
      html, body, .stApp {background:#07080f !important; overflow:hidden !important;}
      .block-container, [data-testid="stMainBlockContainer"] {padding:0 !important; max-width:100% !important;}
      [data-testid="stMain"] {padding:0 !important;}
      iframe {position:fixed !important; inset:0 !important; width:100vw !important; height:100vh !important; height:100dvh !important; border:0 !important; z-index:1000;}
    </style>
    """,
    unsafe_allow_html=True,
)

components.iframe("app/static/index.html", height=800, scrolling=True)
