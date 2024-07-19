import os
import base64
import sys
import time
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
#from streamlit_extras.app_logo import add_logo
from datetime import datetime
from load_data import load_data, get_basic_stats, get_year_df
from helpers import add_logo
from ast import literal_eval


current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
img_dir = os.path.join(parent_dir, 'img')


def overview_show_content():
    
    st.html(
        """
        <h2 style="text-align: left; font-size: 30px;">
            ESG Roadmap Report Generator
        </h2>
        """
    )

    st.html(
        """
        <h2 style="text-align: left; font-size: 25px">
            Data Overview
        </h2>
        """
    )

    
    year_df = get_year_df()
    
    with st.sidebar:
        st.subheader("Filter the data")
        st.write("")
        #st.divider()
        year_range = st.slider("Select year range",
                        value=[year_df.year.unique().tolist()[-1], year_df.year.unique().tolist()[0]],
                        min_value=year_df.year.unique().tolist()[-1],
                        max_value=year_df.year.unique().tolist()[0]
                    )
    
    add_logo(img_dir)
    
    # with st.sidebar:
    #     with st.form("year_range"):
            


overview_show_content()

# if __name__ == "__main__":
#     main()
