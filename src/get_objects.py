import streamlit as st
from load_data import DataLoader
from helpers import HelperClass
from report import ReportGenerator
from variables import VariableLoader
from visualize import Visualizer

@st.cache_resource
def get_data_loader():
    return DataLoader()

@st.cache_resource
def get_helper():
    return HelperClass()

@st.cache_resource
def get_report_generator():
    return ReportGenerator()

@st.cache_resource
def get_variable_loader():
    return VariableLoader()

@st.cache_resource
def get_visualizer():
    return Visualizer()