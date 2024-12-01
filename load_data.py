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
    for col in df.columns:
        if col.startswith("sentence-"):
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
    df = df.dropna(how='all')
    df['SentenceTargetYear'] = df['SentenceTargetYear'].fillna("[]")
    df.loc[:, 'SentenceTargetYear'] = df['SentenceTargetYear'].apply(literal_eval)
    df = df.explode('SentenceTargetYear')
    df = df[df['SentenceTargetYear'].astype(str).str.len() == 4].reset_index(drop=True)
    df = df.drop_duplicates().reset_index(drop=True)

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
    
    query = f"""
    SELECT year, count, Percentage
    FROM (
        SELECT 
            CAST(year AS UNSIGNED) AS year, 
            COUNT(*) AS count, 
            ROUND(COUNT(*) / SUM(COUNT(*)) OVER() * 100, 1) AS Percentage
        FROM (
            SELECT 
                JSON_UNQUOTE(JSON_EXTRACT(SentenceTargetYear, CONCAT('$[', n.i, ']'))) AS year
            FROM 
                `{db_view}`,
                JSON_TABLE(
                    JSON_ARRAY(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19), 
                    '$[*]' COLUMNS (i INT PATH '$')
                ) AS n
            WHERE 
                JSON_UNQUOTE(JSON_EXTRACT(SentenceTargetYear, CONCAT('$[', n.i, ']'))) IS NOT NULL
                AND LENGTH(JSON_UNQUOTE(JSON_EXTRACT(SentenceTargetYear, CONCAT('$[', n.i, ']')))) = 4
        ) AS exploded_years
        WHERE 
            CAST(year AS UNSIGNED) > YEAR(CURDATE())
        GROUP BY year
    ) AS subquery
    WHERE Percentage > 0
    ORDER BY year DESC;
    """
    
    # Initialize connection.
    conn = st.connection('mysql', type='sql')
    # Perform query.
    year_df = conn.query(query, ttl="1d")
    return year_df


def get_year_df_theme(theme):
    
    db_view = st.secrets['connections']['mysql']['db_view']
    
    query = f"""
    SELECT year, count, Percentage
    FROM (
        SELECT 
            CAST(year AS UNSIGNED) AS year, 
            COUNT(*) AS count, 
            ROUND(COUNT(*) / SUM(COUNT(*)) OVER() * 100, 1) AS Percentage
        FROM (
            SELECT 
                JSON_UNQUOTE(JSON_EXTRACT(SentenceTargetYear, CONCAT('$[', n.i, ']'))) AS year
            FROM 
                `{db_view}`,
                JSON_TABLE(
                    JSON_ARRAY(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19), 
                    '$[*]' COLUMNS (i INT PATH '$')
                ) AS n
            WHERE
                CAST(`sentence-{theme}` AS CHAR) = '1'
                AND JSON_UNQUOTE(JSON_EXTRACT(SentenceTargetYear, CONCAT('$[', n.i, ']'))) IS NOT NULL
                AND LENGTH(JSON_UNQUOTE(JSON_EXTRACT(SentenceTargetYear, CONCAT('$[', n.i, ']')))) = 4
        ) AS exploded_years
        WHERE 
            CAST(year AS UNSIGNED) > YEAR(CURDATE())
        GROUP BY year
    ) AS subquery
    WHERE Percentage > 0
    ORDER BY year DESC;
    """
    
    # Initialize connection.
    conn = st.connection('mysql', type='sql')
    # Perform query.
    year_df = conn.query(query, ttl="1d")
    return year_df

def get_unique_countries(theme=None):
    
    db_view = st.secrets['connections']['mysql']['db_view']
    
    if theme is None:
        query = f"""
        SELECT Country, COUNT(*) AS occurrences
        FROM `{db_view}`
        WHERE Country IS NOT NULL
        GROUP BY Country
        ORDER BY occurrences DESC, Country;
        """
    else:
        query = f"""
        SELECT Country, COUNT(*) AS occurrences
        FROM `{db_view}`
        WHERE Country IS NOT NULL AND
            CAST(`sentence-{theme}` AS CHAR) = '1'
        GROUP BY Country
        ORDER BY occurrences DESC, Country;
        """
        
    # Initialize connection.
    conn = st.connection('mysql', type='sql')
    # Perform query.
    unique_countries = conn.query(query, ttl="1d")
    return unique_countries
    
    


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