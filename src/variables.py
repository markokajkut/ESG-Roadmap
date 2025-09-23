import streamlit as st
from enums import EsgTheme
from load_data import DataLoader
from visualize import Visualizer
from helpers import HelperClass

class VariableLoader():
    def __init__(self):
        self.data_loader = DataLoader()
        self.loaded_df = self.data_loader.load_and_process()
        self.visualizer = Visualizer()
        self.helper = HelperClass()

    def load_one_theme_initial_plot(self, theme: EsgTheme | str) -> dict:
        """
        Load initial states of plots for one ESG target, for the UI.
        """
        # # Full DF
        # df_full = self.data_loader.load_and_process()
        # Theme subset 
        # df_theme = df_full[df_full[f'sentence-{theme}'] == 1].reset_index(drop=True)
        df_theme = self.loaded_df[self.loaded_df[f'sentence-{theme}'] == 1].reset_index(drop=True)
        # Theme subset of year df
        year_df_theme = self.data_loader.get_year_df_theme(theme)

        one_theme_dict = {
            f'{theme}_plot_1': self.visualizer.call_single_theme_companies_plot(df_theme, theme),
            f'{theme}_plot_2': self.visualizer.call_single_theme_subsectors_plot(df_theme, theme), 
            f'{theme}_plot_3': self.visualizer.plot_years(year_df_theme, f" {theme}"),
        }

        return one_theme_dict
    
    def load_one_theme_report_plot(self, theme: EsgTheme | str) -> dict:
        """
        Load initial states of plots for one ESG target, for the report.
        """
        # # Full DF
        # df_full = self.data_loader.load_and_process()
        # Theme subset 
        # df_theme = df_full[df_full[f'sentence-{theme}'] == 1].reset_index(drop=True)
        df_theme = self.loaded_df[self.loaded_df[f'sentence-{theme}'] == 1].reset_index(drop=True)
        # Theme subset of year df
        year_df_theme = self.data_loader.get_year_df_theme(theme)

        one_theme_dict = {
            f'{theme}_plot_1': self.helper.generate_plots_as_pngs(self.visualizer.call_single_theme_companies_plot(df_theme, theme)),
            f'{theme}_plot_2': self.helper.generate_plots_as_pngs(self.visualizer.call_single_theme_subsectors_plot(df_theme, theme)),
            f'{theme}_plot_3': self.helper.generate_plots_as_pngs(self.visualizer.plot_years(year_df_theme, f" {theme}"))
        }

        return one_theme_dict
    
    def load_initial_plots(self) -> None:
        #df_full = self.data_loader.load_and_process()
        year_df = self.data_loader.get_year_df()
        if 'plots' not in st.session_state:
            st.session_state['plots'] = {
                'ov_plot_1': self.visualizer.overview_plot_1(self.loaded_df), 
                'ov_plot_2': self.visualizer.overview_plot_2(self.loaded_df), 
                'ov_plot_3': self.visualizer.overview_plot_3(self.loaded_df), 
                'ov_plot_4': self.visualizer.overview_plot_4(self.loaded_df), 
                'ov_plot_5': self.visualizer.overview_plot_5(self.loaded_df), 
                'ov_plot_6': self.visualizer.plot_years(year_df),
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

    @st.cache_data(show_spinner=False)
    def load_report_elements(_self, df, year_df):

        report_plots = {
            'ov_plot_1': _self.helper.generate_plots_as_pngs(_self.visualizer.overview_plot_1(df)),
            'ov_plot_2': _self.helper.generate_plots_as_pngs(_self.visualizer.overview_plot_2(df)),
            'ov_plot_3': _self.helper.generate_plots_as_pngs(_self.visualizer.overview_plot_3(df)),
            'ov_plot_4': _self.helper.generate_plots_as_pngs(_self.visualizer.overview_plot_4(df)),
            'ov_plot_5': _self.helper.generate_plots_as_pngs(_self.visualizer.overview_plot_5(df)),
            'ov_plot_6': _self.helper.generate_plots_as_pngs(_self.visualizer.plot_years(year_df))
        }

        # CARBON
        report_plots.update(_self.load_one_theme_report_plot(EsgTheme.CARBON.value))
        # RENEWABLES
        report_plots.update(_self.load_one_theme_report_plot(EsgTheme.RENEWABLES.value))
        # SUPPLIERS
        report_plots.update(_self.load_one_theme_report_plot(EsgTheme.SUPPLIERS.value))
        # WATER
        report_plots.update(_self.load_one_theme_report_plot(EsgTheme.WATER.value))
        # WASTE
        report_plots.update(_self.load_one_theme_report_plot(EsgTheme.WASTE.value))
        # GENDER
        report_plots.update(_self.load_one_theme_report_plot(EsgTheme.GENDER.value))

        return report_plots

    

    def load_initial_variables(self) -> None:
        """
        Load all initial variables for the app.
        """
        # FULL DF
        df_full = self.loaded_df
        # YEAR DF (UNIQUE ESG TARGET YEARS)
        year_df = self.data_loader.get_year_df()
        # UNIQUE COUNTRIES
        countries = self.data_loader.get_unique_countries()
        # UNIQUE SECTORS
        unique_sectors = self.data_loader.get_unique_sectors()
        # ESG TARGETS UPLOAD DATE RANGE
        upload_date_range = (
            df_full['upload-date'].min(), 
            df_full['upload-date'].max()
        )

        # FILTERS
        selected_countries_filter = countries.head(5).Country
        selected_sectors_filter = unique_sectors.value_counts().head(5).index.tolist()
        year_range_filter = (
            year_df.year.unique().tolist()[-1], 
            year_df.year.unique().tolist()[0]
        )
        upload_date_range_filter = upload_date_range

        # BASIC STATS
        basic_stats = self.data_loader.get_basic_stats()
        sector_count = basic_stats[0]
        country_count = basic_stats[1]
        company_count = basic_stats[2]


@st.cache_resource(show_spinner=False)
def get_variable_loader():
    return VariableLoader()