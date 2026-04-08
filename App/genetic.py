import streamlit as st
import pandas as pd

def app():
    with open("style.css") as source_des:
        st.markdown(f"<style>{source_des.read()}</style>", unsafe_allow_html = True)
    st.markdown(f"<h1 style='text-align: center;'>Parkinson's genetic</h1>", unsafe_allow_html = True)
    excel_file_path = "../DATASETS/genetic data set/top250parkinsonsgenes.xlsx"
    df = pd.read_excel(excel_file_path)
    st.write(df.head())

if __name__=='__main__':
    app()