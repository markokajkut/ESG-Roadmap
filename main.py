import os
import base64
import time
import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from load_data import get_basic_stats
from helpers import add_logo
from pathlib import Path
from helpers import load_session_states



# current_dir = os.path.dirname(os.path.abspath(__file__))
# parent_dir = os.path.dirname(current_dir)
# img_dir = os.path.join(current_dir, 'img')
# navigation_dir = os.path.join(current_dir, 'navigation')


# Get the path of the current Python file
current_file_path = Path(__file__)
# Get the parent directory of the current file
current_dir = current_file_path.parent
img_dir = os.path.join(current_dir, 'img')

    
def page_content():
    
    load_session_states()
    
    add_logo(img_dir)
        
    sector_count, country_count, company_count = get_basic_stats()

    if "sector_count" not in st.session_state:
        st.session_state.sector_count = sector_count
    if "country_count" not in st.session_state:
        st.session_state.country_count = country_count
    if "company_count" not in st.session_state:
        st.session_state.company_count = company_count
        
    
    st.html(
        """
        <h2 style="text-align: center; font-size: 30px;">
            ESG Roadmap Report Generator
        </h2>
        """
    )

    st.html(
        """
        <h2 style="text-align: center; font-size: 25px">
            Manufacturing Sector
        </h2>
        """
    )

    st.html(
        """
        <div style="text-align: center; width: 60%; margin: 0 auto; border-radius: 25px; background-color: #f4fafe">
            <i>
                ESGRoadmap provides analytical solutions to help you analyse company's sustainability targets.
                We are on a mission to organise the world's sustainability commitments.
            </i>
        </div>
        """
    )
    
            
    # SIDEBAR
    with st.sidebar:
        
        now = datetime.now().strftime("%B %d, %Y")
        st.markdown(f"Today's Date: **{now}**")
        # update_data_button = st.button("Update the Data")
        # if update_data_button:
            
        #     df, company_count, country_count, sector_count = data_loading()
            
        #     st.session_state.sector_count = sector_count
        #     st.session_state.country_count = country_count
        #     st.session_state.company_count = company_count
        
        st.divider()
        
        # Convert image to base64 string
        with open(os.path.join(img_dir, "companies.png"), "rb") as img_file:
            base64_string = base64.b64encode(img_file.read()).decode()
            
            st.html(
                f'''
                <h5><i>Companies</i></h5>
                <div style="background-color: #f4fafe; display: flex; align-items: center; width: 60%; border-radius: 15px;">
                    <div style="margin-left: 10px">
                        <img src="data:image/jpeg;base64,{base64_string}" style="width: 50px; height: 50px;">
                    </div>
                    <div style="margin-left: 50px; font-size: 25px;">
                        <i>{st.session_state.company_count}</i>
                    </div>
                </div>
                '''
            )
            
        # Convert image to base64 string
        with open(os.path.join(img_dir, "countries2.png"), "rb") as img_file:
            base64_string = base64.b64encode(img_file.read()).decode()
            
            st.html(
                f'''
                <h5><i>Countries</i></h5>
                <div style="background-color: #f4fafe; display: flex; align-items: center; width: 60%; border-radius: 15px;">
                    <div style="margin-left: 10px">
                        <img src="data:image/jpeg;base64,{base64_string}" style="width: 50px; height: 50px;">
                    </div>
                    <div style="margin-left: 50px; font-size: 25px;">
                        <i>{st.session_state.country_count}</i>
                    </div>
                </div>
                '''
            )
            
        # Convert image to base64 string
        with open(os.path.join(img_dir, "subsectors.png"), "rb") as img_file:
            base64_string = base64.b64encode(img_file.read()).decode()
            
            st.html(
                f'''
                <h5><i>Subsectors</i></h5>
                <div style="background-color: #f4fafe; display: flex; align-items: center; width: 60%; border-radius: 15px;">
                    <div style="margin-left: 10px">
                        <img src="data:image/jpeg;base64,{base64_string}" style="width: 50px; height: 50px;">
                    </div>
                    <div style="margin-left: 50px; font-size: 25px;">
                        <i>{st.session_state.sector_count}</i>
                    </div>
                </div>
                '''
            )

       
        st.divider()
        
        with open(os.path.join(img_dir, "li_logo.png"), "rb") as img_file_1, open(os.path.join(img_dir, "website_img.jpg"), "rb") as img_file_2:
            base64_string_1 = base64.b64encode(img_file_1.read()).decode()
            base64_string_2 = base64.b64encode(img_file_2.read()).decode()
            
            st.html(
                f'''
                <div style="display: flex; align-items: center; text-align: center; widht: 100px;">
                    <div style="margin-left: 10px">
                        <a href="https://www.linkedin.com/company/esgroadmap/about/">
                            <img src="data:image/jpeg;base64,{base64_string_1}" style="width: 50px; height: 50px;">
                        </a>
                    </div>
                    <div style="margin-left: 40px;">
                        <a href="https://www.esgroadmap.com">
                            <img src="data:image/jpeg;base64,{base64_string_2}" style="width: 50px; height: 50px;">
                        </a>
                    </div>
                </div>
                '''
            )
            
    # MAIN PART OF THE PAGE
    st.divider()
    cols = st.columns(3)

    with cols[0]:
        
        st.html(
            '''
            <style>
                ul li {
                    padding-left: 20px; /* Space between bullet and text */
                }
            </style>
            <div style="background-color: #f4fafe; display: grid; border-radius: 15px; text-align: center;">
                <h5><i>We help you assess the sustainability goals of the world's largest companies.</i></h5>
                <h6><i>The ESGRoadmap formula:</i></h6>
                <ul style="list-style-position: inside; text-align: left; list-style-type: square;">
                    <li><i><u>Forward-looking</u>: capturing all the ESG targets a company has announced</i></li>
                    <li><i><u>Primary source</u>: directly extracted from company reports and press releases</i></li>
                    <li><i><u>Transparent</u>: full clarity on the source of each target</i></li>
                    <li><i><u>Holistic</u>: incorporate all sustainability priorities, or specific themes</i></li>
                    <li><i><u>Flexible</u>: searchable by target, metric and target year</i></li>
                    <li><i><u>Updated</u> on at least a monthly basis</i></li>
                    <li><i><u>Full access</u> to our tools and data; no hidden license</i></li>
                </ul>
            </div>
            '''
        )

    with cols[1]:
        
        st.html(
            '''
            <div style="background-color: #f4fafe; display: grid; align-items: center; border-radius: 15px; text-align: center;">
                <h5><i>AIM</i></h5>
                <p>
                    <i>
                        Our aim is to help you navigate through the maze of company ESG information. Helping you understand the core, forward-looking and quantifiable
                        commitments companies have made. We achieve this through utilizing a combination of AI, NLP and scraping methods. ESG is ever-evolving, and so
                        is ESGRoadmap. Our developers are continuously developing and rolling out new ESG analytical tools and data.
                    </i>
                </p>
            </div>
            '''
        )
        
    with cols[2]:
        
        st.html(
            '''
            <div style="background-color: #f4fafe; display: grid; align-items: center; border-radius: 15px; text-align: center;">
                <h5><i>MISSION</i></h5>
                <p>
                    <i>
                        We are on a mission to organise the world's sustainability commitments. A company's environmental, social and governance (ESG) strategy is of
                        increasing importance and relevance to all of its stakeholders. Whether that's investors, suppliers, regulators, customers, employees, communities -
                        you name it ! They all want to be informed. Analysing a company's ESG commitments is too time-consuming and complicated. The needle in a large
                        haystack. You have to make your way through a pile of disclosure documents where targets and metrics are scattered throughout. That's why we set
                        up ESGRoadmap - a provider of accessible sustainability-tech solutions.
                    </i>
                </p>
            </div>
            '''
        )
    

def main():
    
    st.set_page_config(
        page_title="Home",
        page_icon=":material/home:",
        layout="wide"
    )
    
    pages = {
        "": [st.Page(page_content, title="Home", default=True, icon=":material/home:")],
        "Overview": [
            st.Page(current_dir / "navigation/overview.py", title="Overview", icon=":material/data_thresholding:"),
            st.Page(current_dir / "navigation/carbon.py", title="Carbon Emissions", icon=":material/factory:"),
            st.Page(current_dir / "navigation/renewables.py", title="Renewables", icon=":material/autorenew:"),
            st.Page(current_dir / "navigation/suppliers.py", title="Supply Chain", icon=":material/local_shipping:"),
            st.Page(current_dir / "navigation/water.py", title="Water Management", icon=":material/water_drop:"),
            st.Page(current_dir / "navigation/waste.py", title="Waste Management", icon=":material/delete:"),
            st.Page(current_dir / "navigation/gender.py", title="Gender Equality", icon=":material/wc:")
        ]
    }
    
    pg = st.navigation(pages)
    pg.run()
    
    
        
if __name__ == "__main__":
    main()