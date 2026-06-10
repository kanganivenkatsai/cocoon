import streamlit as st
from app_pages import winddown, routine

st.set_page_config(
    page_title="Cocoon",
    page_icon="🦋",
    layout="wide"
)

def load_css():
    try:
        with open("assets/style.css", "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_css()

if "session_history" not in st.session_state:
    st.session_state.session_history = []

with st.sidebar:
    st.markdown('<div class="logo-box">', unsafe_allow_html=True)
    st.image("assets/logo.png", width=240)
    st.markdown('</div>', unsafe_allow_html=True)

page = st.sidebar.radio(
    "Choose your space",
    ["🫧 Stress Detox", "🌿 Daily Health Routine"]
)
st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div class="sidebar-quote">
        A gentle wellness space for stress reset and daily health planning.
    </div>
    """,
    unsafe_allow_html=True
)

if page == "🫧 Stress Detox":
    winddown.render()
else:
    routine.render()