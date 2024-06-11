import os
import base64
import time
import streamlit as st
import streamlit.components.v1 as components
#from streamlit_extras.app_logo import add_logo
from datetime import datetime
from load_data import load_data

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

st.set_page_config(
    page_title="ESG Roadmap Report Generator",
    page_icon="📋",
    layout="wide"
)


def add_logo():
    """
    Add logo to the sidebar, above multipage selection
    """
    
    image_path = f"{current_dir}/img/logo-modified.png"
    
    # Convert image to base64 string
    with open(image_path, "rb") as img_file:
        base64_string = base64.b64encode(img_file.read()).decode()
    
   
    st.markdown(
        f"""
        <style>
            [data-testid="stSidebarContent"] {{
                background-image: url("data:image/jpeg;base64,{base64_string}");
                background-repeat: no-repeat;
                background-position: 5px 40px;
                background-size: 300px 53px;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )

add_logo()
#st.logo("logo-biggest.png")
#add_logo(f"{current_dir}/img/logo.png", height=200)

st.html(
    """
    <h1 style="text-align: center;">
        ESG Roadmap Report Generator
    </h1>
    """
)

def data_loading():
    with st.status("Fetching New Data...") as status:
        df = load_data()
        time.sleep(1)
        status.update(label="Data Updated!", state="complete")
        
        return df 
        
df = None
with st.sidebar:
    
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    
    now = datetime.now().strftime("%B %d, %Y")
    st.markdown(f"Today's Date: **{now}**")
    update_data_button = st.button("Update the Data")
    if update_data_button:
        
        df = data_loading()
            

