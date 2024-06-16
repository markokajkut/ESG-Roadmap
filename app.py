import os
import base64
import time
import streamlit as st
import streamlit.components.v1 as components
#from streamlit_extras.app_logo import add_logo
from datetime import datetime
from load_data import load_data, get_basic_stats

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

st.set_page_config(
    page_title="ESG Roadmap Report Generator",
    page_icon="📋",
    layout="wide"
)
sector_count_init, country_count_init, company_count_init = get_basic_stats()

if "sector_count" not in st.session_state:
    st.session_state.sector_count = sector_count_init
if "country_count" not in st.session_state:
    st.session_state.country_count = country_count_init
if "company_count" not in st.session_state:
    st.session_state.company_count = company_count_init
    
    
def add_logo():
    """
    Add logo to the sidebar, above multipage selection
    """
    
    image_path = f"{current_dir}/img/logo-modified.png"
    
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
   
   #background-size: 300px 53px
    # st.markdown(
    #     f"""
    #     <style>
    #         [data-testid="stSidebarContent"] {{
    #             background-image: url("data:image/jpeg;base64,{base64_string}");
    #             background-repeat: no-repeat;
    #             background-position: 5px 40px;
    #             background-size: 300px 53px;
    #         }}
    #     </style>
    #     """,
    #     unsafe_allow_html=True,
    # )

add_logo()
#st.logo("logo-biggest.png")
#add_logo(f"{current_dir}/img/logo.png", height=200)

#st.title("ESG Roadmap Report Generator")
st.html(
    """
    <h1 style="text-align: center;">
        ESG Roadmap Report Generator
    </h1>
    """
)

st.html(
    """
    <h2 style="text-align: center;">
        Manufacturing Sector
    </h2>
    """
)

st.html(
    """
    <div style="text-align: center; width: 60%; margin: 0 auto;">
        <pre>
            ESGRoadmap provides analytical solutions to help you analyse company's sustainability targets.
            We are on a mission to organise the world's sustainability commitments. 
        </pre>
    </div>
    """
)
#st.write(f"{current_dir}\img\companies.png")



# For more information and to set up your account, go to:
#             <a href="www.esgroadmap.com">www.esgroadmap.com</a> or connect with us on LinkedIn
#             <a class="li_logo" href="https://www.linkedin.com/company/esgroadmap/about/"><img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS0bGEl9v47XieEtHyj0TqTr1tOXJmib-KHtw&s style="width:120px; height=50px" /></a>

# st.html(
#     f"""
#     <style>
#         [data-testid="stSidebarUserContent"] {{
#             position:relative;
#             bottom: 0;
#             background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS0bGEl9v47XieEtHyj0TqTr1tOXJmib-KHtw&s");
#             background-size: 85% auto;
#             background-repeat: no-repeat;
#             background-position-x: center;
#             background-position-y: bottom;
#             background-position: bottom;
#         }}
#     </style>
#     """
# )

def data_loading():
    with st.status("Fetching New Data...") as status:
        df = load_data()
        time.sleep(1)
        status.update(label="Data Updated!", state="complete")
        
        company_count = df.Company.nunique()
        country_count = df.Country.nunique()
        sector_count = df["sector name #1 (NAICS)"].nunique()      
        
        return df, company_count, country_count, sector_count
        
df = None
with st.sidebar:
    
    # st.write("")
    # st.write("")
    # st.write("")
    # st.write("")
    
    
    # st.html(
    # f"""
    # <style>
    #     [data-testid="stSidebarFooter"] {{
    #         position: absolute;
    #         bottom: 0;
    #         align-items: center;
    #         position: bottom;
    #     }}
    # </style>
    # """
    # )
    
    now = datetime.now().strftime("%B %d, %Y")
    st.markdown(f"Today's Date: **{now}**")
    update_data_button = st.button("Update the Data")
    if update_data_button:
        
        df, company_count, country_count, sector_count = data_loading()
        
        st.session_state.sector_count = sector_count
        st.session_state.country_count = country_count
        st.session_state.company_count = company_count

st.html(
    f'''
    <div class="basic-stats">
        <div>
            <p>{st.session_state.company_count} Companies</p> 
        </div>
        <div>
            <p>{st.session_state.country_count} Countries</p> 
        </div>
        <div>
            <p>{st.session_state.sector_count} Subsectors</p> 
        </div>
    </div>
    '''
)

st.html(
    f"""
    <style>
        [class="basic-stats"] {{
            background-position-x: left;
            background-position-y: center;
            background-color: #E9F4FD;
            width: 50%;
            margin: 0 auto;
        }}
    </style>
    """
)
    
    # st.html(
    # f"""
    # <div data-testid="stSidebarFooter">
    #     <p>TEST</p>
    # </div>
    # """
    # )
    
    # st.html(
    # f"""
    # <style>
    #     [data-testid="stSidebarFooter"] {{
    #         overflow: auto;
    #         position: relative;
    #         position-y: bottom;
    #         position-x: center;
    #         height: 200px;
    #         left: 0;
    #         bottom: 0;
    #         width: 50%;
    #         align-items: center;
    #         text-align: center;
    #         background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS0bGEl9v47XieEtHyj0TqTr1tOXJmib-KHtw&s");
    #     }}
    # </style>
    # """
    # )        

