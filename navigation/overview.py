import os
import base64
import sys
import time
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
#from streamlit_extras.app_logo import add_logo
from datetime import datetime
from load_data import load_data, get_basic_stats
from helpers import add_logo
from ast import literal_eval


current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
img_dir = os.path.join(parent_dir, 'img')

def get_year_df(df):
    
    df = df.dropna(subset=["SentenceTargetYear"])
    df.loc[:, 'SentenceTargetYear'] = df['SentenceTargetYear'].apply(literal_eval)
    df = df.explode('SentenceTargetYear')
    df = df[df['SentenceTargetYear'].astype(str).str.len() == 4].reset_index(drop=True)
    
    year_df = pd.DataFrame(data = {'year': df.SentenceTargetYear.value_counts().index, 
                                'count': df.SentenceTargetYear.value_counts().values})

    year_df = year_df.groupby('year', as_index=False).sum().sort_values(by='year', ascending=False).reset_index(drop=True)
    year_df['Percentage'] = round(year_df['count'] / year_df['count'].sum() * 100, 1)
    year_df = year_df[year_df['year'] >= datetime.datetime.now().year].reset_index(drop=True)
    year_df = year_df[year_df['Percentage'] > 0].reset_index(drop=True)

    return year_df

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

    st.write(st.session_state)
    
    add_logo(img_dir)
    
    # with st.sidebar:
    #     with st.form("year_range"):
            


overview_show_content()

# if __name__ == "__main__":
#     main()
