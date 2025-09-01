import streamlit as st
from load_data import DataLoader
from helpers import HelperClass
from visualize import Visualizer
from report import report_form

data_loader = DataLoader()
helper = HelperClass()
visualizer = Visualizer()

def overview_show_content():
    
    helper.load_session_states()
                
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

    df = st.session_state['df_to_show']
    year_df = st.session_state['year_df']

    # REPORT FORM
    with st.sidebar:
        report_form(helper)

    # DATA FILTER
    st.html(
        """
        <h2 style="text-align: left; font-size: 20px">
            Filter the Data
        </h2>
        """
    )
    #st.subheader("Filter the Data")
    df, year_df = helper.filter_data()
    
    # PLOTS
    ov_plot_1 = visualizer.overview_plot_1(df)
    ov_plot_2 = visualizer.overview_plot_2(df)
    ov_plot_3 = visualizer.overview_plot_3(df)
    ov_plot_4 = visualizer.overview_plot_4(df)
    ov_plot_5 = visualizer.overview_plot_5(df)
    ov_plot_6 = visualizer.plot_years(year_df)
    
    plots_dict = {
        'ov_plot_1': (ov_plot_1, helper.generate_plots_as_pngs(ov_plot_1)),
        'ov_plot_2': (ov_plot_2, helper.generate_plots_as_pngs(ov_plot_2)),
        'ov_plot_3': (ov_plot_3, helper.generate_plots_as_pngs(ov_plot_3)),
        'ov_plot_4': (ov_plot_4, helper.generate_plots_as_pngs(ov_plot_4)),
        'ov_plot_5': (ov_plot_5, helper.generate_plots_as_pngs(ov_plot_5)),
        'ov_plot_6': (ov_plot_6, helper.generate_plots_as_pngs(ov_plot_6))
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
        
    
    helper.add_logo()
    
    
overview_show_content()

