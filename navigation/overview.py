import os
import base64
import sys
import time
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
#from streamlit_extras.app_logo import add_logo
from datetime import datetime
from load_data import load_all_data, get_basic_stats, get_year_df, process_df
from helpers import add_logo
from ast import literal_eval


current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
img_dir = os.path.join(parent_dir, 'img')

# @st.cache_data
# def load_data_to_st_cache():

@st.experimental_fragment(run_every="1d")
def data_loading():
    with st.status("Fetching New Data...") as status:
        df = load_all_data()
        time.sleep(1)
        status.update(label="Data Updated!", state="complete")      
        
    return df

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
    df_sub = None
    with st.sidebar:
        
        update_data_button = st.button("Get Latest Data")
        if update_data_button:
            df = data_loading()
            df = process_df(df)
            
        st.subheader("Filter the data")
        st.write("")
        #st.divider()
        with st.form("year_range"):
            year_range = st.slider(
                "Select year range",
                value=[year_df.year.unique().tolist()[-1], year_df.year.unique().tolist()[0]],
                min_value=year_df.year.unique().tolist()[-1],
                max_value=year_df.year.unique().tolist()[0]
            )
            submitted = st.form_submit_button("Submit")
            if submitted:
                df_sub = df[(df["SentenceTargetYear"] >= year_range[0]) & (df["SentenceTargetYear"] <= year_range[1])]
    st.dataframe(df_sub)
            
    
    add_logo(img_dir)
    
    # with st.sidebar:
    #     with st.form("year_range"):
            


overview_show_content()

# if __name__ == "__main__":
#     main()
