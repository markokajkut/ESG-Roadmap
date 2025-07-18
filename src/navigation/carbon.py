import time
import streamlit as st
from load_data import DataLoader
from helpers import HelperClass
from visualize import Visualizer

data_loader = DataLoader()
helper = HelperClass()
visualizer = Visualizer()

# @st.experimental_fragment(run_every="1d")
# def data_loading():
#     with st.status("Fetching New Data...") as status:
#         df = data_loader.load_and_process()
#         time.sleep(1)
#         status.update(label="Data Updated!", state="complete")      
        
#     return df

def carbon_show_content():
    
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
            Carbon Emissions
        </h2>
        """
    )


    df = st.session_state['df_to_show_carbon']
    year_df = st.session_state['year_df_carbon']
    
    with st.sidebar:
        
        # update_data_button = st.button("Get Latest Data")
        # if update_data_button:
        #     df = data_loader.load_and_process()
        #     df = df[df['sentence-carbon'] == 1].reset_index(drop=True)
        #     st.session_state['year_df_carbon'] = data_loader.get_year_df_theme('carbon')
        #     st.session_state['df_to_show_carbon'] = df
            
        st.subheader("Filter the data")
        
        with st.form("filter_data"):
            year_range = st.slider(
                "Select year range",
                value=[st.session_state['year_df_carbon'].year.unique().tolist()[-1], st.session_state['year_df_carbon'].year.unique().tolist()[0]],
                min_value=st.session_state['year_df_carbon'].year.unique().tolist()[-1],
                max_value=st.session_state['year_df_carbon'].year.unique().tolist()[0]
            )
            chosen_countries = st.multiselect(
                "Select countries",
                options=st.session_state['countries_carbon'].Country,
                default=st.session_state['countries_carbon'].Country[0]
            )
            submitted = st.form_submit_button("Submit")
            
    
    if submitted:
        
        st.session_state['year_range_filter_carbon'] = (year_range[0], year_range[1])
        st.session_state['selected_countries_filter_carbon'] = chosen_countries
        
        df_sub = st.session_state['df_to_show_carbon'][
            (st.session_state['df_to_show_carbon']["SentenceTargetYear"] >= st.session_state['year_range_filter_carbon'][0]) & 
            (st.session_state['df_to_show_carbon']["SentenceTargetYear"] <= st.session_state['year_range_filter_carbon'][1]) &
            (st.session_state['df_to_show_carbon']['Country'].isin(st.session_state['selected_countries_filter_carbon']))
        ]
        df = df_sub
        year_df_sub = st.session_state['year_df_carbon'][
            (st.session_state['year_df_carbon']['year'] >= st.session_state['year_range_filter_carbon'][0]) & 
            (st.session_state['year_df_carbon']['year'] <= st.session_state['year_range_filter_carbon'][1])
        ].reset_index(drop=True)
        year_df = year_df_sub
    
    # st.markdown(f"*{len(df)} records*")
    # st.dataframe(df)
    # st.dataframe(year_df)
    # st.write(st.session_state)
    
    carbon_plot_1 = visualizer.call_single_theme_companies_plot(df, "carbon")
    carbon_plot_2 = visualizer.call_single_theme_subsectors_plot(df, "carbon")
    carbon_plot_3 = visualizer.plot_years(year_df, " carbon")
    
    plots_dict = {
        'carbon_plot_1': (carbon_plot_1, helper.generate_plots_as_pngs(carbon_plot_1)),
        'carbon_plot_2': (carbon_plot_2, helper.generate_plots_as_pngs(carbon_plot_2)),
        'carbon_plot_3': (carbon_plot_3, helper.generate_plots_as_pngs(carbon_plot_3))
    }
    
    st.session_state['plots'].update(plots_dict)
    
    st.plotly_chart(carbon_plot_1, theme=None, use_container_width=True)
    st.plotly_chart(carbon_plot_2, theme=None, use_container_width=True)
    st.plotly_chart(carbon_plot_3, theme=None, use_container_width=True)
            
    helper.add_logo()
    

carbon_show_content()