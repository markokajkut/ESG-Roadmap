import pandas as pd
import streamlit as st
from ast import literal_eval
from typing import Tuple, Optional

@st.cache_resource
def get_db_connection():
    return st.connection("mysql", type="sql", max_entries=1)

class DataLoader:

    def __init__(self):
        self.db_view = st.secrets['connections']['mysql']['db_view']
        self.db_connection = get_db_connection()

    def load_all_data(self) -> pd.DataFrame:
        """
        Fetches all the data from the provided db view. Returns results as pandas dataframe.
        """
        # Perform query and return results
        #return self.db_connection.query(f"SELECT * FROM `{self.db_view}`;", ttl="1d", show_spinner=False)
        return self.db_connection.query(f"SELECT * FROM `{self.db_view}`;", ttl=0, show_spinner=False)
    
    @staticmethod
    # @st.cache_data(show_spinner=False)
    def process_df(df: pd.DataFrame) -> pd.DataFrame:
        """
        Process dataframe that comes from load_all_data method.
        """
        for col in df.columns:
            if col.startswith("sentence-"):
                df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
        df = df.dropna(how='all')
        df['upload-date'] = pd.to_datetime(df['upload-date'], format='mixed').dt.date
        df['SentenceTargetYear'] = df['SentenceTargetYear'].fillna("[]")
        df.loc[:, 'SentenceTargetYear'] = df['SentenceTargetYear'].apply(literal_eval)
        df = df.explode('SentenceTargetYear')
        df = df[df['SentenceTargetYear'].astype(str).str.len() == 4].reset_index(drop=True)
        sentence_columns = [col for col in df.columns if col.startswith('sentence-')]
        # Drop rows if NaN occurs in any of sentence columns
        df = df.dropna(subset=sentence_columns, how='all').drop_duplicates().reset_index(drop=True)
        df[sentence_columns] = df[sentence_columns].fillna(0)
        return df

    @st.cache_data(show_spinner=False)
    def load_and_process(_self) -> pd.DataFrame:
        """
        Load and process data from the provided db view.
        """
        df = _self.load_all_data()
        return _self.process_df(df)
    
    # @st.cache_data(show_spinner=False)
    # def load_dfs(_self) -> Tuple[pd.DataFrame, pd.DataFrame]:
    #     # FULL DF
    #     df_full = _self.load_and_process()
    #     # YEAR DF (UNIQUE ESG TARGET YEARS)
    #     year_df = _self.get_year_df()
    #     return df_full, year_df
    
    # @st.cache_data(show_spinner=False)
    # def load_countries_sectors(_self) -> Tuple[pd.DataFrame, pd.DataFrame]:
    #     # UNIQUE COUNTRIES
    #     unique_countries = _self.get_unique_countries()
    #     # UNIQUE SECTORS
    #     unique_sectors = _self.get_unique_sectors()
    #     # ESG TARGETS UPLOAD DATE RANGE
    #     return unique_countries, unique_sectors


    @st.cache_data(show_spinner=False)
    def get_basic_stats(_self) -> Tuple[int, int, int]:
        """
        Query to get basic statistics from the provided db view.
        """
        query = f"""
        SELECT
            (SELECT COUNT(DISTINCT `sector name #1 (NAICS)`) FROM `{_self.db_view}` WHERE `sector name #1 (NAICS)` IS NOT NULL) AS sector_count,
            (SELECT COUNT(DISTINCT `Country`) FROM `{_self.db_view}` WHERE `Country` IS NOT NULL) AS country_count,
            (SELECT COUNT(DISTINCT `Company`) FROM `{_self.db_view}` WHERE `Company` IS NOT NULL) AS company_count;
        """
        # Perform query
        #df = self.db_connection.query(query, ttl="1d", show_spinner=False)
        df = _self.db_connection.query(query, ttl=0, show_spinner=False)
        sector_count = df.sector_count.values[0]
        country_count = df.country_count.values[0]
        company_count = df.company_count.values[0]
        return (sector_count, country_count, company_count)

    @st.cache_data(show_spinner=False)
    def get_year_df(_self) -> pd.DataFrame:
        """
        Query to get all targets by years. Faulty years are handled.
        """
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
                    `{_self.db_view}`,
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
        # Perform query
        #return self.db_connection.query(query, ttl="1d", show_spinner=False)
        return _self.db_connection.query(query, ttl=0, show_spinner=False)

    @st.cache_data(show_spinner=False)
    def get_year_df_theme(_self, theme: str) -> pd.DataFrame:
        """
        Query to get targets by theme by years. Faulty years are handled.
        """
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
                    `{_self.db_view}`,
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
        #return self.db_connection.query(query, ttl="1d", show_spinner=False)
        return _self.db_connection.query(query, ttl=0, show_spinner=False)

    @st.cache_data(show_spinner=False)
    def get_unique_countries(_self, theme: Optional[str] = None) -> pd.DataFrame:
        """
        Get unique countries for the provided db view.
        """    
        if theme:
            query = f"""
            SELECT Country, COUNT(*) AS occurrences
            FROM `{_self.db_view}`
            WHERE Country IS NOT NULL AND
                CAST(`sentence-{theme}` AS CHAR) = '1'
            GROUP BY Country
            ORDER BY occurrences DESC, Country;
            """
        else:
            query = f"""
            SELECT Country, COUNT(*) AS occurrences
            FROM `{_self.db_view}`
            WHERE Country IS NOT NULL
            GROUP BY Country
            ORDER BY occurrences DESC, Country;
            """
        # Perform query
        # return self.db_connection.query(query, ttl="1d", show_spinner=False)
        return _self.db_connection.query(query, ttl=0, show_spinner=False)
    
    @st.cache_data(show_spinner=False)
    def get_unique_sectors(_self, theme: Optional[str] = None) -> pd.DataFrame:
        if theme:
            query = f"""
                SELECT sector_name, `sentence-{theme}`, COUNT(*) AS occurrences
                FROM (
                    SELECT `sentence-{theme}`, `sector name #1 (NAICS)` AS sector_name FROM `{_self.db_view}`
                    UNION ALL
                    SELECT `sentence-{theme}`, `sector name #2 (NAICS)` FROM `{_self.db_view}`
                    UNION ALL
                    SELECT `sentence-{theme}`, `sector name #3 (NAICS)` FROM `{_self.db_view}`
                    UNION ALL
                    SELECT `sentence-{theme}`, `sector name #4 (NAICS)` FROM `{_self.db_view}`
                    UNION ALL
                    SELECT `sentence-{theme}`, `sector name #5 (NAICS)` FROM `{_self.db_view}`
                ) AS all_sectors
                WHERE sector_name IS NOT NULL
                AND CAST(`sentence-{theme}` AS CHAR) = '1'
                AND sector_name != '*'
                AND TRIM(LOWER(sector_name)) != 'none'
                GROUP BY sector_name
                ORDER BY occurrences DESC;
            """
            # return self.db_connection.query(query, ttl="1d", show_spinner=False)
            return _self.db_connection.query(query, ttl=0, show_spinner=False)
        query = f"""
            SELECT sector_name, COUNT(*) AS occurrences
            FROM (
                SELECT `sector name #1 (NAICS)` AS sector_name FROM `{_self.db_view}`
                UNION ALL
                SELECT `sector name #2 (NAICS)` FROM `{_self.db_view}`
                UNION ALL
                SELECT `sector name #3 (NAICS)` FROM `{_self.db_view}`
                UNION ALL
                SELECT `sector name #4 (NAICS)` FROM `{_self.db_view}`
                UNION ALL
                SELECT `sector name #5 (NAICS)` FROM `{_self.db_view}`
            ) AS all_sectors
            WHERE sector_name IS NOT NULL
            AND sector_name != '*'
            AND TRIM(LOWER(sector_name)) != 'none'
            GROUP BY sector_name
            ORDER BY occurrences DESC;
        """
        return _self.db_connection.query(query, ttl=0, show_spinner=False)
        
    

@st.cache_resource(show_spinner=False)
def get_data_loader():
    return DataLoader()