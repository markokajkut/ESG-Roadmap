import os
import base64
import sys
import time
import streamlit as st
import streamlit.components.v1 as components
#from streamlit_extras.app_logo import add_logo
from datetime import datetime
from load_data import load_data, get_basic_stats
from app import add_logo

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
img_dir = os.path.join(parent_dir, 'img')

st.html(
    """
    <h1 style="text-align: center;">
        ESG Roadmap Report Generator
    </h1>
    """
)

st.html(
    """
    <h2 style="text-align: center;">
        Manufacturing Sector
    </h2>
    """
)

add_logo(img_dir)
