import math
import base64
import streamlit as st
import pandas as pd
from datetime import datetime
from io import BytesIO
from plotly.graph_objects import Figure
from config import IMG_DIR

class HelperClass:

    def __init__(self):
        pass

    @staticmethod
    @st.cache_data(show_spinner=False)
    def add_logo() -> None:
        """
        Add logo to the sidebar, above multipage selection.
        """
        image_path = IMG_DIR / "logo-modified.png"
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

    @staticmethod
    def mm_to_pixels(mm_value: float, dpi: int = 96) -> int:
        """
        Converts millimeters to pixels based on the given DPI, rounding up to the nearest whole number.
        
        Parameters:
        mm_value (float): The value in millimeters to convert.
        dpi (int): The DPI (dots per inch), default is 96 (standard screen resolution).
        
        Returns:
        int: The converted value in pixels, rounded up.
        """
        # Conversion formula: pixels = mm * (DPI / 25.4)
        pixels = mm_value * (dpi / 25.4)
        # Use math.ceil to round up
        return math.ceil(pixels)

    @staticmethod
    def generate_report_filename() -> str:
        """
        Generate the name of the report pdf file, based on date.
        """
        # Get today's date
        today = datetime.today()
        # Format the date as "Report_Month_Day_Year"
        return today.strftime("Report_%b_%d_%Y")

    # @st.cache_data(show_spinner=False)
    def generate_plots_as_pngs(_self, fig: Figure, scale_ratio: int = 3) -> BytesIO:
        """
        Generate PNG images as bytes, from plot figure objects.
        """
        img = fig.to_image(
            format="png",
            width=_self.mm_to_pixels(270),
            height=_self.mm_to_pixels(83),
            scale=scale_ratio
        )
        return img
    
    
    def filter_data(self, df, year_df, unique_countries, unique_sectors) -> tuple[pd.DataFrame, pd.DataFrame]:

        df_subset = df
        year_df_subset = year_df

        with st.form("filter_data"):
            chosen_countries = st.multiselect(
                "Select Countries",
                options=unique_countries.Country,
                default=unique_countries.head(5).Country
            )
            sector_selection = st.multiselect(
                "Select Sector(s)",
                unique_sectors['sector_name'],
                default=unique_sectors.head(5)['sector_name']
            )
            year_range = st.slider(
                "ESG Target Years Range",
                value=[year_df.year.unique().tolist()[-1], year_df.year.unique().tolist()[0]],
                min_value=year_df.year.unique().tolist()[-1],
                max_value=year_df.year.unique().tolist()[0]
            )
            upload_date_range = st.date_input(
                "ESG Targets Upload Date Range",
                value=(df['upload-date'].min(), df['upload-date'].max()),
                min_value=df['upload-date'].min(),
                max_value=df['upload-date'].max()  
            )
            submitted = st.form_submit_button("Submit", type="primary")
            info = st.empty()
            info.warning("No Filters Applied.")
            if submitted:
                info.success("Filters Applied!")
                # year_range_filter = (year_range[0], year_range[1])
                # selected_countries_filter = chosen_countries
                # selected_sectors_filter = sector_selection
                # upload_date_range_filter = upload_date_range

                df_subset = df[
                    (df['upload-date'] >= upload_date_range[0]) &
                    (df['upload-date'] <= upload_date_range[1]) &
                    (df['SentenceTargetYear'] >= year_range[0]) & 
                    (df['SentenceTargetYear'] <= year_range[1]) &
                    (
                        (df['sector name #1 (NAICS)'].isin(sector_selection)) |
                        (df['sector name #2 (NAICS)'].isin(sector_selection)) |
                        (df['sector name #3 (NAICS)'].isin(sector_selection)) |
                        (df['sector name #4 (NAICS)'].isin(sector_selection)) |
                        (df['sector name #5 (NAICS)'].isin(sector_selection))
                    ) &
                    (df['Country'].isin(chosen_countries))
                ]

                year_df_subset = year_df[
                    (year_df['year'] >= year_range[0]) &
                    (year_df['year'] <= year_range[1])
                ]
        
        with st.columns(3)[1]:
            reset_filters = st.button(
                label="Reset Filters",
                type="primary",
                key="reset_filters_button",
                use_container_width=True,
            )
        if reset_filters:
            info.warning("No Filters Applied.")
            df_subset = df
            year_df_subset = year_df

        return df_subset, year_df_subset
    
@st.cache_resource(show_spinner=False)
def get_helper():
    return HelperClass()