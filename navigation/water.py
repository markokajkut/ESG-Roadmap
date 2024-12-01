import os
import time
import streamlit as st
from load_data import get_year_df_theme
from helpers import add_logo, generate_plots_as_pngs, load_data, load_session_states
from visualize import call_single_theme_companies_plot, call_single_theme_subsectors_plot, plot_years

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
img_dir = os.path.join(parent_dir, 'img')

@st.experimental_fragment(run_every="1d")
def data_loading():
    with st.status("Fetching New Data...") as status:
        df = load_data()
        time.sleep(1)
        status.update(label="Data Updated!", state="complete")      
        
    return df

def water_show_content():
    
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
            Water Management
        </h2>
        """
    )


    df = st.session_state['df_to_show_water']
    year_df = st.session_state['year_df_water']
    
    with st.sidebar:
        
        update_data_button = st.button("Get Latest Data")
        if update_data_button:
            df = load_data()
            df = df[df['sentence-water'] == 1].reset_index(drop=True)
            st.session_state['year_df_water'] = get_year_df_theme('water')
            st.session_state['df_to_show_water'] = df
            
        st.subheader("Filter the data")
        
        with st.form("filter_data"):
            year_range = st.slider(
                "Select year range",
                value=[st.session_state['year_df_water'].year.unique().tolist()[-1], st.session_state['year_df_water'].year.unique().tolist()[0]],
                min_value=st.session_state['year_df_water'].year.unique().tolist()[-1],
                max_value=st.session_state['year_df_water'].year.unique().tolist()[0]
            )
            chosen_countries = st.multiselect(
                "Select countries",
                options=st.session_state['countries'].Country,
                default=st.session_state['countries'].Country[0]
            )
            submitted = st.form_submit_button("Submit")
            
    
    if submitted:
        
        st.session_state['year_range_filter_water'] = (year_range[0], year_range[1])
        st.session_state['selected_countries_filter_water'] = chosen_countries
        
        df_sub = st.session_state['df_to_show_water'][
            (st.session_state['df_to_show_water']["SentenceTargetYear"] >= st.session_state['year_range_filter_water'][0]) & 
            (st.session_state['df_to_show_water']["SentenceTargetYear"] <= st.session_state['year_range_filter_water'][1]) &
            (st.session_state['df_to_show_water']['Country'].isin(st.session_state['selected_countries_filter_water']))
        ]
        df = df_sub
        year_df_sub = st.session_state['year_df_water'][
            (st.session_state['year_df_water']['year'] >= st.session_state['year_range_filter_water'][0]) & 
            (st.session_state['year_df_water']['year'] <= st.session_state['year_range_filter_water'][1])
        ].reset_index(drop=True)
        year_df = year_df_sub
    
    # st.markdown(f"*{len(df)} records*")
    # st.dataframe(df)
    # st.write(st.session_state)
    # st.dataframe(year_df)
    
    water_plot_1 = call_single_theme_companies_plot(df, "water")
    water_plot_2 = call_single_theme_subsectors_plot(df, "water")
    water_plot_3 = plot_years(year_df, " water", "Open Sans")
    
    plots_dict = {
        'water_plot_1': (water_plot_1, generate_plots_as_pngs(water_plot_1)),
        'water_plot_2': (water_plot_2, generate_plots_as_pngs(water_plot_2)),
        'water_plot_3': (water_plot_3, generate_plots_as_pngs(water_plot_3))
    }
    
    st.session_state['plots'].update(plots_dict)
    
    st.plotly_chart(water_plot_1, theme=None, use_container_width=True)
    st.plotly_chart(water_plot_2, theme=None, use_container_width=True)
    st.plotly_chart(water_plot_3, theme=None, use_container_width=True)
            
    add_logo(img_dir)
    

water_show_content()