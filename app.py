import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from load_data import load_data

st.set_page_config(
    page_title="ESG Roadmap Report Generator",
    page_icon="📋",
    layout="wide"
)

if "data_update_status" not in st.session_state:
    st.session_state["data_update_status"] = False

#st.title("ESG Roadmap Report Generator")
st.html(
    """
    <h1 style="text-align: center;">
        ESG Roadmap Report Generator
    </h1>
    """
)

with st.sidebar:
    
    now = datetime.now().strftime("%B %d, %Y")
    st.markdown(f"Today's Date: **{now}**")
    update_data_button = st.button("Update The Data")
    if update_data_button:
        df = load_data()
        st.session_state["data_update_status"] = True
        st.success("Latest Data Pulled Successfully!")
