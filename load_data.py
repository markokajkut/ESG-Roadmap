import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

hostname = os.getenv("HOSTNAME")
dbname = os.getenv("DB_NAME")
uname = os.getenv("USER_NAME")
pwd = os.getenv("PASSWORD")
db_view = os.getenv("DB_VIEW")

def load_data():
    #Connect to mysql
    cnx = create_engine("mysql+pymysql://{user}:{pw}@{host}/{db}".format(host=hostname, db=dbname, user=uname, pw=pwd))
    conn = cnx.connect()

    #Get the data
    query = f"SELECT * FROM `{db_view}`;"
    df = pd.read_sql_query(query, cnx)
    #df.to_csv("data.csv")
    return df        

def get_basic_stats():
    #Connect to mysql
    cnx = create_engine("mysql+pymysql://{user}:{pw}@{host}/{db}".format(host=hostname, db=dbname, user=uname, pw=pwd))
    conn = cnx.connect()

    #Get the data
    query = f"""
    SELECT
        (SELECT COUNT(DISTINCT `sector name #1 (NAICS)`) FROM `{db_view}` WHERE `sector name #1 (NAICS)` IS NOT NULL) AS sector_count,
        (SELECT COUNT(DISTINCT `Country`) FROM `{db_view}` WHERE `Country` IS NOT NULL) AS country_count,
        (SELECT COUNT(DISTINCT `Company`) FROM `{db_view}` WHERE `Company` IS NOT NULL) AS company_count;
    """
    df = pd.read_sql_query(query, cnx)
    
    sector_count = df.sector_count.values[0]
    country_count = df.country_count.values[0]
    company_count = df.company_count.values[0]
    
    return sector_count, country_count, company_count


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