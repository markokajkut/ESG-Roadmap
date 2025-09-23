import io
import streamlit as st
import pandas as pd
from fpdf import FPDF
from datetime import datetime
from config import IMG_DIR
from helpers import HelperClass
from variables import VariableLoader
from load_data import get_data_loader
from fpdf.svg import SVGImage

data_loader = get_data_loader()

class ReportGenerator:
    def __init__(self, plot_items, filters):
        self.pdf = FPDF("L", "mm", "A4")
        self.plot_items = plot_items
        self.filters = filters
        self.unique_sectors = data_loader.get_unique_sectors()
        self.unique_countries = data_loader.get_unique_countries()
        self.WIDTH = 297
        self.HEIGHT = 210
        self.PLOT_WIDTH = 180
        self.PLOT_HEIGHT = 55
        self.SIDEBAR_WIDTH = 32
        self.LOGO_WIDTH = 50
        self.HEADER_HEIGHT = 15
        self.FOOTER_HEIGHT = 15
        self.MARGIN = 5
        self.ESG_GREEN = (34, 158, 153)
        self.ESG_BLACK = (33, 37, 41)
        self.EFFECTIVE_AREA_WIDTH = self.WIDTH - 2 * self.MARGIN - self.LOGO_WIDTH
        self.FONT_FAMILY = "Helvetica"
        self.pdf.set_margins(self.MARGIN, self.MARGIN, self.MARGIN)

    @staticmethod
    def get_current_month() -> str:
        """
        Get string value of current month
        """
        # Get the current date
        # Format it as "Month Year"
        formatted_date = datetime.now().strftime("%B %Y")
        return formatted_date.strip()
    
    @staticmethod
    def get_current_date() -> str:
        """
        Get string value of current date
        """
        # Get the current date
        current_date = datetime.now()
        # Get the day of the month and determine the suffix
        day = current_date.day
        if 10 <= day % 100 <= 20:  # Special case for '11th', '12th', '13th', etc.
            suffix = "th"
        else:
            suffix = {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
        # Format the date with the suffix
        formatted_date = current_date.strftime(f"%d{suffix} %B %Y")
        return formatted_date
    

    def header(self, draw_color, header_text1, header_text2) -> None:
        """
        Header of PDF report
        """
        # self.pdf.set_margins(self.MARGIN, self.MARGIN, self.MARGIN)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 12)
        self.pdf.set_draw_color(draw_color)
        self.pdf.set_line_width(0.2)
        self.pdf.cell(w=55, h=self.HEADER_HEIGHT)
        self.pdf.cell(
            w=0, h=self.HEADER_HEIGHT, 
            text=header_text1, align="L", 
            new_x="LEFT", new_y="TOP"
        )
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)
        self.pdf.multi_cell(
            w=0, h=4, 
            max_line_height=3, 
            text=header_text2, 
            align="R", 
            new_x="LMARGIN", new_y="NEXT"
        )
        self.pdf.line(55, self.HEADER_HEIGHT, self.WIDTH-self.MARGIN, self.HEADER_HEIGHT)
        self.pdf.image(IMG_DIR / 'logo.png', x=self.MARGIN, y=0, w=self.LOGO_WIDTH, h=10)

        
    def footer(self, footer_text) -> None:
        """
        Footer of PDF report
        """
        self.pdf.set_xy(5, 184)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 12)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.cell(w=self.EFFECTIVE_AREA_WIDTH/2, h=6, text=str(self.pdf.page_no()), align="L", border="T")
        self.pdf.cell(w=self.EFFECTIVE_AREA_WIDTH/2, h=6, text=footer_text, align="R", border="T")
        self.pdf.set_xy(5, 14)


    def new_page_routine(self, header_page1) -> None:
        """
        Setting of new page, occuring on every page
        """
        self.pdf.add_page()
        upload_date_range_string = f"{(lambda d: d.strftime('%B %Y'))(self.filters['upload_date_range'][0])} - {(lambda d: d.strftime('%B %Y'))(self.filters['upload_date_range'][1])}"
        self.header(
            draw_color=self.ESG_GREEN,
            header_text1=header_page1, 
            header_text2=f"Manufacturing Sector\nESG Target Report\n{upload_date_range_string}"
        )
        self.footer(
            footer_text=header_page1
        )

    def generate_report(self) -> io.BytesIO:
        """
        Generating of the report, main part. Return as bytes object
        """
        
        # pdf.set_margins(MARGIN, MARGIN, MARGIN)

        # INTRO

        self.new_page_routine("Intro")

        self.pdf.set_fill_color(self.ESG_GREEN)
        self.pdf.set_font(self.FONT_FAMILY, 'BI', 8)
        self.pdf.ln(13)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Overview\n(Page 2)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Overview (cont'd)\n(Page 3)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Carbon emissions\n(Page 4)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Gender equality\n(Page 5)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Renewables\n(Page 6)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Supply chain\n(Page 7)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Waste management\n(Page 8)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Water management\n(Page 9)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="About us\n(Appendix A)", align="C", new_x="LMARGIN", fill=True)
        self.pdf.ln(5)
        self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Disclaimer\n(Appendix B)", align="C", new_x="LMARGIN", new_y="TMARGIN", fill=True)

        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.set_font(self.FONT_FAMILY, 'B', 15)
        self.pdf.ln(15)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.multi_cell(w=0, h=7, text="ESG Target Report\nManufacturing Sector", align="C", new_x="LEFT", new_y="NEXT")
        self.pdf.ln(5)
        self.pdf.set_font('Courier', 'U', 8)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.cell(w=0, h=0, text="About ESGRoadmap", align="C", new_x="LEFT", new_y="NEXT")
        self.pdf.ln(5)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        about_esg_txt = """
        ESGRoadmap provides analytical solutions to help you analyse a company's sustainability targets.\n
        We are on a mission to organise the world's sustainability commitments. For more information and to set up your account, go to:\n
        --www.esgroadmap.com-- or connect with us on LinkedIn
        """
        self.pdf.set_font('Courier', '', 8)
        self.pdf.multi_cell(w=0, h=7, text=about_esg_txt, align="C", new_x="LEFT", new_y="NEXT", max_line_height=2, link="https://esgroadmap.com/", markdown=True)
        self.pdf.image(IMG_DIR / 'li_logo.png', x=(self.WIDTH+self.LOGO_WIDTH)/2-self.MARGIN, y=60, w=10, h=10, link="https://www.linkedin.com/company/esgroadmap/about/")
        self.pdf.ln(20)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.set_font(self.FONT_FAMILY, 'B', 12)
        self.pdf.cell(w=0, h=0, text="This report contains data about", align="C", new_x="LEFT", new_y="NEXT")
        self.pdf.ln(10)
        self.pdf.cell(w=self.LOGO_WIDTH+15, h=0)
        self.pdf.set_draw_color(self.ESG_GREEN)
        self.pdf.set_font(self.FONT_FAMILY, '', 12)

        self.pdf.cell(w=self.EFFECTIVE_AREA_WIDTH/3-20, h=20, text=f"**__{self.filters['companies_countries_subsectors'][0]} Companies__**", border=1, align="R", markdown=True)
        self.pdf.image(IMG_DIR / 'companies.png', x=self.MARGIN+self.LOGO_WIDTH+5+15, y=90.5, w=15, h=15)
        self.pdf.cell(w=20, h=0)

        self.pdf.cell(w=self.EFFECTIVE_AREA_WIDTH/3-20, h=20, text=f"**__{self.filters['companies_countries_subsectors'][1]} Countries__**", border=1, align="R", markdown=True)
        self.pdf.image(IMG_DIR / 'countries1.png', x=self.MARGIN+self.LOGO_WIDTH+5+self.EFFECTIVE_AREA_WIDTH/3+15, y=90.5, w=15, h=15)
        self.pdf.cell(w=20, h=0)

        self.pdf.cell(w=self.EFFECTIVE_AREA_WIDTH/3-20, h=20, text=f"**__{self.filters['companies_countries_subsectors'][2]} Subsectors__**", border=1, align="R", markdown=True)
        self.pdf.image(IMG_DIR / 'subsectors.png', x=self.MARGIN+self.LOGO_WIDTH+5+2*self.EFFECTIVE_AREA_WIDTH/3+15, y=90.5, w=15, h=15)

        self.pdf.ln(30)
        self.pdf.set_font(self.FONT_FAMILY, 'BU', 12)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        # self.pdf.cell(w=0, h=10, text="Highlights", align="C", new_x="LMARGIN", new_y="NEXT")
        top_sectors = self.unique_sectors[self.unique_sectors['sector_name'].isin(self.filters['sector_selection'])].head(5)['sector_name']
        top_countries = self.unique_countries[self.unique_countries['Country'].isin(self.filters['countries'])].head(5)['Country']
        # highlights_text = (
        # f"* This report covers ESG targets announced in period between"
        # f"{(lambda d: d.strftime('%B %Y'))(self.filters['upload_date_range'][0])} and"
        # f"{(lambda d: d.strftime('%B %Y'))(self.filters['upload_date_range'][1])}\n"
        # f"* Top 5 sectors that appear on this report are:\n"
        # ", ".join(top5_sectors)
        # f"* The ESG announcments target year range from {self.filters['years_range'][0]}"
        # f"and {self.filters['years_range'][1]}\n"
        # f"* Top 5 countries that appear on the report are:\n"
        # ", ".join(top5_countries)
        # ) 

        highlights_text = (
            f"* This report covers ESG targets announced in period between "
            f"{(lambda d: d.strftime('%B %Y'))(self.filters['upload_date_range'][0])} and "
            f"{(lambda d: d.strftime('%B %Y'))(self.filters['upload_date_range'][1])}\n"
            f"* Top sectors that appear on this report are:\n"
            f"{', '.join(top_sectors)}\n"
            f"* The ESG announcements target years range from {self.filters['years_range'][0]} "
            f"and {self.filters['years_range'][1]}\n"
            f"* Top countries that appear on the report are:\n"
            f"{', '.join(top_countries)}"
        )


        # "* 95% of listed companies in sector have carbon related goals\n"
        # "* Least prominent are goals relating to gender (18% of firms) and waste management (23%)\n"
        # "* Limited granularity of roadmap and intermediate objectives, with c. 70% of ESG goals in sector clustered in nicely rounded years, such as 2025, 2040 and 2050\n"
        # "* Transitioning sectors at forefront of goals: auto manufacturing (account for 8% of identified ESG goals) and refineries (7%)\n"
        # "* Water management a growing with theme with major manufacturing firms deploying as many as 6 distinct goals in this category"
    
        self.pdf.set_font(self.FONT_FAMILY, '', 10)
        #self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.multi_cell(w=0, h=10, text=highlights_text, align="L", max_line_height=6, new_x="LMARGIN")

        # OVERVIEW
        
        self.new_page_routine("Overview")

        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)
        # overview_sidebar_txt = (
        # "* Carbon intensive industry, hence dominance of carbon and renewables goals\n"
        # "* Surprisingly few companies have outspoken supply chain goals to help meet Scope 3 reduction, mostly implicit in carbon goals\n"
        # "* Equally, noting historically male-driven industry, surprising to see few set explicit gender goals"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=overview_sidebar_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['ov_plot_1'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['ov_plot_2'], x=self.MARGIN+self.LOGO_WIDTH-5, y=69, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['ov_plot_3'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)

        self.new_page_routine("Overview")

        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        #pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        #pdf.ln(1)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)
        # overview_sidebar_txt = (
        # "* About a quarter of goals are backended: reflecting mostly carbon topics.\n"
        # "* Approximately half of goals are during this decade, which are of course most relevant given will likely fall within tenure of current senior management\n"
        # "* Transitioning sectors at forefront of goals, both firms classified as auto manufacturing (8% of total goals) and refineries (7% of total goals)\n"
        # "* NOTE:\nIn all the charts the mention of count refers to the count of targets per item , while % refers to the count of targets per certain item divided by the total sum of targets.\n"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=overview_sidebar_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['ov_plot_4'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['ov_plot_5'], x=self.MARGIN+self.LOGO_WIDTH-5, y=67, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT+2)
        self.pdf.image(self.plot_items['ov_plot_6'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)

        self.pdf.set_xy(self.MARGIN+self.LOGO_WIDTH, 150)
        #pdf.cell(w=LOGO_WIDTH, h=0)

        self.pdf.set_font(self.FONT_FAMILY, '', 10)
        #pdf.multi_cell(w=0, h=5, text=third_page_txt, align="L", max_line_height=5, new_x="LMARGIN")

        ### CARBON ###

        self.new_page_routine("Carbon emissions")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        # fourth_pg_txt = (
        # "Relatively backended with 70% of goals in 2030 and later\n"
        # "Most goals communicated by the oil industry, under clear pressure to decarbonise"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=fourth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['carbon_plot_1'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['carbon_plot_2'], x=self.MARGIN+self.LOGO_WIDTH-5, y=67, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['carbon_plot_3'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)

        ### RENEWABLES ###

        self.new_page_routine("Renewables")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        # fifth_pg_txt = (
        # "* Renewable energy sourcing goals relatively front-ended, with around 60% of goals occuring by 2030\n"
        # "* STATS:\n44 companies within 32 subsectors and 6 countries choose distinct targets regarding renewables"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=fifth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['renewables_plot_1'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['renewables_plot_2'], x=self.MARGIN+self.LOGO_WIDTH-5, y=67, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['renewables_plot_3'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)

        ### SUPPLIERS ###

        self.new_page_routine("Supply chain")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        # sixth_pg_txt = (
        # "* Limited adoption of explicit supply chain goals. Also no proper roadmap, with most firms only deploying 1-2 goals and these goals occuring in 2025 or 2030\n"
        # "* STATS:\n 30 companies within 23 subsectors and 5 countries choose distinct targets regarding supply chain"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=sixth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['suppliers_plot_1'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['suppliers_plot_2'], x=self.MARGIN+self.LOGO_WIDTH-5, y=67, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['suppliers_plot_3'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)


        ### WATER ###

        self.new_page_routine("Water management")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        # seventh_pg_txt = (
        # "* Water is a major resource in many manufacturing. Major firms have as many as 6 distinct goals to manage their water use 34% of goals strive to make major improvements by 2030\n"
        # "* STATS:\n31 companies within 23 subsectors and 5 countries choose distinct targets regarding water management"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=seventh_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['water_plot_1'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['water_plot_2'], x=self.MARGIN+self.LOGO_WIDTH-5, y=67, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['water_plot_3'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)


        ### WASTE MANAGEMENT ###

        self.new_page_routine("Waste management")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        # eigth_pg_txt = (
        # "* While all subsectors necessarily produce waste, most goals amongst firms with consumer brand recognition (eg. GM, HP, 3m)\n"
        # "* STATS:\n26 companies within 22 subsectors and 3 countries choose distinct targets regarding waste management"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=eigth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['waste_plot_1'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['waste_plot_2'], x=self.MARGIN+self.LOGO_WIDTH-5, y=67, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['waste_plot_3'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)


        ### GENDER ###

        self.new_page_routine("Gender equality")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        # eigth_pg_txt = (
        # "* Still relatively infrequently applied goals. However, somewhat more urgency than other themes with goals all in the 2020s\n"
        # "* STATS:\n20 companies within 18 subsectors and 3 countries choose distinct targets regarding gender equality"
        # )
        # self.pdf.multi_cell(w=self.SIDEBAR_WIDTH, h=5, text=eigth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        self.pdf.image(self.plot_items['gender_plot_1'], x=self.MARGIN+self.LOGO_WIDTH-5, y=15, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['gender_plot_2'], x=self.MARGIN+self.LOGO_WIDTH-5, y=67, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)
        self.pdf.image(self.plot_items['gender_plot_3'], x=self.MARGIN+self.LOGO_WIDTH-5, y=124, w=self.PLOT_WIDTH, h=self.PLOT_HEIGHT)


        ### ABOUT ###

        self.new_page_routine("About ESG Roadmap")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        #pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        about_txt1_title = (
        "We help you assess the sustainability goals of the world's largest companies.\nThe ESGRoadmap formula:"
        )
        
        about_txt1 = (
        "* Forward-looking: capturing all the ESG targets a company has announced\n"
        "* Primary source: directly extracted from company reports and press releases\n"
        "* Transparent: full clarity on the source of each target\n"
        "* Holistic: incorporate all sustainability priorities, or specific themes\n"
        "* Flexible: searchable by target, metric and target year\n"
        "* Updated on at least a monthly basis\n"
        "* Full access to our tools and data; no hidden license"
        )
        
        about_txt2 = (
        "Our aim is to help you navigate through the maze of company ESG information. Helping you understand the core, forward-looking and quantifiable commitments companies have made. We achieve this through utilizing a combination of AI, NLP and scraping methods. ESG is ever-evolving, and so is ESGRoadmap. Our developers are continuously developing and rolling out new ESG analytical tools and data."
        )
        about_txt3 = (
        "We are on a mission to organise the world's sustainability commitments. A company's environmental, social and governance (ESG) strategy is of increasing importance and relevance to all of its stakeholders. Whether that's investors, suppliers, regulators, customers, employees, communities - you name it ! They all want to be informed. Analysing a company's ESG commitments is too time-consuming and complicated. The needle in a large haystack. You have to make your way through a pile of disclosure documents where targets and metrics are scattered throughout. That's why we set up ESGRoadmap - a provider of accessible sustainability-tech solutions."
        )
        
        self.pdf.set_font(self.FONT_FAMILY, 'BU', 12)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.multi_cell(w=0, h=10, text=about_txt1_title, align="C", new_x="LMARGIN", new_y="NEXT", max_line_height=5)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.set_font(self.FONT_FAMILY, '', 10)
        self.pdf.multi_cell(w=0, h=10, text=about_txt1, align="L", new_x="LMARGIN", new_y="NEXT", fill=False, max_line_height=8)

        self.pdf.set_font(self.FONT_FAMILY, 'BU', 12)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.cell(w=0, h=10, text="AIM", align="C", new_x="LMARGIN", new_y="NEXT")
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.set_font(self.FONT_FAMILY, '', 10)
        self.pdf.multi_cell(w=0, h=10, text=about_txt2, align="C", new_x="LMARGIN", new_y="NEXT", fill=False, max_line_height=8)

        self.pdf.set_font(self.FONT_FAMILY, 'BU', 12)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.cell(w=0, h=10, text="Mission", align="C", new_x="LMARGIN", new_y="NEXT")
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.set_font(self.FONT_FAMILY, '', 10)
        self.pdf.multi_cell(w=0, h=10, text=about_txt3, align="C", new_x="LMARGIN", new_y="NEXT", fill=False, max_line_height=8)


        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        ### NOTES ###

        self.new_page_routine("About ESG Roadmap - Notes")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        #pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        # notes_txt = (
        # "Source: reports from companies whose primary NIACS code corresponds with the manufacturing sector and its subsectors Extracted from annual reports of past 3 years Also includes very short term goals for bygone years (2021, 2022), hence target year % chart does not add up to 100%."
        # )

        #pdf.set_font(font_family, 'BU', 12)
        #pdf.cell(w=LOGO_WIDTH, h=0)
        #pdf.multi_cell(w=0, h=5, text=about_txt1_title, align="C", new_x="LMARGIN", new_y="NEXT", max_line_height=5)
        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.set_font(self.FONT_FAMILY, '', 10)
        # self.pdf.multi_cell(w=0, h=10, text=notes_txt, align="C", new_x="LMARGIN", new_y="NEXT", fill=False, max_line_height=8)

        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)

        ### DISCLAIMER ###

        self.new_page_routine("Disclaimer")
        self.pdf.set_font(self.FONT_FAMILY, 'BIU', 8)

        self.pdf.ln(10)
        #pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

        self.pdf.ln(5)
        self.pdf.set_font(self.FONT_FAMILY, 'I', 8)

        disclaimer_txt = (
        "This document has been prepared by ESG Roadmap. This document is not suitable to be relied on by any party wishing to acquire rights against ESG Roadmap for any purpose or in any context. Any party chooses to rely on this document (or any part of it) does so at its own risk. To the fullest extent permitted by law, ESG Roadmap does not accept or assume any responsibility to any readers of its work, this document, or any judgements, conclusions, opinions, findings or recommendations that ESG Roadmap may have formed or made. ESG Roadmap does not assume any responsibility and will not accept any liability in respect of this document to any party. ESG Roadmap does not provide any assurance on the appropriateness or accuracy of sources of information relied upon and does not accept any responsibility for the underlying data used in this document."
        )

        self.pdf.cell(w=self.LOGO_WIDTH, h=0)
        self.pdf.set_font(self.FONT_FAMILY, '', 10)
        self.pdf.multi_cell(w=0, h=10, text=disclaimer_txt, align="C", new_x="LMARGIN", new_y="NEXT", fill=False, max_line_height=8)

        self.pdf.line(40, 27, 40, self.HEIGHT-self.FOOTER_HEIGHT-23)
        
        pdf_output = io.BytesIO()
        self.pdf.output(pdf_output)
        pdf_output.seek(0)  # Rewind to the start of the byte stream
        return pdf_output.getvalue()  # Return the PDF as bytes


def delete_session_state_vars(*keys) -> None:
    """
    Delete specific keys from Streamlit session_state if they exist.

    Args:
        *keys: One or more string keys to delete from session state.
    """
    for key in keys:
        if key in st.session_state:
            del st.session_state[key]

@st.fragment
def report_form(df, year_df, helper: HelperClass, variable_loader: VariableLoader) -> None:

    # Base step (0%)
    progress_placeholder.progress(progress, text="Step 1: Countries Selection")

    if 'unlock_step_2' not in st.session_state:
        st.session_state['unlock_step_2'] = False
    if 'unlock_step_3' not in st.session_state:
        st.session_state['unlock_step_3'] = False
    if 'unlock_step_4' not in st.session_state:
        st.session_state['unlock_step_4'] = False
    if 'unlock_step_5' not in st.session_state:
        st.session_state['unlock_step_5'] = False

    subsectors_columns = [
        'sector name #1 (NAICS)',
        'sector name #2 (NAICS)',
        'sector name #3 (NAICS)',
        'sector name #4 (NAICS)',
        'sector name #5 (NAICS)'
    ]
    
    df_report = df
    year_df_report = year_df

    df_report_subset = df_report  
    year_df_report_subset = year_df_report
    
    # df_report = st.session_state['df_to_show']
    # year_df_report = st.session_state['year_df']

    # df_report_subset = st.session_state['df_report']  
    # year_df_report_subset = st.session_state['year_df_report']

    # REPORT GENERATOR
    st.subheader("Generate a PDF report")
    
    # RESET
    reset_selection = st.button(
        label="Reset Selection",
        type="primary",
        key="reset_selection_button",
        use_container_width=True,
        on_click=delete_session_state_vars,
        args=[
            "df_report",
            "year_df_report",
            "unlock_step_2",
            "unlock_step_3",
            "unlock_step_4",
            "unlock_step_5",
        ]
    )
    if reset_selection:
        st.rerun(scope="fragment")

    # STEP 1
    # COUNTRIES SELECTION
    st.write("1. Countries Selection")

    countries_control_placeholder = st.empty()
    chosen_countries_placeholder = st.empty()

    countries_control = countries_control_placeholder.segmented_control("Selection Control", ["All", "Custom"], default="All", key="countries_control_widget")
    if countries_control == "Custom":
        chosen_countries = chosen_countries_placeholder.multiselect(
            "Select Countries",
            options=df_report['Country'].unique(),
            default=df_report['Country'].value_counts().head(5).index.tolist()
        )
    else:
        chosen_countries = df_report['Country'].unique()
    
    step_2_button_placeholder = st.empty()
    if step_2_button_placeholder.button("Confirm Selection", key="step_2"):
        st.session_state['unlock_step_2'] = True

    # STEP 2
    if st.session_state['unlock_step_2']:
        countries_control_placeholder.success("Countries Selected!")
        chosen_countries_placeholder.empty()
        step_2_button_placeholder.empty()
        # SECTOR SELECTION
        st.write("2. Sectors Selection")
        sector_selection_control_placeholder = st.empty()
        sector_selection_placeholder = st.empty()
        
        sector_selection_control = sector_selection_control_placeholder.segmented_control("Selection Control", ["All", "Custom"], default="All", key="sector_selection_control_widget")
        if sector_selection_control == "Custom":
            chosen_countries_subset = df_report[df_report['Country'].isin(chosen_countries)]
            sector_subset_unique = (
                pd.Series(chosen_countries_subset[subsectors_columns].values.ravel())
                .loc[
                    lambda x: (x != "*") & (x.notna()) & (~x.str.lower().eq("none"))
                ]  # filter out '*', 'None'
            )
            sector_selection = sector_selection_placeholder.multiselect(
                "Select Sector(s)",
                sector_subset_unique.unique(),
                default=sector_subset_unique.value_counts().head(5).index.tolist()
            )
        else:
            sector_selection = pd.Series(df_report_subset[subsectors_columns].values.ravel())
        
        step_3_button_placeholder = st.empty()
        if step_3_button_placeholder.button("Confirm Selection", key="step_3"):
            st.session_state['unlock_step_3'] = True

        # STEP 3
        if st.session_state['unlock_step_3']:
            sector_selection_control_placeholder.success("Subsectors Selected!")
            sector_selection_placeholder.empty()
            step_3_button_placeholder.empty()
            # TARGET YEARS SELECTION    
            st.write("3. ESG Target Years Range Selection")
            target_years_control_placeholder = st.empty()
            year_range_placeholder = st.empty()

            target_years_control = target_years_control_placeholder.segmented_control("Selection Control", ["Whole Range", "Custom"], default="Whole Range", key="target_years_control_widget")
            if target_years_control == "Custom":
                year_range = year_range_placeholder.slider(
                    "ESG Target Years Range",
                    value=[year_df_report.year.unique().tolist()[-1], year_df_report.year.unique().tolist()[0]],
                    min_value=year_df_report.year.unique().tolist()[-1],
                    max_value=year_df_report.year.unique().tolist()[0]
                )
            else:
                year_range = (year_df_report.year.unique().tolist()[-1], year_df_report.year.unique().tolist()[0])

            step_4_button_placeholder = st.empty()
            if step_4_button_placeholder.button("Confirm Selection", key="step_4"):
                st.session_state['unlock_step_4'] = True

            # STEP 4
            if st.session_state['unlock_step_4']:
                target_years_control_placeholder.success("ESG Target Years Range Selected!")
                year_range_placeholder.empty()
                step_4_button_placeholder.empty()
                # UPLOAD DATE RANGE SELECTION
                st.write("4. Upload Date Range Selection")
                date_range_control_placeholder = st.empty()
                upload_date_range_placeholder = st.empty()
                date_range_control = date_range_control_placeholder.segmented_control(
                    "Selection Control", 
                    ["Whole Range", "Custom"], 
                    default="Whole Range", 
                    key="date_range_control_widget"
                )
                if date_range_control == "Custom":
                    upload_date_range = upload_date_range_placeholder.date_input(
                        "ESG Targets Upload Date Range",
                        value=(df_report['upload-date'].min(), df_report['upload-date'].max()),
                        min_value=df_report['upload-date'].min(),
                        max_value=df_report['upload-date'].max()  
                    )
                else:
                    upload_date_range = (
                        df_report['upload-date'].min(),
                        df_report['upload-date'].max()
                    )
                
                step_5_button_placeholder = st.empty()
                if step_5_button_placeholder.button("Confirm Selection", key="step_5"):
                    st.session_state['unlock_step_5'] = True

                # STEP 5
                if st.session_state['unlock_step_5']:
                    date_range_control_placeholder.success("ESG Target Upload Date Range Selected!")
                    upload_date_range_placeholder.empty()
                    step_5_button_placeholder.empty()
                    with st.form("report_generation", border=False):
                        # Input field for report name
                        report_name = st.text_input("Enter the report name", helper.generate_report_filename())
                        submitted_generate = st.form_submit_button("Generate Report", use_container_width=True)
                    if submitted_generate:
                        df_report_subset = df_report[
                            (df_report['upload-date'] >= upload_date_range[0]) &
                            (df_report['upload-date'] <= upload_date_range[1]) &
                            (df_report["SentenceTargetYear"] >= year_range[0]) & 
                            (df_report["SentenceTargetYear"] <= year_range[1]) &
                            (
                                (df_report['sector name #1 (NAICS)'].isin(sector_selection)) |
                                (df_report['sector name #2 (NAICS)'].isin(sector_selection)) |
                                (df_report['sector name #3 (NAICS)'].isin(sector_selection)) |
                                (df_report['sector name #4 (NAICS)'].isin(sector_selection)) |
                                (df_report['sector name #5 (NAICS)'].isin(sector_selection))
                            ) &
                            (df_report['Country'].isin(chosen_countries))
                        ]

                        year_df_report_subset = year_df_report[
                            (year_df_report['year'] >= year_range[0]) &
                            (year_df_report['year'] <= year_range[1])
                        ]

                        companies_countries_subsectors = (
                            df_report_subset['Company'].nunique(),
                            df_report_subset['Country'].nunique(),
                            df_report_subset['sector name #1 (NAICS)'].nunique()
                        )

                        filters_dict = {
                            'upload_date_range': upload_date_range,
                            'sector_selection': sector_selection,
                            'years_range': year_range,
                            'countries': chosen_countries,
                            'companies_countries_subsectors': companies_countries_subsectors
                        }

                        progress_placeholder = st.empty()
                        progress = 0
                        # Base step (0%)
                        progress_placeholder.progress(progress)

                        # Step 1 (40%)
                        # Prepare plots as PNGs for report
                        report_plots = variable_loader.load_report_elements(df_report_subset, year_df_report_subset)
                        progress = 40
                        progress_placeholder.progress(progress)

                        # Step 2 (70%)
                        # Initialize report generator
                        report_generator = ReportGenerator(report_plots, filters_dict)
                        progress = 60
                        progress_placeholder.progress(progress)

                        # Step 3 (100%)
                        # Generate the report
                        pdf_bytes = report_generator.generate_report()
                        progress = 100
                        progress_placeholder.progress(progress)

                        progress_placeholder.success("Report Ready!")
                        
                        # Provide a download button for the PDF
                        st.download_button(
                            label="Download Report",
                            type="primary",
                            data=pdf_bytes,
                            file_name=f"{report_name}.pdf",
                            mime="application/pdf",
                            use_container_width=True,
                            on_click=delete_session_state_vars,
                            args=[
                                "df_report",
                                "year_df_report",
                                "unlock_step_2",
                                "unlock_step_3",
                                "unlock_step_4",
                                "unlock_step_5"
                            ]
                        )

    return df_report_subset, year_df_report_subset

@st.cache_resource(show_spinner=False)
def get_report_generator():
    return ReportGenerator()