import streamlit as st
from load_data import DataLoader
from helpers import HelperClass
from visualize import Visualizer
from report import report_form
from enums import EsgTheme

data_loader = DataLoader()
helper = HelperClass()
visualizer = Visualizer()

def waste_show_content():
    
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
            Waste Management
        </h2>
        """
    )


    df = st.session_state['df_to_show_waste']
    year_df = st.session_state['year_df_waste']
    
   # REPORT FORM
    with st.sidebar:
        report_form(helper)
            
    # DATA FILTER
    st.subheader("Filter the data")
    df, year_df = helper.filter_data(target=EsgTheme.WASTE.value)
    
    # PLOTS
    waste_plot_1 = visualizer.call_single_theme_companies_plot(df, EsgTheme.WASTE.value)
    waste_plot_2 = visualizer.call_single_theme_subsectors_plot(df, EsgTheme.WASTE.value)
    waste_plot_3 = visualizer.plot_years(year_df, f" {EsgTheme.WASTE.value}")
    
    plots_dict = {
        'waste_plot_1': (waste_plot_1, helper.generate_plots_as_pngs(waste_plot_1)),
        'waste_plot_2': (waste_plot_2, helper.generate_plots_as_pngs(waste_plot_2)),
        'waste_plot_3': (waste_plot_3, helper.generate_plots_as_pngs(waste_plot_3))
    }
    
    st.session_state['plots'].update(plots_dict)
    
    st.plotly_chart(waste_plot_1, theme=None, use_container_width=True)
    st.plotly_chart(waste_plot_2, theme=None, use_container_width=True)
    st.plotly_chart(waste_plot_3, theme=None, use_container_width=True)
    
    helper.add_logo()
    

waste_show_content()