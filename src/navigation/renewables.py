import streamlit as st
from load_data import get_data_loader
from helpers import get_helper
from visualize import get_visualizer
from variables import get_variable_loader
from report import report_form
from enums import EsgTheme

data_loader = get_data_loader()
helper = get_helper()
visualizer = get_visualizer()
variable_loader = get_variable_loader()

def renewables_show_content():
    
    helper.add_logo()
    variable_loader.load_initial_plots()
         
    st.html(
        """
        <h2 style="text-align: center; font-size: 30px;">
            ESG Roadmap Report Generator
        </h2>
        """
    )

    st.html(
        """
        <h2 style="text-align: left; font-size: 25px">
            Renewables
        </h2>
        """
    )

    df_full = data_loader.load_and_process()
    df = variable_loader.subset_full_df_by_theme(df_full, EsgTheme.RENEWABLES.value)
    year_df = data_loader.get_year_df_theme(EsgTheme.RENEWABLES.value)
    unique_countries = data_loader.get_unique_countries(theme=EsgTheme.RENEWABLES.value)
    unique_sectors = data_loader.get_unique_sectors(theme=EsgTheme.RENEWABLES.value)

    # PLOTS
    renewables_plot_1 = st.session_state['plots']['renewables_plot_1']
    renewables_plot_2 = st.session_state['plots']['renewables_plot_2']
    renewables_plot_3 = st.session_state['plots']['renewables_plot_3']
    
    # REPORT FORM
    with st.sidebar:
        report_form(df, year_df, helper, variable_loader)
    
    # DATA FILTER
    st.html(
        """
        <h2 style="text-align: left; font-size: 20px">
            Filter the Data
        </h2>
        """
    )
    df, year_df = helper.filter_data(
        df,
        year_df,
        unique_countries,
        unique_sectors
    )

    # UPDATED PLOTS
    renewables_plot_1 = visualizer.call_single_theme_companies_plot(df, EsgTheme.RENEWABLES.value)
    renewables_plot_2 = visualizer.call_single_theme_subsectors_plot(df, EsgTheme.RENEWABLES.value)
    renewables_plot_3 = visualizer.plot_years(year_df, f" {EsgTheme.RENEWABLES.value}")
    
    plots_dict = {
        'renewables_plot_1': renewables_plot_1,
        'renewables_plot_2': renewables_plot_2,
        'renewables_plot_3': renewables_plot_3
    }
    
    st.session_state['plots'].update(plots_dict)
    
    st.plotly_chart(renewables_plot_1, theme=None, use_container_width=True)
    st.plotly_chart(renewables_plot_2, theme=None, use_container_width=True)
    st.plotly_chart(renewables_plot_3, theme=None, use_container_width=True)
            
    
renewables_show_content()