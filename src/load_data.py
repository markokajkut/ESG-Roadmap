import pandas as pd
import streamlit as st
from ast import literal_eval
from typing import Tuple, Optional

class DataLoader:

    def __init__(self):
        self.db_view = st.secrets['connections']['mysql']['db_view']
        self.db_connection = st.connection('mysql', type='sql', max_entries=1)

    def load_all_data(self) -> pd.DataFrame:
        """
        Fetches all the data from the provided db view. Returns results as pandas dataframe.
        """
        # Perform query and return results
        return self.db_connection.query(f"SELECT * FROM `{self.db_view}`;", ttl="1d", show_spinner=False)
    
    @staticmethod
    @st.cache_data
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

    @st.cache_data
    def load_and_process(_self) -> pd.DataFrame:
        """
        Load and process data from the provided db view.
        """
        df = _self.load_all_data()
        return _self.process_df(df)

    def get_basic_stats(self) -> Tuple[int, int, int]:
        """
        Query to get basic statistics from the provided db view.
        """
        query = f"""
        SELECT
            (SELECT COUNT(DISTINCT `sector name #1 (NAICS)`) FROM `{self.db_view}` WHERE `sector name #1 (NAICS)` IS NOT NULL) AS sector_count,
            (SELECT COUNT(DISTINCT `Country`) FROM `{self.db_view}` WHERE `Country` IS NOT NULL) AS country_count,
            (SELECT COUNT(DISTINCT `Company`) FROM `{self.db_view}` WHERE `Company` IS NOT NULL) AS company_count;
        """
        # Perform query
        df = self.db_connection.query(query, ttl="1d", show_spinner=False)
        sector_count = df.sector_count.values[0]
        country_count = df.country_count.values[0]
        company_count = df.company_count.values[0]
        return (sector_count, country_count, company_count)

    def get_year_df(self) -> pd.DataFrame:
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
                    `{self.db_view}`,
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
        return self.db_connection.query(query, ttl="1d", show_spinner=False)

    def get_year_df_theme(self, theme: str) -> pd.DataFrame:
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
                    `{self.db_view}`,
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
        return self.db_connection.query(query, ttl="1d", show_spinner=False)

    def get_unique_countries(self, theme: Optional[str] = None) -> pd.DataFrame:
        """
        Get unique countries for the provided db view.
        """    
        if theme:
            query = f"""
            SELECT Country, COUNT(*) AS occurrences
            FROM `{self.db_view}`
            WHERE Country IS NOT NULL AND
                CAST(`sentence-{theme}` AS CHAR) = '1'
            GROUP BY Country
            ORDER BY occurrences DESC, Country;
            """
        else:
            query = f"""
            SELECT Country, COUNT(*) AS occurrences
            FROM `{self.db_view}`
            WHERE Country IS NOT NULL
            GROUP BY Country
            ORDER BY occurrences DESC, Country;
            """
        # Perform query
        return self.db_connection.query(query, ttl="1d", show_spinner=False)
    
    def get_unique_sectors(self) -> pd.DataFrame:
        # query = f"""
        #     SELECT DISTINCT sector_name, COUNT(*) AS occurrences
        #     FROM (
        #         SELECT `sector name #1 (NAICS)` AS sector_name FROM `{self.db_view}`
        #         UNION
        #         SELECT `sector name #2 (NAICS)` FROM `{self.db_view}`
        #         UNION
        #         SELECT `sector name #3 (NAICS)` FROM `{self.db_view}`
        #         UNION
        #         SELECT `sector name #4 (NAICS)` FROM `{self.db_view}`
        #         UNION
        #         SELECT `sector name #5 (NAICS)` FROM `{self.db_view}`
        #     ) AS all_sectors
        #     WHERE sector_name IS NOT NULL
        #     AND sector_name != '*'
        #         AND LOWER(sector_name) != 'none'    
        #     GROUP BY sector_name
        #     ORDER BY occurrences DESC;
        # """

        query = f"""
            SELECT sector_name, COUNT(*) AS occurrences
            FROM (
                SELECT `sector name #1 (NAICS)` AS sector_name FROM `{self.db_view}`
                UNION ALL
                SELECT `sector name #2 (NAICS)` FROM `{self.db_view}`
                UNION ALL
                SELECT `sector name #3 (NAICS)` FROM `{self.db_view}`
                UNION ALL
                SELECT `sector name #4 (NAICS)` FROM `{self.db_view}`
                UNION ALL
                SELECT `sector name #5 (NAICS)` FROM `{self.db_view}`
            ) AS all_sectors
            WHERE sector_name IS NOT NULL
            AND sector_name != '*'
            AND TRIM(LOWER(sector_name)) != 'none'
            GROUP BY sector_name
            ORDER BY occurrences DESC;
        """
        return self.db_connection.query(query, ttl="1d", show_spinner=False)
    

        