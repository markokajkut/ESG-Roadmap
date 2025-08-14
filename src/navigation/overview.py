import streamlit as st
import pandas as pd
from datetime import datetime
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

    df_report = st.session_state['df_to_show']
    year_df_report = st.session_state['year_df']
    
    # st.write(len(df))
    # st.write(len(df_report))

    with st.sidebar:
        report_form(helper)

        
        # # REPORT GENERATOR
        # st.subheader("Generate a PDF report")

        # # UPLOAD DATE RANGE SELECTION
        # date_range_control = st.segmented_control("ESG Targets Upload Date Range", ["Whole Range", "Custom"], default="Whole Range", key="date_range_control")
        # if date_range_control == "Custom":
        #     #dates = pd.to_datetime(df_report['upload-date'], format='mixed').dt.date
        #     # st.write(df_report['upload-date'])
        #     upload_date_range = st.date_input(
        #         "ESG Targets Upload Date Range",
        #         value=(df_report['upload-date'].min(), df_report['upload-date'].max()),
        #         min_value=df_report['upload-date'].min(),
        #         max_value=df_report['upload-date'].max()  
        #     )
        #     # upload_date_range_higher = st.date_input(
        #     #     "ESG Targets Higher Upload Date Range", 
        #     #     min_value=pd.to_datetime(df_report['upload-date'].dropna(), format='mixed').dt.date.min(),
        #     #     max_value=pd.to_datetime(df_report['upload-date'].dropna(), format='mixed').dt.date.max(),
        #     #     value=pd.to_datetime(df_report['upload-date'].dropna(), format='mixed').dt.date.max()
        #     # )
        # else:
        #     upload_date_range = (
        #         df_report['upload-date'].min(),
        #         df_report['upload-date'].max(),
        #         # pd.to_datetime(df_report['upload-date'].dropna(), format='mixed').drop_duplicates().dt.date.min(),
        #         # pd.to_datetime(df_report['upload-date'].dropna(), format='mixed').drop_duplicates().dt.date.max()
        #     )
            
        
        # # SECTOR SELECTION
        # sector_selection_control = st.segmented_control("Select Sectors", ["All", "Custom"], default="All", key="sector_selection_control")
        # if sector_selection_control == "Custom":
        #     sector_selection = st.multiselect(
        #         "Select Sector(s)",
        #         st.session_state['unique_sectors']['sector_name'],
        #         default=st.session_state['unique_sectors']['sector_name'].head(5)
        #     )
        # else:
        #     sector_selection = st.session_state['unique_sectors']['sector_name']

        # # TARGET YEARS SELECTION    
        # target_years_control = st.segmented_control("ESG Target Years Range", ["Whole Range", "Custom"], default="Whole Range", key="target_years_control")
        # if target_years_control == "Custom":
        #     year_range = st.slider(
        #         "ESG Target Years Range",
        #         value=[year_df_report.year.unique().tolist()[-1], year_df_report.year.unique().tolist()[0]],
        #         min_value=year_df_report.year.unique().tolist()[-1],
        #         max_value=year_df_report.year.unique().tolist()[0]
        #     )
        # else:
        #     year_range = (year_df_report.year.unique().tolist()[-1], year_df_report.year.unique().tolist()[0])

        # # COUNTRIES SELECTION
        # countries_control = st.segmented_control("Select Countries", ["All", "Custom"], default="All", key="countries_control")
        # if countries_control == "Custom":
        #     chosen_countries = st.multiselect(
        #         "Select Countries",
        #         options=st.session_state['countries'].Country,
        #         default=st.session_state['countries'].Country.head(5)
        #     )
        # else:
        #     chosen_countries = st.session_state['countries'].Country

        # with st.form("report_generation", border=False):
        #     # Input field for report name
        #     report_name = st.text_input("Enter the report name", helper.generate_report_filename())
        #     submitted_generate = st.form_submit_button("Generate Report")

        # if submitted_generate:

        #     # st.write(upload_date_range)
        #     # st.write(sector_selection)
        #     # st.write(year_range)
        #     # st.write(chosen_countries)

        #     # sector_cols = [
        #     #     'sector name #1 (NAICS)',
        #     #     'sector name #2 (NAICS)',
        #     #     'sector name #3 (NAICS)',
        #     #     'sector name #4 (NAICS)',
        #     #     'sector name #5 (NAICS)',
        #     # ]

        #     df_report_subset = df_report[
        #         (df_report['upload-date'] >= upload_date_range[0]) &
        #         (df_report['upload-date'] <= upload_date_range[1]) &
        #         (
        #             (df_report['sector name #1 (NAICS)'].isin(sector_selection)) |
        #             (df_report['sector name #2 (NAICS)'].isin(sector_selection)) |
        #             (df_report['sector name #3 (NAICS)'].isin(sector_selection)) |
        #             (df_report['sector name #4 (NAICS)'].isin(sector_selection)) |
        #             (df_report['sector name #5 (NAICS)'].isin(sector_selection))
        #         ) &
        #         (df_report['Country'].isin(chosen_countries))
        #     ]
            
        #     #st.write(len(df_report_subset))

        #     year_df_report_subset = year_df_report[
        #         (year_df_report['year'] >= year_range[0]) &
        #         (year_df_report['year'] <= year_range[1])
        #     ]

        #     companies_countries_subsectors = (
        #         df_report_subset['Company'].nunique(),
        #         df_report_subset['Country'].nunique(),
        #         df_report_subset['sector name #1 (NAICS)'].nunique()
        #     )

        #     # companies_countries_subsectors_1 = (
        #     #     df_report['Company'].nunique(),
        #     #     df_report['Country'].nunique(),
        #     #     df_report['sector name #1 (NAICS)'].nunique()
        #     # )

        #     # companies_countries_subsectors_2 = (
        #     #     df['Company'].nunique(),
        #     #     df['Country'].nunique(),
        #     #     df['sector name #1 (NAICS)'].nunique()
        #     # )

        #     filters_dict = {
        #         'upload_date_range': upload_date_range,
        #         'sector_selection': sector_selection,
        #         'years_range': year_range,
        #         'countries': chosen_countries,
        #         'companies_countries_subsectors': companies_countries_subsectors
        #     }

        #     # st.write(companies_countries_subsectors)
        #     # st.write(companies_countries_subsectors_1)
        #     # st.write(companies_countries_subsectors_2)

        #     report_plots = helper.load_report_elements(df_report_subset, year_df_report_subset)

        #     report_generator = ReportGenerator(report_plots, filters_dict)
        #     # Generate the report
        #     pdf_bytes = report_generator.generate_report()
            
        #     # Provide a download button for the PDF
        #     st.download_button(
        #         label="Download Report",
        #         data=pdf_bytes,
        #         file_name=f"{report_name}.pdf",
        #         mime="application/pdf"
        #     )
    

    # DATA FILTER
    st.subheader("Filter the Data")
    df, year_df = helper.filter_data()
    # with st.form("filter_data"):
    #     year_range = st.slider(
    #         "Select year range",
    #         value=[st.session_state['year_df'].year.unique().tolist()[-1], st.session_state['year_df'].year.unique().tolist()[0]],
    #         min_value=st.session_state['year_df'].year.unique().tolist()[-1],
    #         max_value=st.session_state['year_df'].year.unique().tolist()[0]
    #     )
    #     chosen_countries = st.multiselect(
    #         "Select countries",
    #         options=st.session_state['countries'].Country,
    #         default=st.session_state['countries'].Country[0]
    #     )
    #     submitted = st.form_submit_button("Submit")
    #     if submitted:
            
    #         st.session_state['year_range_filter'] = (year_range[0], year_range[1])
    #         st.session_state['selected_countries_filter'] = chosen_countries
            
    #         df_sub = st.session_state['df_to_show'][
    #             (st.session_state['df_to_show']["SentenceTargetYear"] >= st.session_state['year_range_filter'][0]) & 
    #             (st.session_state['df_to_show']["SentenceTargetYear"] <= st.session_state['year_range_filter'][1]) &
    #             (st.session_state['df_to_show']['Country'].isin(st.session_state['selected_countries_filter']))
    #         ]
    #         df = df_sub
    #         year_df_sub = st.session_state['year_df'][
    #             (st.session_state['year_df']['year'] >= st.session_state['year_range_filter'][0]) & 
    #             (st.session_state['year_df']['year'] <= st.session_state['year_range_filter'][1])
    #         ].reset_index(drop=True)
    #         year_df = year_df_sub
    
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

