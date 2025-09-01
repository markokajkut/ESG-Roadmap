import math
import time
import base64
import streamlit as st
import pandas as pd
from datetime import datetime
from io import BytesIO
from plotly.graph_objects import Figure
from load_data import DataLoader
from visualize import Visualizer
from config import IMG_DIR
from enums import EsgTheme

class HelperClass:

    def __init__(self):
        self.data_loader = DataLoader()
        self.loaded_df = self.data_loader.load_and_process()
        self.visualizer = Visualizer()

    @st.fragment(run_every="1d")
    def data_loading(self):
        with st.status("Fetching New Data...") as status:
            self.loaded_df = self.data_loader.load_and_process()
            time.sleep(1)
            status.update(label="Data Updated!", state="complete")

    @staticmethod
    @st.cache_data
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

    @st.cache_data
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
    
    def load_one_theme_session_state(self, theme: EsgTheme | str) -> None:
        """
        Load initial states of dataframes and subset of dataframes to show, for one ESG target.
        """
        if f'df_to_show_{theme}' not in st.session_state and 'df_to_show' not in st.session_state:
            st.session_state[f'df_to_show_{theme}'] = self.loaded_df[self.loaded_df[f'sentence-{theme}'] == 1].reset_index(drop=True)
        elif f'df_to_show_{theme}' not in st.session_state and 'df_to_show' in st.session_state:
            st.session_state[f'df_to_show_{theme}'] = st.session_state['df_to_show'][st.session_state['df_to_show'][f'sentence-{theme}'] == 1].reset_index(drop=True)

        if f'year_df_{theme}' not in st.session_state:
            st.session_state[f'year_df_{theme}'] = self.data_loader.get_year_df_theme(theme)
            
        if f'countries_{theme}' not in st.session_state:
            st.session_state[f'countries_{theme}'] = self.data_loader.get_unique_countries(theme=theme)
            
        if f'year_range_filter_{theme}' not in st.session_state:
            st.session_state[f'year_range_filter_{theme}'] = (
                st.session_state[f'year_df_{theme}'].year.unique().tolist()[-1], 
                st.session_state[f'year_df_{theme}'].year.unique().tolist()[0]
            )
        
        if f'selected_countries_filter_{theme}' not in st.session_state:
            st.session_state[f'selected_countries_filter_{theme}'] = st.session_state[f'countries_{theme}'].Country[0]

        if f'unique_sectors_{theme}' not in st.session_state:
            df_to_show_target = st.session_state[f'df_to_show_{theme}']
            sector_columns = [
                'sector name #1 (NAICS)',
                'sector name #2 (NAICS)',
                'sector name #3 (NAICS)',
                'sector name #4 (NAICS)',
                'sector name #5 (NAICS)'
            ]
            # Stack all values from the selected columns into one Series
            all_sectors = df_to_show_target[sector_columns].values.ravel()

            # Convert to Series for counting, drop NaN, and filter "*"
            sector_series = pd.Series(all_sectors)
            sector_series = sector_series.dropna()
            sector_series = sector_series[sector_series != "*"]

            # Count occurrences
            sector_counts = sector_series.value_counts().reset_index()
            sector_counts.columns = ["sector_name", "occurrences"]

            # Save into session state
            st.session_state[f'unique_sectors_{theme}'] = sector_counts

        # ESG TARGETS UPLOAD DATE RANGE
        if f'upload_date_range_{theme}' not in st.session_state:
            st.session_state[f'upload_date_range_{theme}'] = (
                st.session_state[f'df_to_show_{theme}']['upload-date'].min(), 
                st.session_state[f'df_to_show_{theme}']['upload-date'].max()
            )

        # FILTERS
        if f'selected_countries_filter_{theme}' not in st.session_state:
            st.session_state[f'selected_countries_filter_{theme}'] = st.session_state[f'countries_{theme}'].head(5).Country
        if f'selected_sectors_filter_{theme}' not in st.session_state:
            st.session_state[f'selected_sectors_filter_{theme}'] = st.session_state[f'unique_sectors_{theme}'].value_counts().head(5).index.tolist()
        if f'year_range_filter_{theme}' not in st.session_state:
            st.session_state[f'year_range_filter_{theme}'] = (
                st.session_state[f'year_df_{theme}'].year.unique().tolist()[-1], 
                st.session_state[f'year_df_{theme}'].year.unique().tolist()[0]
            )
        if f'upload_date_range_filter_{theme}' not in st.session_state:
            st.session_state[f'upload_date_range_filter_{theme}'] = st.session_state[f'upload_date_range_{theme}']

    def load_one_theme_initial_plot(self, theme: EsgTheme | str, reason: str = 'load_initial_states') -> dict:
        """
        Load initial states of plots for one ESG target.
        """

        if reason == 'load_initial_states':
            one_theme_dict = {
                f'{theme}_plot_1': self.visualizer.call_single_theme_companies_plot(st.session_state[f'df_to_show_{theme}'], theme),
                f'{theme}_plot_2': self.visualizer.call_single_theme_subsectors_plot(st.session_state[f'df_to_show_{theme}'], theme), 
                f'{theme}_plot_3': self.visualizer.plot_years(st.session_state[f'year_df_{theme}'], f" {theme}"),
            }
        elif reason == 'report':
            one_theme_dict = {
                f'{theme}_plot_1': self.generate_plots_as_pngs(self.visualizer.call_single_theme_companies_plot(st.session_state[f'df_to_show_{theme}'], theme)),
                f'{theme}_plot_2': self.generate_plots_as_pngs(self.visualizer.call_single_theme_subsectors_plot(st.session_state[f'df_to_show_{theme}'], theme)),
                f'{theme}_plot_3': self.generate_plots_as_pngs(self.visualizer.plot_years(st.session_state[f'year_df_{theme}'], f" {theme}"))
            }

        return one_theme_dict

    def load_session_states(self) -> None:
        """
        Load all initial session states for the app.
        """
        # OVERVIEW DF (FULL DF)
        if 'df_to_show' not in st.session_state:
            st.session_state['df_to_show'] = self.loaded_df
        # YEAR DF (UNIQUE ESG TARGET YEARS)
        if 'year_df' not in st.session_state:
            st.session_state['year_df'] = self.data_loader.get_year_df()
        # UNIQUE COUNTRIES
        if 'countries' not in st.session_state:
            st.session_state['countries'] = self.data_loader.get_unique_countries()
        # UNIQUE SECTORS
        if 'unique_sectors' not in st.session_state:
            st.session_state['unique_sectors'] = self.data_loader.get_unique_sectors()
        # ESG TARGETS UPLOAD DATE RANGE
        if 'upload_date_range' not in st.session_state:
            st.session_state['upload_date_range'] = (
                st.session_state['df_to_show']['upload-date'].min(), 
                st.session_state['df_to_show']['upload-date'].max()
            )

        # FILTERS
        if 'selected_countries_filter' not in st.session_state:
            st.session_state['selected_countries_filter'] = st.session_state['countries'].head(5).Country
        if 'selected_sectors_filter' not in st.session_state:
            st.session_state['selected_sectors_filter'] = st.session_state['unique_sectors'].value_counts().head(5).index.tolist()
        if 'year_range_filter' not in st.session_state:
            st.session_state['year_range_filter'] = (
                st.session_state['year_df'].year.unique().tolist()[-1], 
                st.session_state['year_df'].year.unique().tolist()[0]
            )
        if 'upload_date_range_filter' not in st.session_state:
            st.session_state['upload_date_range_filter'] = st.session_state['upload_date_range']

        # BASIC STATS
        basic_stats = self.data_loader.get_basic_stats()
        if "sector_count" not in st.session_state:
            st.session_state.sector_count = basic_stats[0]
        if "country_count" not in st.session_state:
            st.session_state.country_count = basic_stats[1]
        if "company_count" not in st.session_state:
            st.session_state.company_count = basic_stats[2]
            
        # CARBON
        self.load_one_theme_session_state(EsgTheme.CARBON.value) 
        # RENEWABLES
        self.load_one_theme_session_state(EsgTheme.RENEWABLES.value)
        # SUPPLIERS
        self.load_one_theme_session_state(EsgTheme.SUPPLIERS.value)
        # WATER
        self.load_one_theme_session_state(EsgTheme.WATER.value)
        # WASTE
        self.load_one_theme_session_state(EsgTheme.WASTE.value)    
        # GENDER
        self.load_one_theme_session_state(EsgTheme.GENDER.value)
            
        # PLOTS
            
        if 'plots' not in st.session_state:
            st.session_state['plots'] = {
                'ov_plot_1': self.visualizer.overview_plot_1(st.session_state['df_to_show']), 
                'ov_plot_2': self.visualizer.overview_plot_2(st.session_state['df_to_show']), 
                'ov_plot_3': self.visualizer.overview_plot_3(st.session_state['df_to_show']), 
                'ov_plot_4': self.visualizer.overview_plot_4(st.session_state['df_to_show']), 
                'ov_plot_5': self.visualizer.overview_plot_5(st.session_state['df_to_show']), 
                'ov_plot_6': self.visualizer.plot_years(st.session_state['year_df']),
            }
            # CARBON
            st.session_state['plots'].update(self.load_one_theme_initial_plot(EsgTheme.CARBON.value))
            # RENEWABLES
            st.session_state['plots'].update(self.load_one_theme_initial_plot(EsgTheme.RENEWABLES.value))
            # SUPPLIERS
            st.session_state['plots'].update(self.load_one_theme_initial_plot(EsgTheme.SUPPLIERS.value))
            # WATER
            st.session_state['plots'].update(self.load_one_theme_initial_plot(EsgTheme.WATER.value))
            # WASTE
            st.session_state['plots'].update(self.load_one_theme_initial_plot(EsgTheme.WASTE.value))
            # GENDER
            st.session_state['plots'].update(self.load_one_theme_initial_plot(EsgTheme.GENDER.value))

    #@st.cache_data
    def load_report_elements(_self, df, year_df):

        report_plots = {
            'ov_plot_1': _self.generate_plots_as_pngs(_self.visualizer.overview_plot_1(df)),
            'ov_plot_2': _self.generate_plots_as_pngs(_self.visualizer.overview_plot_2(df)),
            'ov_plot_3': _self.generate_plots_as_pngs(_self.visualizer.overview_plot_3(df)),
            'ov_plot_4': _self.generate_plots_as_pngs(_self.visualizer.overview_plot_4(df)),
            'ov_plot_5': _self.generate_plots_as_pngs(_self.visualizer.overview_plot_5(df)),
            'ov_plot_6': _self.generate_plots_as_pngs(_self.visualizer.plot_years(year_df))
        }

        # CARBON
        report_plots.update(_self.load_one_theme_initial_plot(EsgTheme.CARBON.value, reason='report'))
        # RENEWABLES
        report_plots.update(_self.load_one_theme_initial_plot(EsgTheme.RENEWABLES.value, reason='report'))
        # SUPPLIERS
        report_plots.update(_self.load_one_theme_initial_plot(EsgTheme.SUPPLIERS.value, reason='report'))
        # WATER
        report_plots.update(_self.load_one_theme_initial_plot(EsgTheme.WATER.value, reason='report'))
        # WASTE
        report_plots.update(_self.load_one_theme_initial_plot(EsgTheme.WASTE.value, reason='report'))
        # GENDER
        report_plots.update(_self.load_one_theme_initial_plot(EsgTheme.GENDER.value, reason='report'))

        return report_plots
    
    def filter_data(self, target: str | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
        if not target:
            df = st.session_state['df_to_show']
            year_df = st.session_state['year_df']
            unique_countries = st.session_state['countries']
            unique_sectors = st.session_state['unique_sectors']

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
                submitted = st.form_submit_button("Submit")
                info = st.empty()
                info.warning("No Filters Applied.")
                if submitted:
                    info.success("Filters Applied!")
                    st.session_state['year_range_filter'] = (year_range[0], year_range[1])
                    st.session_state['selected_countries_filter'] = chosen_countries
                    st.session_state['selected_sectors_filter'] = sector_selection
                    st.session_state['upload_date_range_filter'] = upload_date_range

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
                info.empty()
                df_subset = df
                year_df_subset = year_df
        
        else:
            df = st.session_state[f'df_to_show_{target}']
            year_df = st.session_state[f'year_df_{target}']
            unique_countries = st.session_state[f'countries_{target}']
            unique_sectors = st.session_state[f'unique_sectors_{target}']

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
                submitted = st.form_submit_button("Submit")
                info = st.empty()
                info.warning("No Filters Applied.")
                if submitted:
                    info.success("Filters Applied!")
                    st.session_state['year_range_filter'] = (year_range[0], year_range[1])
                    st.session_state['selected_countries_filter'] = chosen_countries
                    st.session_state['selected_sectors_filter'] = sector_selection
                    st.session_state['upload_date_range_filter'] = upload_date_range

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
                info.empty()
                df_subset = df
                year_df_subset = year_df

        return df_subset, year_df_subset