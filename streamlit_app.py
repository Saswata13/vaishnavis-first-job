import streamlit as st

# The museum now lives on GitHub Pages (always on, no sleeping). This app only forwards visitors there.
URL = "https://saswata13.github.io/vaishnavis-first-job/"

st.set_page_config(page_title="Vaishnavi's First Job", page_icon="🏛️", layout="centered", initial_sidebar_state="collapsed")
st.markdown(f'<meta http-equiv="refresh" content="0; url={URL}">', unsafe_allow_html=True)
st.markdown(
    """
    <style>
      header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display:none !important;}
      html, body, .stApp {background:#07080f !important; color:#f3e9d2 !important;}
      .stApp h1 {font-family: Georgia, serif; text-align:center; color:#f3e9d2;}
    </style>
    """,
    unsafe_allow_html=True,
)
st.title("Vaishnavi's First Job")
st.write("The museum has moved to a new home.")
st.link_button("Step inside the museum", URL, type="primary", use_container_width=True)
