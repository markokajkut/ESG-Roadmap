import os
import io
import streamlit as st
import plotly.io as pio
from fpdf import FPDF
from datetime import datetime
from io import BytesIO

current_dir = os.path.dirname(os.path.abspath(__file__))
img_dir = os.path.join(current_dir, 'img')
report_dir = os.path.join(current_dir, "reports")

WIDTH = 297
HEIGHT = 210
PLOT_WIDTH = 210
PLOT_HEIGHT = 60
SIDEBAR_WIDTH = 32
LOGO_WIDTH = 50
HEADER_HEIGHT = 15
FOOTER_HEIGHT = 15
MARGIN = 5
ESG_GREEN = (34, 158, 153)
ESG_BLACK = (33, 37, 41)
EFFECTIVE_AREA_WIDTH = WIDTH - 2*MARGIN - LOGO_WIDTH
#font_family = "DejaVuSans"
font_family = "Helvetica"
#font_family = "Times"

def get_current_month():
    # Get the current date
    current_date = datetime.now()

    # Format it as "Month Year"
    formatted_date = current_date.strftime("%B %Y")
    return formatted_date.strip()

def get_current_date():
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
    

def header(pdf, width, margin, header_height, font_family, draw_color, logo_width, header_text1, header_text2):
    
    pdf.set_margins(margin, margin, margin)
    pdf.set_font(font_family, 'I', 12)
    pdf.set_draw_color(draw_color)
    pdf.set_line_width(0.2)
    pdf.cell(w=55, h=header_height)
    pdf.cell(
        w=0, h=header_height, 
        text=header_text1, align="L", 
        new_x="LEFT", new_y="TOP"
    )
    pdf.set_font(font_family, 'I', 8)
    pdf.multi_cell(
        w=0, h=4, 
        max_line_height=3, 
        text=header_text2, 
        align="R", 
        new_x="LMARGIN", new_y="NEXT"
    )
    pdf.line(55, header_height, width-margin, header_height)
    pdf.image(os.path.join(img_dir, 'logo.png'), x=margin, y=0, w=logo_width, h=10)

        
def footer(pdf, logo_width, effective_area_width, footer_text, font_family):
    
    pdf.set_xy(5, 184)
    pdf.set_font(font_family, 'I', 12)
    pdf.cell(w=logo_width, h=0)
    pdf.cell(w=effective_area_width/2, h=6, text=str(pdf.page_no()), align="L", border="T")
    pdf.cell(w=effective_area_width/2, h=6, text=footer_text, align="R", border="T")
    pdf.set_xy(5, 14)


def new_page_routine(pdf, header_page1):
    pdf.add_page()
    header(
        pdf=pdf,
        width=WIDTH, 
        margin=MARGIN,
        header_height=HEADER_HEIGHT,
        font_family=font_family,
        draw_color=ESG_GREEN,
        logo_width=LOGO_WIDTH, 
        header_text1=header_page1, 
        header_text2=f"Manufacturing Sector\nESG Target Report\n{get_current_date()}"
    )
    footer(
        pdf=pdf,
        font_family=font_family,
        logo_width=LOGO_WIDTH,
        effective_area_width=EFFECTIVE_AREA_WIDTH,
        footer_text=header_page1
    )


def generate_report(report_name):
    
    
    # for item in st.session_state['plots'].items():
    #     pio
        
    plot_items = list(st.session_state['plots'].items())

    pdf = FPDF("L", "mm", "A4")
    pdf.set_margins(MARGIN, MARGIN, MARGIN)

    # INTRO

    new_page_routine(pdf, "Intro")

    pdf.set_fill_color(ESG_GREEN)
    pdf.set_font(font_family, 'BI', 8)
    pdf.ln(13)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Overview\n(Page 2)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Overview (cont'd)\n(Page 3)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Carbon emissions\n(Page 4)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Gender equality\n(Page 5)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Renewables\n(Page 6)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Supply chain\n(Page 7)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Waste management\n(Page 8)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Water management\n(Page 9)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="About us\n(Appendix A)", align="C", new_x="LMARGIN", fill=True)
    pdf.ln(5)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Disclaimer\n(Appendix B)", align="C", new_x="LMARGIN", new_y="TMARGIN", fill=True)

    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.set_font(font_family, 'B', 15)
    pdf.ln(15)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.multi_cell(w=0, h=7, text="ESG Target Report\nManufacturing Sector", align="C", new_x="LEFT", new_y="NEXT")
    pdf.ln(5)
    pdf.set_font('Courier', 'U', 8)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.cell(w=0, h=0, text="About ESGRoadmap", align="C", new_x="LEFT", new_y="NEXT")
    pdf.ln(5)
    pdf.cell(w=LOGO_WIDTH, h=0)
    about_esg_txt = """
    ESGRoadmap provides analytical solutions to help you analyse a company's sustainability targets.\n
    We are on a mission to organise the world's sustainability commitments. For more information and to set up your account, go to:\n
    --www.esgroadmap.com-- or connect with us on LinkedIn
    """
    pdf.set_font('Courier', '', 8)
    pdf.multi_cell(w=0, h=7, text=about_esg_txt, align="C", new_x="LEFT", new_y="NEXT", max_line_height=2, link="https://esgroadmap.com/", markdown=True)
    pdf.image(os.path.join(img_dir, 'li_logo.png'), x=(WIDTH+LOGO_WIDTH)/2-MARGIN, y=60, w=10, h=10, link="https://www.linkedin.com/company/esgroadmap/about/")
    pdf.ln(20)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.set_font(font_family, 'B', 12)
    pdf.cell(w=0, h=0, text="This report contains data about", align="C", new_x="LEFT", new_y="NEXT")
    pdf.ln(10)
    pdf.cell(w=LOGO_WIDTH+15, h=0)
    pdf.set_draw_color(ESG_GREEN)
    pdf.set_font(font_family, '', 12)

    pdf.cell(w=EFFECTIVE_AREA_WIDTH/3-20, h=20, text="**__112 Companies__**", border=1, align="R", markdown=True)
    pdf.image(os.path.join(img_dir, 'companies.png'), x=MARGIN+LOGO_WIDTH+5+15, y=90.5, w=15, h=15)
    pdf.cell(w=20, h=0)

    pdf.cell(w=EFFECTIVE_AREA_WIDTH/3-20, h=20, text="**__10 Countries__**", border=1, align="R", markdown=True)
    pdf.image(os.path.join(img_dir, 'countries1.png'), x=MARGIN+LOGO_WIDTH+5+EFFECTIVE_AREA_WIDTH/3+15, y=90.5, w=15, h=15)
    pdf.cell(w=20, h=0)

    pdf.cell(w=EFFECTIVE_AREA_WIDTH/3-20, h=20, text="**__67 Subsectors__**", border=1, align="R", markdown=True)
    pdf.image(os.path.join(img_dir, 'subsectors.png'), x=MARGIN+LOGO_WIDTH+5+2*EFFECTIVE_AREA_WIDTH/3+15, y=90.5, w=15, h=15)

    pdf.ln(30)
    pdf.set_font(font_family, 'BU', 12)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.cell(w=0, h=0, text="Highlights", align="C", new_x="LMARGIN", new_y="NEXT")
    highlights_text=u"""
    * 95% of listed companies in sector have carbon related goals\n
    * Least prominent are goals relating to gender (18% of firms) and waste management (23%)\n
    * Limited granularity of roadmap and intermediate objectives, with c. 70% of ESG goals in sector clustered in nicely rounded years, such as 2025, 2040 and 2050\n
    * Transitioning sectors at forefront of goals: auto manufacturing (account for 8% of identified ESG goals) and refineries (7%)\n
    * Water management a growing with theme with major manufacturing firms deploying as many as 6 distinct goals in this category
    """
    pdf.set_font(font_family, '', 10)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.multi_cell(w=0, h=5, text=highlights_text, align="L", max_line_height=5, new_x="LMARGIN")

    # OVERVIEW
    
    new_page_routine(pdf, "Overview")

    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)
    overview_sidebar_txt = """
    * Carbon intensive industry,
    hence dominance of carbon
    and renewables goals
    * Surprisingly few
    companies have outspoken
    supply chain goals to help
    meet Scope 3 reduction,
    mostly implicit in carbon
    goals
    * Equally, noting historically
    male-driven industry,
    surprising to see few set
    explicit gender goals
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=overview_sidebar_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[0][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image(BytesIO(plot_items[0][1][1]), x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_1.png'][0]/2, h=images_all['./plot_1.png'][1]/2)
    #pdf.ln(2)
    pdf.image(plot_items[1][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_2.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_2.png'][0]/2, h=images_all['./plot_2.png'][1]/2)
    pdf.image(plot_items[2][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_3.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_3.png'][0]/2, h=images_all['./plot_3.png'][1]/2)

    new_page_routine(pdf, "Overview")

    pdf.set_font(font_family, 'BIU', 8)

    #pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    #pdf.ln(1)
    pdf.set_font(font_family, 'I', 8)
    overview_sidebar_txt = """
    * About a quarter of
    goals are backended: reflecting
    mostly carbon
    topics.
    * Approximately half
    of goals are during
    this decade, which
    are of course most
    relevant given will
    likely fall within
    tenure of current
    senior
    management
    * Transitioning
    sectors at forefront
    of goals, both firms
    classified as auto
    manufacturing (8%
    of total goals) and
    refineries (7% of
    total goals
    * NOTE:
    In all the charts the mention of count refers to the count of targets per item , while % refers to the count of targets per certain 
    item divided by the total sum of targets.
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=overview_sidebar_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[3][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_4.png', x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_4.png'][0]/2, h=images_all['./plot_4.png'][1]/2)
    pdf.image(plot_items[4][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_5.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_5.png'][0]/2, h=images_all['./plot_5.png'][1]/2)
    pdf.image(plot_items[5][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_6.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_6.png'][0]/2, h=images_all['./plot_6.png'][1]/2)

    pdf.set_xy(MARGIN+LOGO_WIDTH, 150)
    #pdf.cell(w=LOGO_WIDTH, h=0)

    pdf.set_font(font_family, '', 10)
    #pdf.multi_cell(w=0, h=5, text=third_page_txt, align="L", max_line_height=5, new_x="LMARGIN")

    ### CARBON ###

    new_page_routine(pdf, "Carbon emissions")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    fourth_pg_txt = """
    Relatively backended with 70% of
    goals in 2030 and
    later
    Most goals
    communicated by
    the oil industry,
    under clear
    pressure to
    decarbonise
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=fourth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[6][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_7.png', x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_7.png'][0]/2, h=images_all['./plot_7.png'][1]/2)
    pdf.image(plot_items[7][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_8.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_8.png'][0]/2, h=images_all['./plot_8.png'][1]/2)
    pdf.image(plot_items[8][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_9.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_9.png'][0]/2, h=images_all['./plot_9.png'][1]/2)

    ### RENEWABLES ###

    new_page_routine(pdf, "Renewables")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    fifth_pg_txt = """
    * Renewable
    energy sourcing
    goals relatively
    front-ended, with
    around 60% of
    goals occuring by
    2030


    * STATS:
    44 companies within 32 subsectors and 6 countries choose distinct targets regarding renewables
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=fifth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[9][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_10.png', x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_10.png'][0]/2, h=images_all['./plot_10.png'][1]/2)
    pdf.image(plot_items[10][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_11.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_11.png'][0]/2, h=images_all['./plot_11.png'][1]/2)
    pdf.image(plot_items[11][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_12.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_12.png'][0]/2, h=images_all['./plot_12.png'][1]/2)

    ### SUPPLIERS ###

    new_page_routine(pdf, "Supply chain")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    sixth_pg_txt = """
    * Limited adoption
    of explicit supply
    chain goals
    Also no proper
    roadmap, with
    most firms only
    deploying 1-2
    goals and these
    goals occuring in
    2025 or 2030


    * STATS:
    30 companies within 23 subsectors and 5 countries choose distinct targets regarding supply chain
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=sixth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[12][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_13.png', x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_13.png'][0]/2, h=images_all['./plot_13.png'][1]/2)
    pdf.image(plot_items[13][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_14.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_14.png'][0]/2, h=images_all['./plot_14.png'][1]/2)
    pdf.image(plot_items[14][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_15.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_15.png'][0]/2, h=images_all['./plot_15.png'][1]/2)


    ### WATER ###

    new_page_routine(pdf, "Water management")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    seventh_pg_txt = """
    * Water is a major
    resource in many
    manufacturing
    Major firms have
    as many as 6
    distinct goals to
    manage their
    water use
    34% of goals strive
    to make major
    improvements by
    2030


    * STATS:
    31 companies within 23 subsectors and 5 countries choose distinct targets regarding water management
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=seventh_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[15][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_16.png', x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_16.png'][0]/2, h=images_all['./plot_16.png'][1]/2)
    pdf.image(plot_items[16][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_17.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_17.png'][0]/2, h=images_all['./plot_17.png'][1]/2)
    pdf.image(plot_items[17][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_18.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_18.png'][0]/2, h=images_all['./plot_18.png'][1]/2)


    ### WASTE MANAGEMENT ###

    new_page_routine(pdf, "Waste management")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    eigth_pg_txt = """
    * While all
    subsectors
    necessarily
    produce waste,
    most goals
    amongst firms with
    consumer brand
    recognition (eg.
    GM, HP, 3m)


    * STATS:
    26 companies within 22 subsectors and 3 countries choose distinct targets regarding waste
    management
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=eigth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[18][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_19.png', x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_19.png'][0]/2, h=images_all['./plot_19.png'][1]/2)
    pdf.image(plot_items[19][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_20.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_20.png'][0]/2, h=images_all['./plot_20.png'][1]/2)
    pdf.image(plot_items[20][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_21.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_21.png'][0]/2, h=images_all['./plot_21.png'][1]/2)


    ### GENDER ###

    new_page_routine(pdf, "Gender equality")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    eigth_pg_txt = """
    * Still relatively
    infrequently
    applied goals
    However,
    somewhat more
    urgency than
    other themes with
    goals all in the
    2020s


    * STATS:
    20 companies within 18 subsectors and 3 countries choose distinct targets regarding gender equality
    """
    pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text=eigth_pg_txt, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)
    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.image(plot_items[21][1][1], x=MARGIN+LOGO_WIDTH-5, y=16, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_22.png', x=MARGIN+LOGO_WIDTH-5, y=16, w=images_all['./plot_22.png'][0]/2, h=images_all['./plot_22.png'][1]/2)
    pdf.image(plot_items[22][1][1], x=MARGIN+LOGO_WIDTH-5, y=70, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_23.png', x=MARGIN+LOGO_WIDTH-5, y=70, w=images_all['./plot_23.png'][0]/2, h=images_all['./plot_23.png'][1]/2)
    pdf.image(plot_items[23][1][1], x=MARGIN+LOGO_WIDTH-5, y=122, w=PLOT_WIDTH, h=PLOT_HEIGHT)
    # pdf.image('./plot_24.png', x=MARGIN+LOGO_WIDTH-5, y=122, w=images_all['./plot_24.png'][0]/2, h=images_all['./plot_24.png'][1]/2)


    ### ABOUT ###

    new_page_routine(pdf, "About ESG Roadmap")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    #pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    about_txt1_title = """
    We help you assess the sustainability goals of the world's largest companies.
    The ESGRoadmap formula:
    """
    about_txt1 = """
    * Forward-looking: capturing all the ESG targets a company has announced
    * Primary source: directly extracted from company reports and press releases
    * Transparent: full clarity on the source of each target
    * Holistic: incorporate all sustainability priorities, or specific themes
    * Flexible: searchable by target, metric and target year
    * Updated on at least a monthly basis
    * Full access to our tools and data; no hidden license
    """
    about_txt2 = """
    Our aim is to help you navigate through the maze of company ESG information. Helping you understand the core, forward-looking and quantifiable commitments companies have made. We achieve this through utilizing a combination of AI, NLP and scraping methods. ESG is ever-evolving, and so is ESGRoadmap. Our developers are continuously developing and rolling out new ESG analytical tools and data.
    """
    about_txt3 = """
    We are on a mission to organise the world's sustainability commitments. A company's environmental, social and governance (ESG) strategy is of increasing importance and relevance to all of its stakeholders. Whether that's investors, suppliers, regulators, customers, employees, communities - you name it ! They all want to be informed. Analysing a company's ESG commitments is too time-consuming and complicated. The needle in a large haystack. You have to make your way through a pile of disclosure documents where targets and metrics are scattered throughout. That's why we set up ESGRoadmap - a provider of accessible sustainability-tech solutions.
    """
    pdf.set_font(font_family, 'BU', 12)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.multi_cell(w=0, h=5, text=about_txt1_title, align="C", new_x="LMARGIN", new_y="NEXT", max_line_height=5)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.set_font(font_family, '', 10)
    pdf.multi_cell(w=0, h=5, text=about_txt1, align="L", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.set_font(font_family, 'BU', 12)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.cell(w=0, h=5, text="AIM", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.set_font(font_family, '', 10)
    pdf.multi_cell(w=0, h=5, text=about_txt2, align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.set_font(font_family, 'BU', 12)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.cell(w=0, h=5, text="Mission", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.set_font(font_family, '', 10)
    pdf.multi_cell(w=0, h=5, text=about_txt3, align="C", new_x="LMARGIN", new_y="NEXT", fill=False)


    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)


    ### NOTES ###

    new_page_routine(pdf, "About ESG Roadmap - Notes")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    #pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    notes_txt = """
    Source: reports from companies whose primary NIACS code corresponds with the manufacturing sector and its subsectors Extracted from annual reports of past 3 years Also includes very short term goals for bygone years (2021, 2022), hence target year % chart does not add up to 100%.
    """

    #pdf.set_font(font_family, 'BU', 12)
    #pdf.cell(w=LOGO_WIDTH, h=0)
    #pdf.multi_cell(w=0, h=5, text=about_txt1_title, align="C", new_x="LMARGIN", new_y="NEXT", max_line_height=5)
    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.set_font(font_family, '', 10)
    pdf.multi_cell(w=0, h=5, text=notes_txt, align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    ### DISCLAIMER ###

    new_page_routine(pdf, "Disclaimer")
    pdf.set_font(font_family, 'BIU', 8)

    pdf.ln(10)
    #pdf.multi_cell(w=SIDEBAR_WIDTH, h=5, text="Key Takeaways", align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.ln(5)
    pdf.set_font(font_family, 'I', 8)

    disclaimer_txt = """
    This document has been prepared by ESG Roadmap. This document is not suitable to be relied on by any party wishing to acquire rights against ESG Roadmap for any purpose or in any context. Any party chooses to rely on this document (or any part of it) does so at its own risk. To the fullest extent permitted by law, ESG Roadmap does not accept or assume any responsibility to any readers of its work, this document, or any judgements, conclusions, opinions, findings or recommendations that ESG Roadmap may have formed or made. ESG Roadmap does not assume any responsibility and will not accept any liability in respect of this document to any party. ESG Roadmap does not provide any assurance on the appropriateness or accuracy of sources of information relied upon and does not accept any responsibility for the underlying data used in this document.
    """

    pdf.cell(w=LOGO_WIDTH, h=0)
    pdf.set_font(font_family, '', 10)
    pdf.multi_cell(w=0, h=5, text=disclaimer_txt, align="C", new_x="LMARGIN", new_y="NEXT", fill=False)

    pdf.line(40, 27, 40, HEIGHT-FOOTER_HEIGHT-23)

    pdf.output(os.path.join(report_dir, f'{report_name}.pdf'))