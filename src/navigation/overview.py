import streamlit as st
from report import report_form
from load_data import get_data_loader
from helpers import get_helper
from visualize import get_visualizer
from variables import get_variable_loader

data_loader = get_data_loader()
helper = get_helper()
visualizer = get_visualizer()
variable_loader = get_variable_loader()

def overview_show_content():
    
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
            Data Overview
        </h2>
        """
    )

    df = data_loader.load_and_process()
    year_df = data_loader.get_year_df()
    unique_countries = data_loader.get_unique_countries()
    unique_sectors = data_loader.get_unique_sectors()

    ov_plot_1 = st.session_state['plots']['ov_plot_1']
    ov_plot_2 = st.session_state['plots']['ov_plot_2']
    ov_plot_3 = st.session_state['plots']['ov_plot_3']
    ov_plot_4 = st.session_state['plots']['ov_plot_4']
    ov_plot_5 = st.session_state['plots']['ov_plot_5']
    ov_plot_6 = st.session_state['plots']['ov_plot_6']

    # df = st.session_state['df_to_show']
    # year_df = st.session_state['year_df']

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
    #st.subheader("Filter the Data")
    df, year_df = helper.filter_data(
        df,
        year_df,
        unique_countries,
        unique_sectors
    )
    
    # PLOTS
    ov_plot_1 = visualizer.overview_plot_1(df)
    ov_plot_2 = visualizer.overview_plot_2(df)
    ov_plot_3 = visualizer.overview_plot_3(df)
    ov_plot_4 = visualizer.overview_plot_4(df)
    ov_plot_5 = visualizer.overview_plot_5(df)
    ov_plot_6 = visualizer.plot_years(year_df)
    
    plots_dict = {
        'ov_plot_1': ov_plot_1,
        'ov_plot_2': ov_plot_2,
        'ov_plot_3': ov_plot_3,
        'ov_plot_4': ov_plot_4,
        'ov_plot_5': ov_plot_5,
        'ov_plot_6': ov_plot_6
    }
    
    st.session_state['plots'].update(plots_dict)
    
    with st.expander("Companies", expanded=True):
        st.plotly_chart(ov_plot_1, theme=None, use_container_width=True)
        st.plotly_chart(ov_plot_4, theme=None, use_container_width=True)
    
    with st.expander("Subsectors", expanded=False):
        st.plotly_chart(ov_plot_2, theme=None, use_container_width=True)
        st.plotly_chart(ov_plot_5, theme=None, use_container_width=True)
        
    with st.expander("Targets", expanded=False):
        st.plotly_chart(ov_plot_3, theme=None, use_container_width=True)
        st.plotly_chart(ov_plot_6, theme=None, use_container_width=True)
        
    
    
    
    
overview_show_content()

