import streamlit as st
import streamlit.components.v1 as components
import os
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HTML_1 = os.path.join(BASE_DIR, "nifty_dashboard_live.html")
HTML_2 = os.path.join(BASE_DIR, "nifty_intelligence.html")

st.set_page_config(
    page_title="NIFTY Live Terminal",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
.stApp { background-color: #050b12; }
header, footer { visibility: hidden; }
.block-container { padding: 0rem; max-width: 100%; }
</style>
""", unsafe_allow_html=True)

# Same style auto-refresh as Streamlit dashboard
placeholder = st.empty()

with placeholder.container():
    tab1, tab2 = st.tabs(["📈 NIFTY MC TERMINAL", "🧠 STOCK INTELLIGENCE"])

    with tab1:
        with open(HTML_1, "r", encoding="utf-8", errors="ignore") as f:
            components.html(f.read(), height=1500, scrolling=True)

    with tab2:
        with open(HTML_2, "r", encoding="utf-8", errors="ignore") as f:
            components.html(f.read(), height=1500, scrolling=True)

time.sleep(60)
st.rerun()