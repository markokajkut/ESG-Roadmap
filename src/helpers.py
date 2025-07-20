import math
import time
import base64
import streamlit as st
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

    @st.experimental_fragment(run_every="1d")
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

    #@st.cache_data(allow_output_mutation=True)
    def generate_plots_as_pngs(_self, fig: Figure, scale_ratio: int = 2) -> BytesIO:
        """
        Generate PNG images as bytes, from plot figure objects.
        """
        buffer = BytesIO()
        #fig1 = fig.update_layout(width=756, height=189)
        fig.write_image(
            buffer, 
            format='png', 
            width=_self.mm_to_pixels(180)*scale_ratio,
            height=_self.mm_to_pixels(50)*scale_ratio
        )
        buffer.seek(0)
        return buffer
    
    @st.cache_data
    def load_one_theme_session_state(_self, theme: EsgTheme | str) -> None:
        """
        Load initial states of dataframes and subset of dataframes to show, for one ESG target.
        """
        if f'df_to_show_{theme}' not in st.session_state and 'df_to_show' not in st.session_state:
            st.session_state[f'df_to_show_{theme}'] = _self.loaded_df[_self.loaded_df[f'sentence-{theme}'] == 1].reset_index(drop=True)
        elif f'df_to_show_{theme}' not in st.session_state and 'df_to_show' in st.session_state:
            st.session_state[f'df_to_show_{theme}'] = st.session_state['df_to_show'][st.session_state['df_to_show'][f'sentence-{theme}'] == 1].reset_index(drop=True)
            
        if f'year_df_{theme}' not in st.session_state:
            st.session_state[f'year_df_{theme}'] = _self.data_loader.get_year_df_theme(theme)
            
        if f'countries_{theme}' not in st.session_state:
            st.session_state[f'countries_{theme}'] = _self.data_loader.get_unique_countries(theme=theme)
            
        if f'year_range_filter_{theme}' not in st.session_state:
            st.session_state[f'year_range_filter_{theme}'] = (
                st.session_state[f'year_df_{theme}'].year.unique().tolist()[-1], 
                st.session_state[f'year_df_{theme}'].year.unique().tolist()[0]
            )
        
        if f'selected_countries_filter_{theme}' not in st.session_state:
            st.session_state[f'selected_countries_filter_{theme}'] = st.session_state[f'countries_{theme}'].Country[0]

    @st.cache_data
    def load_one_theme_initial_plot(_self, theme: EsgTheme | str) -> dict:
        """
        Load initial states of plots for one ESG target.
        """
        one_theme_dict = {
            f'{theme}_plot_1': (
                _self.visualizer.call_single_theme_companies_plot(st.session_state[f'df_to_show_{theme}'], theme), 
                _self.generate_plots_as_pngs(_self.visualizer.call_single_theme_companies_plot(st.session_state[f'df_to_show_{theme}'], theme))
            ),
            f'{theme}_plot_2': (
                _self.visualizer.call_single_theme_subsectors_plot(st.session_state[f'df_to_show_{theme}'], theme), 
                _self.generate_plots_as_pngs(_self.visualizer.call_single_theme_subsectors_plot(st.session_state[f'df_to_show_{theme}'], theme))
            ),
            f'{theme}_plot_3': (
                _self.visualizer.plot_years(st.session_state[f'year_df_{theme}'], f" {theme}"),
                _self.generate_plots_as_pngs(_self.visualizer.plot_years(st.session_state[f'year_df_{theme}'], f" {theme}"))
            )
        }
        return one_theme_dict

    @st.cache_data
    def load_session_states(_self) -> None:
        """
        Load all initial session states for the app.
        """
        # OVERVIEW
        if 'df_to_show' not in st.session_state:
            st.session_state['df_to_show'] = _self.loaded_df
            
        if 'year_df' not in st.session_state:
            st.session_state['year_df'] = _self.data_loader.get_year_df()
            
        if 'countries' not in st.session_state:
            st.session_state['countries'] = _self.data_loader.get_unique_countries()
            
        if 'year_range_filter' not in st.session_state:
            st.session_state['year_range_filter'] = (
                st.session_state['year_df'].year.unique().tolist()[-1], 
                st.session_state['year_df'].year.unique().tolist()[0]
            )
        
        if 'selected_countries_filter' not in st.session_state:
            st.session_state['selected_countries_filter'] = st.session_state['countries'].Country[0]

        # BASIC STATS
        basic_stats = _self.data_loader.get_basic_stats()
        if "sector_count" not in st.session_state:
            st.session_state.sector_count = basic_stats[0]
        if "country_count" not in st.session_state:
            st.session_state.country_count = basic_stats[1]
        if "company_count" not in st.session_state:
            st.session_state.company_count = basic_stats[2]
            
        # CARBON
        _self.load_one_theme_session_state(EsgTheme.CARBON.value) 
        # RENEWABLES
        _self.load_one_theme_session_state(EsgTheme.RENEWABLES.value)
        # SUPPLIERS
        _self.load_one_theme_session_state(EsgTheme.SUPPLIERS.value)
        # WATER
        _self.load_one_theme_session_state(EsgTheme.WATER.value)
        # WASTE
        _self.load_one_theme_session_state(EsgTheme.WASTE.value)    
        # GENDER
        _self.load_one_theme_session_state(EsgTheme.GENDER.value)
            
        # PLOTS
            
        if 'plots' not in st.session_state:
            st.session_state['plots'] = {
                'ov_plot_1': (
                    _self.visualizer.overview_plot_1(st.session_state['df_to_show']), 
                    _self.generate_plots_as_pngs(_self.visualizer.overview_plot_1(st.session_state['df_to_show']))
                ),
                'ov_plot_2': (
                    _self.visualizer.overview_plot_2(st.session_state['df_to_show']), 
                    _self.generate_plots_as_pngs(_self.visualizer.overview_plot_2(st.session_state['df_to_show']))
                ),
                'ov_plot_3': (
                    _self.visualizer.overview_plot_3(st.session_state['df_to_show']), 
                    _self.generate_plots_as_pngs(_self.visualizer.overview_plot_3(st.session_state['df_to_show']))
                ),
                'ov_plot_4': (
                    _self.visualizer.overview_plot_4(st.session_state['df_to_show']), 
                    _self.generate_plots_as_pngs(_self.visualizer.overview_plot_4(st.session_state['df_to_show']))
                ),
                'ov_plot_5': (
                    _self.visualizer.overview_plot_5(st.session_state['df_to_show']), 
                    _self.generate_plots_as_pngs(_self.visualizer.overview_plot_5(st.session_state['df_to_show']))
                ),
                'ov_plot_6': (
                    _self.visualizer.plot_years(st.session_state['year_df']), 
                    _self.generate_plots_as_pngs(_self.visualizer.plot_years(st.session_state['year_df']))
                )
            }
            # CARBON
            st.session_state['plots'].update(_self.load_one_theme_initial_plot(EsgTheme.CARBON.value))
            # RENEWABLES
            st.session_state['plots'].update(_self.load_one_theme_initial_plot(EsgTheme.RENEWABLES.value))
            # SUPPLIERS
            st.session_state['plots'].update(_self.load_one_theme_initial_plot(EsgTheme.SUPPLIERS.value))
            # WATER
            st.session_state['plots'].update(_self.load_one_theme_initial_plot(EsgTheme.WATER.value))
            # WASTE
            st.session_state['plots'].update(_self.load_one_theme_initial_plot(EsgTheme.WASTE.value))
            # GENDER
            st.session_state['plots'].update(_self.load_one_theme_initial_plot(EsgTheme.GENDER.value))