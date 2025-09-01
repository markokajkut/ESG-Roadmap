import streamlit as st
from load_data import DataLoader
from helpers import HelperClass
from visualize import Visualizer
from report import report_form
from enums import EsgTheme

data_loader = DataLoader()
helper = HelperClass()
visualizer = Visualizer()

def renewables_show_content():
    
    helper.load_session_states()
         
    st.html(
        """
        <h2 style="text-align: left; font-size: 30px;">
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


    df = st.session_state['df_to_show_renewables']
    year_df = st.session_state['year_df_renewables']
    
    # REPORT FORM
    with st.sidebar:
        report_form(helper)
            
    # DATA FILTER
    st.subheader("Filter the data")
    df, year_df = helper.filter_data(target=EsgTheme.RENEWABLES.value)
        
    # PLOTS
    renewables_plot_1 = visualizer.call_single_theme_companies_plot(df, EsgTheme.RENEWABLES.value)
    renewables_plot_2 = visualizer.call_single_theme_subsectors_plot(df, EsgTheme.RENEWABLES.value)
    renewables_plot_3 = visualizer.plot_years(year_df, f" {EsgTheme.RENEWABLES.value}")
    
    plots_dict = {
        'renewables_plot_1': (renewables_plot_1, helper.generate_plots_as_pngs(renewables_plot_1)),
        'renewables_plot_2': (renewables_plot_2, helper.generate_plots_as_pngs(renewables_plot_2)),
        'renewables_plot_3': (renewables_plot_3, helper.generate_plots_as_pngs(renewables_plot_3)),
    }
    
    st.session_state['plots'].update(plots_dict)
    
    st.plotly_chart(renewables_plot_1, theme=None, use_container_width=True)
    st.plotly_chart(renewables_plot_2, theme=None, use_container_width=True)
    st.plotly_chart(renewables_plot_3, theme=None, use_container_width=True)
    
    helper.add_logo()
    

renewables_show_content()