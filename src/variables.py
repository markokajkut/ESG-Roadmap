import streamlit as st
import pandas as pd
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
    def load_report_elements(_self, df: pd.DataFrame, year_df: pd.DataFrame) -> dict:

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

    def subset_full_df_by_theme(self, df: pd.DataFrame, theme: EsgTheme | str) -> pd.DataFrame:
        df_subset = df[df[f"sentence-{theme}"] == 1].reset_index(drop=True)
        return df_subset


@st.cache_resource(show_spinner=False)
def get_variable_loader():
    return VariableLoader()