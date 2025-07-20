import streamlit as st
from load_data import DataLoader
from helpers import HelperClass
from visualize import Visualizer
from report import ReportGenerator

data_loader = DataLoader()
helper = HelperClass()
visualizer = Visualizer()

def overview_show_content():
    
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
            Data Overview
        </h2>
        """
    )


    df = st.session_state['df_to_show']
    year_df = st.session_state['year_df']
    
    with st.sidebar:
            
        st.subheader("Filter the data")
        
        with st.form("filter_data"):
            year_range = st.slider(
                "Select year range",
                value=[st.session_state['year_df'].year.unique().tolist()[-1], st.session_state['year_df'].year.unique().tolist()[0]],
                min_value=st.session_state['year_df'].year.unique().tolist()[-1],
                max_value=st.session_state['year_df'].year.unique().tolist()[0]
            )
            chosen_countries = st.multiselect(
                "Select countries",
                options=st.session_state['countries'].Country,
                default=st.session_state['countries'].Country[0]
            )
            submitted = st.form_submit_button("Submit")
        
        st.subheader("Generate a PDF report")
        with st.form("report_generation"):
            # Input field for report name
            report_name = st.text_input("Enter the report name", helper.generate_report_filename())
            submitted_generate = st.form_submit_button("Generate report")
        if submitted_generate:
        # if st.button("Generate a PDF Report"):
            report_generator = ReportGenerator()
            # Generate the report
            pdf_bytes = report_generator.generate_report()
            
            # Provide a download button for the PDF
            st.download_button(
                label="Download Report",
                data=pdf_bytes,
                file_name=f"{report_name}.pdf",
                mime="application/pdf"
            )
                
    if submitted:
        
        st.session_state['year_range_filter'] = (year_range[0], year_range[1])
        st.session_state['selected_countries_filter'] = chosen_countries
        
        df_sub = st.session_state['df_to_show'][
            (st.session_state['df_to_show']["SentenceTargetYear"] >= st.session_state['year_range_filter'][0]) & 
            (st.session_state['df_to_show']["SentenceTargetYear"] <= st.session_state['year_range_filter'][1]) &
            (st.session_state['df_to_show']['Country'].isin(st.session_state['selected_countries_filter']))
        ]
        df = df_sub
        year_df_sub = st.session_state['year_df'][
            (st.session_state['year_df']['year'] >= st.session_state['year_range_filter'][0]) & 
            (st.session_state['year_df']['year'] <= st.session_state['year_range_filter'][1])
        ].reset_index(drop=True)
        year_df = year_df_sub
    
    # st.markdown(f"*{len(df)} records*")
    # st.dataframe(df)
    # st.dataframe(year_df)
    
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

