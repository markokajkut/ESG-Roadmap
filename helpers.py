import os
import math
import io
import base64
import streamlit as st
from datetime import datetime
from load_data import load_all_data, process_df, get_year_df, get_year_df_theme, get_unique_countries
from visualize import overview_plot_1, overview_plot_2, overview_plot_3, overview_plot_4, overview_plot_5, plot_years, call_single_theme_companies_plot, call_single_theme_subsectors_plot

def add_logo(img_dir):
    """
    Add logo to the sidebar, above multipage selection
    """
    
    image_path = os.path.join(img_dir, "logo-modified.png")
    
    # Convert image to base64 string
    with open(image_path, "rb") as img_file:
        base64_string = base64.b64encode(img_file.read()).decode()
    
    st.html(
        f"""
        <style>
            [data-testid="stSidebarHeader"] {{
                height: 125px;
                background-image: url("data:image/jpeg;base64,{base64_string}");
                background-repeat: no-repeat;
                background-position: 5px 40px;
                background-size: 85% auto;
            }}
        </style>
        """
    )


def mm_to_pixels(mm_value, dpi=96):
    """
    Converts millimeters to pixels based on the given DPI, rounding up to the nearest whole number.
    
    Parameters:
    mm_value (float): The value in millimeters to convert.
    dpi (int): The DPI (dots per inch), default is 96 (standard screen resolution).
    
    Returns:
    int: The converted value in pixels, rounded up.
    """
    # Conversion formula: pixels = mm * (DPI / 25.4)
    pixels = mm_value * (dpi / 25.4)
    
    # Use math.ceil to round up
    return math.ceil(pixels)

def generate_report_filename():
    # Get today's date
    today = datetime.today()
    
    # Format the date as "Report_Month_Day_Year"
    return today.strftime("Report_%b_%d_%Y")

@st.cache_data
def generate_plots_as_pngs(fig, scale_ratio=2):
    buffer = io.BytesIO()
    #fig1 = fig.update_layout(width=756, height=189)
    fig.write_image(buffer, format='png', width=mm_to_pixels(180)*scale_ratio, height=mm_to_pixels(50)*scale_ratio)
    buffer.seek(0)
    return buffer

def load_data():
    df = load_all_data()
    df = process_df(df)
    return df

def load_session_states():
    
    # OVERVIEW
    
    if 'df_to_show' not in st.session_state:
        df = load_data()
        st.session_state['df_to_show'] = df
        
    if 'year_df' not in st.session_state:
        st.session_state['year_df'] = get_year_df()
        
    if 'countries' not in st.session_state:
        st.session_state['countries'] = get_unique_countries()
        
    if 'year_range_filter' not in st.session_state:
        st.session_state['year_range_filter'] = (st.session_state['year_df'].year.unique().tolist()[-1], st.session_state['year_df'].year.unique().tolist()[0])
    
    if 'selected_countries_filter' not in st.session_state:
        st.session_state['selected_countries_filter'] = st.session_state['countries'].Country[0]
        
    # CARBON
        
    if 'df_to_show_carbon' not in st.session_state and 'df_to_show' not in st.session_state:
        df = load_data()
        df = df[df['sentence-carbon'] == 1].reset_index(drop=True)
        st.session_state['df_to_show_carbon'] = df
    elif 'df_to_show_carbon' not in st.session_state and 'df_to_show' in st.session_state:
        st.session_state['df_to_show_carbon'] = st.session_state['df_to_show'][st.session_state['df_to_show']['sentence-carbon'] == 1].reset_index(drop=True)
        
    if 'year_df_carbon' not in st.session_state:
        st.session_state['year_df_carbon'] = get_year_df_theme('carbon')
        
    if 'countries_carbon' not in st.session_state:
        st.session_state['countries_carbon'] = get_unique_countries(theme='carbon')
        
    if 'year_range_filter_carbon' not in st.session_state:
        st.session_state['year_range_filter_carbon'] = (
            st.session_state['year_df_carbon'].year.unique().tolist()[-1], 
            st.session_state['year_df_carbon'].year.unique().tolist()[0]
        )
    
    if 'selected_countries_filter_carbon' not in st.session_state:
        st.session_state['selected_countries_filter_carbon'] = st.session_state['countries_carbon'].Country[0]
        
    # RENEWABLES
    
    if 'df_to_show_renewables' not in st.session_state and 'df_to_show' not in st.session_state:
        df = load_data()
        df = df[df['sentence-renewables'] == 1].reset_index(drop=True)
        st.session_state['df_to_show_renewables'] = df
    elif 'df_to_show_renewables' not in st.session_state and 'df_to_show' in st.session_state:
        st.session_state['df_to_show_renewables'] = st.session_state['df_to_show'][st.session_state['df_to_show']['sentence-renewables'] == 1].reset_index(drop=True)
        
    if 'year_df_renewables' not in st.session_state:
        st.session_state['year_df_renewables'] = get_year_df_theme('renewables')
        
    if 'countries_renewables' not in st.session_state:
        st.session_state['countries_renewables'] = get_unique_countries(theme='renewables')
        
    if 'year_range_filter_renewables' not in st.session_state:
        st.session_state['year_range_filter_renewables'] = (
            st.session_state['year_df_renewables'].year.unique().tolist()[-1], 
            st.session_state['year_df_renewables'].year.unique().tolist()[0]
        )
    
    if 'selected_countries_filter_renewables' not in st.session_state:
        st.session_state['selected_countries_filter_renewables'] = st.session_state['countries_renewables'].Country[0]
        
    # SUPPLIERS
    
    if 'df_to_show_suppliers' not in st.session_state and 'df_to_show' not in st.session_state:
        df = load_data()
        df = df[df['sentence-suppliers'] == 1].reset_index(drop=True)
        st.session_state['df_to_show_suppliers'] = df
    elif 'df_to_show_suppliers' not in st.session_state and 'df_to_show' in st.session_state:
        st.session_state['df_to_show_suppliers'] = st.session_state['df_to_show'][st.session_state['df_to_show']['sentence-suppliers'] == 1].reset_index(drop=True)
        
    if 'year_df_suppliers' not in st.session_state:
        st.session_state['year_df_suppliers'] = get_year_df_theme('suppliers')
        
    if 'countries_suppliers' not in st.session_state:
        st.session_state['countries_suppliers'] = get_unique_countries(theme='suppliers')
        
    if 'year_range_filter_suppliers' not in st.session_state:
        st.session_state['year_range_filter_suppliers'] = (
            st.session_state['year_df_suppliers'].year.unique().tolist()[-1], 
            st.session_state['year_df_suppliers'].year.unique().tolist()[0]
        )
    
    if 'selected_countries_filter_suppliers' not in st.session_state:
        st.session_state['selected_countries_filter_suppliers'] = st.session_state['countries_suppliers'].Country[0]
        
    # WATER
    
    if 'df_to_show_water' not in st.session_state and 'df_to_show' not in st.session_state:
        df = load_data()
        df = df[df['sentence-water'] == 1].reset_index(drop=True)
        st.session_state['df_to_show_water'] = df
    elif 'df_to_show_water' not in st.session_state and 'df_to_show' in st.session_state:
        st.session_state['df_to_show_water'] = st.session_state['df_to_show'][st.session_state['df_to_show']['sentence-water'] == 1].reset_index(drop=True)
        
    if 'year_df_water' not in st.session_state:
        st.session_state['year_df_water'] = get_year_df_theme('water')
        
    if 'countries_water' not in st.session_state:
        st.session_state['countries_water'] = get_unique_countries(theme='water')
        
    if 'year_range_filter_water' not in st.session_state:
        st.session_state['year_range_filter_water'] = (
            st.session_state['year_df_water'].year.unique().tolist()[-1], 
            st.session_state['year_df_water'].year.unique().tolist()[0]
        )
    
    if 'selected_countries_filter_water' not in st.session_state:
        st.session_state['selected_countries_filter_water'] = st.session_state['countries_water'].Country[0]
        
    # WASTE
    
    if 'df_to_show_waste' not in st.session_state and 'df_to_show' not in st.session_state:
        df = load_data()
        df = df[df['sentence-waste'] == 1].reset_index(drop=True)
        st.session_state['df_to_show_waste'] = df
    elif 'df_to_show_waste' not in st.session_state and 'df_to_show' in st.session_state:
        st.session_state['df_to_show_waste'] = st.session_state['df_to_show'][st.session_state['df_to_show']['sentence-waste'] == 1].reset_index(drop=True)
        
    if 'year_df_waste' not in st.session_state:
        st.session_state['year_df_waste'] = get_year_df_theme('waste')
        
    if 'countries_waste' not in st.session_state:
        st.session_state['countries_waste'] = get_unique_countries(theme='waste')
        
    if 'year_range_filter_waste' not in st.session_state:
        st.session_state['year_range_filter_waste'] = (
            st.session_state['year_df_waste'].year.unique().tolist()[-1], 
            st.session_state['year_df_waste'].year.unique().tolist()[0]
        )
    
    if 'selected_countries_filter_waste' not in st.session_state:
        st.session_state['selected_countries_filter_waste'] = st.session_state['countries_waste'].Country[0]
        
    # GENDER
    
    if 'df_to_show_gender' not in st.session_state and 'df_to_show' not in st.session_state:
        df = load_data()
        df = df[df['sentence-gender'] == 1].reset_index(drop=True)
        st.session_state['df_to_show_gender'] = df
    elif 'df_to_show_gender' not in st.session_state and 'df_to_show' in st.session_state:
        st.session_state['df_to_show_gender'] = st.session_state['df_to_show'][st.session_state['df_to_show']['sentence-gender'] == 1].reset_index(drop=True)
        
    if 'year_df_gender' not in st.session_state:
        st.session_state['year_df_gender'] = get_year_df_theme('gender')
        
    if 'countries_gender' not in st.session_state:
        st.session_state['countries_gender'] = get_unique_countries(theme='gender')
        
    if 'year_range_filter_gender' not in st.session_state:
        st.session_state['year_range_filter_gender'] = (
            st.session_state['year_df_gender'].year.unique().tolist()[-1], 
            st.session_state['year_df_gender'].year.unique().tolist()[0]
        )
    
    if 'selected_countries_filter_gender' not in st.session_state:
        st.session_state['selected_countries_filter_gender'] = st.session_state['countries_gender'].Country[0]
        
    # PLOTS
        
    if 'plots' not in st.session_state:
        st.session_state['plots'] = {
            'ov_plot_1': (
                overview_plot_1(st.session_state['df_to_show']), 
                generate_plots_as_pngs(overview_plot_1(st.session_state['df_to_show']))
            ),
            'ov_plot_2': (
                overview_plot_2(st.session_state['df_to_show']), 
                generate_plots_as_pngs(overview_plot_2(st.session_state['df_to_show']))
            ),
            'ov_plot_3': (
                overview_plot_3(st.session_state['df_to_show']), 
                generate_plots_as_pngs(overview_plot_3(st.session_state['df_to_show']))
            ),
            'ov_plot_4': (
                overview_plot_4(st.session_state['df_to_show']), 
                generate_plots_as_pngs(overview_plot_4(st.session_state['df_to_show']))
            ),
            'ov_plot_5': (
                overview_plot_5(st.session_state['df_to_show']), 
                generate_plots_as_pngs(overview_plot_5(st.session_state['df_to_show']))
            ),
            'ov_plot_6': (
                plot_years(st.session_state['year_df'], "", "Open Sans"), 
                generate_plots_as_pngs(plot_years(st.session_state['year_df'], "", "Open Sans"))
            ),
            'carbon_plot_1': (
                call_single_theme_companies_plot(st.session_state['df_to_show_carbon'], "carbon"), 
                generate_plots_as_pngs(call_single_theme_companies_plot(st.session_state['df_to_show_carbon'], "carbon"))
            ),
            'carbon_plot_2': (
                call_single_theme_subsectors_plot(st.session_state['df_to_show_carbon'], "carbon"), 
                generate_plots_as_pngs(call_single_theme_subsectors_plot(st.session_state['df_to_show_carbon'], "carbon"))
            ),
            'carbon_plot_3': (
                plot_years(st.session_state['year_df_carbon'], " carbon", "Open Sans"),
                generate_plots_as_pngs(plot_years(st.session_state['year_df_carbon'], " carbon", "Open Sans"))
            ),
            'gender_plot_1': (
                call_single_theme_companies_plot(st.session_state['df_to_show_gender'], "gender"), 
                generate_plots_as_pngs(call_single_theme_companies_plot(st.session_state['df_to_show_gender'], "gender"))
            ),
            'gender_plot_2': (
                call_single_theme_subsectors_plot(st.session_state['df_to_show_gender'], "gender"), 
                generate_plots_as_pngs(call_single_theme_subsectors_plot(st.session_state['df_to_show_gender'], "gender"))
            ),
            'gender_plot_3': (
                plot_years(st.session_state['year_df_gender'], " gender", "Open Sans"),
                generate_plots_as_pngs(plot_years(st.session_state['year_df_gender'], " gender", "Open Sans"))
            ),
            'renewables_plot_1': (
                call_single_theme_companies_plot(st.session_state['df_to_show_renewables'], "renewables"), 
                generate_plots_as_pngs(call_single_theme_companies_plot(st.session_state['df_to_show_renewables'], "renewables"))
            ),
            'renewables_plot_2': (
                call_single_theme_subsectors_plot(st.session_state['df_to_show_renewables'], "renewables"), 
                generate_plots_as_pngs(call_single_theme_subsectors_plot(st.session_state['df_to_show_renewables'], "renewables"))
            ),
            'renewables_plot_3': (
                plot_years(st.session_state['year_df_renewables'], " renewables", "Open Sans"),
                generate_plots_as_pngs(plot_years(st.session_state['year_df_renewables'], " renewables", "Open Sans"))
            ),
            'suppliers_plot_1': (
                call_single_theme_companies_plot(st.session_state['df_to_show_suppliers'], "suppliers"), 
                generate_plots_as_pngs(call_single_theme_companies_plot(st.session_state['df_to_show_suppliers'], "suppliers"))
            ),
            'suppliers_plot_2': (
                call_single_theme_subsectors_plot(st.session_state['df_to_show_suppliers'], "suppliers"), 
                generate_plots_as_pngs(call_single_theme_subsectors_plot(st.session_state['df_to_show_suppliers'], "suppliers"))
            ),
            'suppliers_plot_3': (
                plot_years(st.session_state['year_df_suppliers'], " suppliers", "Open Sans"),
                generate_plots_as_pngs(plot_years(st.session_state['year_df_suppliers'], " suppliers", "Open Sans"))
            ),
            'waste_plot_1': (
                call_single_theme_companies_plot(st.session_state['df_to_show_waste'], "waste"), 
                generate_plots_as_pngs(call_single_theme_companies_plot(st.session_state['df_to_show_waste'], "waste"))
            ),
            'waste_plot_2': (
                call_single_theme_subsectors_plot(st.session_state['df_to_show_waste'], "waste"), 
                generate_plots_as_pngs(call_single_theme_subsectors_plot(st.session_state['df_to_show_waste'], "waste"))
            ),
            'waste_plot_3': (
                plot_years(st.session_state['year_df_waste'], " waste", "Open Sans"),
                generate_plots_as_pngs(plot_years(st.session_state['year_df_waste'], " waste", "Open Sans"))
            ),
            'water_plot_1': (
                call_single_theme_companies_plot(st.session_state['df_to_show_water'], "water"), 
                generate_plots_as_pngs(call_single_theme_companies_plot(st.session_state['df_to_show_water'], "water"))
            ),
            'water_plot_2': (
                call_single_theme_subsectors_plot(st.session_state['df_to_show_water'], "water"), 
                generate_plots_as_pngs(call_single_theme_subsectors_plot(st.session_state['df_to_show_water'], "water"))
            ),
            'water_plot_3': (
                plot_years(st.session_state['year_df_water'], " water", "Open Sans"),
                generate_plots_as_pngs(plot_years(st.session_state['year_df_water'], " water", "Open Sans"))
            ),
        }
        
        
def create_secrets_from_env(env_path=".env", secrets_path=".streamlit/secrets.toml"):
    """
    Reads environment variables from a .env file and writes them to a .streamlit/secrets.toml file
    formatted for Streamlit apps.
    
    :param env_path: Path to the .env file
    :param secrets_path: Path to the secrets.toml file to be created
    """
    if not os.path.exists(env_path):
        raise FileNotFoundError(f"The .env file at {env_path} does not exist.")
    
    # Read the .env file and parse its contents
    env_data = {}
    with open(env_path, "r") as env_file:
        for line in env_file:
            # Ignore comments and empty lines
            line = line.strip()
            if line and not line.startswith("#"):
                key, value = line.split("=", 1)
                env_data[key.strip()] = value.strip().strip('"')
    
    # Map .env variables to secrets.toml structure
    secrets_data = (
        f'[connections.{env_data.get("DB_DIALECT")}]\n'
        f'dialect = "{env_data.get("DB_DIALECT")}"\n'
        f'host = "{env_data.get("HOSTNAME")}"\n'
        f'database = "{env_data.get("DB_NAME")}"\n'
        f'username = "{env_data.get("USER_NAME")}"\n'
        f'password = "{env_data.get("PASSWORD")}"\n'
        f'db_view = "{env_data.get("DB_VIEW")}"\n'
    )
    
    # Ensure the .streamlit directory exists
    os.makedirs(os.path.dirname(secrets_path), exist_ok=True)
    
    # Write the secrets.toml file
    with open(secrets_path, "w") as secrets_file:
        secrets_file.write(secrets_data)