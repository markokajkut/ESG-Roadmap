import os
import base64
import streamlit as st

def add_logo(img_dir):
    """
    Add logo to the sidebar, above multipage selection
    """
    
    image_path = os.path.join(img_dir, "logo-modified.png")
    
    # Convert image to base64 string
    with open(image_path, "rb") as img_file:
        base64_string = base64.b64encode(img_file.read()).decode()
    
    st.html(
        f"""
        <style>
            [data-testid="stSidebarHeader"] {{
                height: 125px;
                background-image: url("data:image/jpeg;base64,{base64_string}");
                background-repeat: no-repeat;
                background-position: 5px 40px;
                background-size: 85% auto;
            }}
        </style>
        """
    )