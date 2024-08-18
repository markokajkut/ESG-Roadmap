import os
import datetime
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine
from ast import literal_eval


load_dotenv()

hostname = os.getenv("HOSTNAME")
dbname = os.getenv("DB_NAME")
uname = os.getenv("USER_NAME")
pwd = os.getenv("PASSWORD")
db_view = os.getenv("DB_VIEW")

def load_all_data():
    
    db_view = st.secrets['connections']['mysql']['db_view']
    # Initialize connection.
    conn = st.connection('mysql', type='sql')

    # Perform query.
    df = conn.query(f"SELECT * FROM `{db_view}`;", ttl="1d", show_spinner=False)
    #df.to_csv("data.csv")
    
    return df

def process_df(df):
    df = df.dropna()
    df.loc[:, 'SentenceTargetYear'] = df['SentenceTargetYear'].apply(literal_eval)
    df = df.explode('SentenceTargetYear')
    df = df[df['SentenceTargetYear'].astype(str).str.len() == 4].reset_index(drop=True)
    
    return df

def get_basic_stats():
    
    db_view = st.secrets['connections']['mysql']['db_view']
    
    query = f"""
    SELECT
        (SELECT COUNT(DISTINCT `sector name #1 (NAICS)`) FROM `{db_view}` WHERE `sector name #1 (NAICS)` IS NOT NULL) AS sector_count,
        (SELECT COUNT(DISTINCT `Country`) FROM `{db_view}` WHERE `Country` IS NOT NULL) AS country_count,
        (SELECT COUNT(DISTINCT `Company`) FROM `{db_view}` WHERE `Company` IS NOT NULL) AS company_count;
    """
        
    # Initialize connection.
    conn = st.connection('mysql', type='sql')

    # Perform query.
    df = conn.query(query, ttl=600)
    #df.to_csv("data.csv")
    
    sector_count = df.sector_count.values[0]
    country_count = df.country_count.values[0]
    company_count = df.company_count.values[0]
    
    return sector_count, country_count, company_count

def get_year_df():
    
    db_view = st.secrets['connections']['mysql']['db_view']
    # Initialize connection.
    conn = st.connection('mysql', type='sql')
    # Perform query.
    df = conn.query(f"SELECT `SentenceTargetYear` FROM `{db_view}`;", ttl="1d")
    #df.to_csv("data.csv")
    
    df = df.dropna()
    df.loc[:, 'SentenceTargetYear'] = df['SentenceTargetYear'].apply(literal_eval)
    df = df.explode('SentenceTargetYear')
    df = df[df['SentenceTargetYear'].astype(str).str.len() == 4].reset_index(drop=True)
    
    year_df = pd.DataFrame(data = {'year': df.SentenceTargetYear.value_counts().index, 
                                'count': df.SentenceTargetYear.value_counts().values})

    year_df = year_df.groupby('year', as_index=False).sum().sort_values(by='year', ascending=False).reset_index(drop=True)
    year_df['Percentage'] = round(year_df['count'] / year_df['count'].sum() * 100, 1)
    year_df = year_df[year_df['year'] > datetime.datetime.now().year].reset_index(drop=True)
    year_df = year_df[year_df['Percentage'] > 0].reset_index(drop=True)

    return year_df


# DATUM
            # donja_datum = None
            # gornja_datum = None
            # if 'donja_datum_promet' not in st.session_state:
            #     st.session_state.donja_datum_promet = donja_datum
            # if 'gornja_datum_promet' not in st.session_state:
            #     st.session_state.gornja_datum_promet = gornja_datum
            # query_part_datum = ""
            # _datum = st.form("_datum", clear_on_submit=False)
            # with _datum:
            #     st.write("Unesite raspon datuma")
            #     donja_datum = st.date_input("Donja granica", format="DD.MM.YYYY")
            #     gornja_datum = st.date_input("Gornja granica", format="DD.MM.YYYY")
            #     if st.form_submit_button("Potvrda"):
            #         donja_datum = donja_datum
            #         gornja_datum = gornja_datum
            #         st.session_state.donja_datum_promet = donja_datum
            #         st.session_state.gornja_datum_promet = gornja_datum
            # if st.session_state.donja_datum_promet != None and st.session_state.gornja_datum_promet != None:
            #     with _datum:
            #         st.info("Primjenjen filter.")
            #     query_part_datum = f'AND Datum BETWEEN "{st.session_state.donja_datum_promet}" AND "{st.session_state.gornja_datum_promet}"'
            # rest_of_query = rest_of_query + " " + query_part_datum