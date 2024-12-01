import os
import time
import streamlit as st
from load_data import get_year_df
from helpers import add_logo, generate_plots_as_pngs, load_data, load_session_states
from visualize import overview_plot_1, overview_plot_2, overview_plot_3, overview_plot_4, overview_plot_5, plot_years
from report import generate_report

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
img_dir = os.path.join(parent_dir, 'img')
report_dir = os.path.join(parent_dir, "reports")


@st.experimental_fragment(run_every="1d")
def data_loading():
    with st.status("Fetching New Data...") as status:
        df = load_data()
        time.sleep(1)
        status.update(label="Data Updated!", state="complete")      
        
    return df

def overview_show_content():
    
    load_session_states()
                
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
        
        update_data_button = st.button("Get Latest Data")
        if update_data_button:
            df = load_data()
            st.session_state['year_df'] = get_year_df()
            st.session_state['df_to_show'] = df
            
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
            
            
        #with st.form("generate_and_download_report"):
        # Input field for report name
        report_name = st.text_input("Enter the report name", "report")
        if st.button("Generate & Download a PDF Report"):
            
            # Ensure the 'reports' directory exists
            os.makedirs(report_dir, exist_ok=True)
            
            # Generate the report
            generate_report(report_name)
            
                # Read the generated PDF to bytes
            with open(os.path.join(report_dir, f"{report_name}.pdf"), "rb") as file:
                pdf_bytes = file.read()
            
            # Provide a download button for the PDF
            st.download_button(
                label="Download Report",
                data=pdf_bytes,
                file_name=f"{report_name}.pdf",
                mime="application/pdf"
            )
                
            
            
        # generate_report_button = st.button(
        #     label="Generate a PDF Report",
        #     on_click=generate_report
        # )
        # download_report_button = st.download_button(
        #     label="Download a PDF Report",
        #     data=os.path.join(report_dir, "esg_roadmap_report.pdf"),
        #     file_name="esg_roadmap_report.pdf"
        # )
            
    # st.write(list(st.session_state['plots'].items())[0])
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
    
    ov_plot_1 = overview_plot_1(df)
    ov_plot_2 = overview_plot_2(df)
    ov_plot_3 = overview_plot_3(df)
    ov_plot_4 = overview_plot_4(df)
    ov_plot_5 = overview_plot_5(df)
    ov_plot_6 = plot_years(year_df, "", "Open Sans")
    
    plots_dict = {
        'ov_plot_1': (ov_plot_1, generate_plots_as_pngs(ov_plot_1)),
        'ov_plot_2': (ov_plot_2, generate_plots_as_pngs(ov_plot_2)),
        'ov_plot_3': (ov_plot_3, generate_plots_as_pngs(ov_plot_3)),
        'ov_plot_4': (ov_plot_4, generate_plots_as_pngs(ov_plot_4)),
        'ov_plot_5': (ov_plot_5, generate_plots_as_pngs(ov_plot_5)),
        'ov_plot_6': (ov_plot_6, generate_plots_as_pngs(ov_plot_6))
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
        
    # st.write(st.session_state)
    
    # for plot in plots_dict.items():
    #     st.write(generate_plots_as_pngs(plot[1]))
    
    add_logo(img_dir)
    
    
overview_show_content()

