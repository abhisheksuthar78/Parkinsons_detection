import streamlit as st
from streamlit_option_menu import option_menu
import spiral, waves, genetic, voice

hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """

st.set_page_config(
        page_title="Parkinson's Disease",
        page_icon = "💊"
)

st.markdown(hide_st_style,unsafe_allow_html=True)

class MultiApp:

    def __init__(self):
        self.apps = []

    def add_app(self, title, func):

        self.apps.append({
            "title": title,
            "function": func
        })

    def run():
        # app = st.sidebar(
        with st.sidebar:        
            app = option_menu(
                menu_title="Parkinson's Disease",
                options=['spiral', 'waves', 'genetic', 'voice'],
                default_index=1,
                styles={
                    "container": {"padding": "20px"},
                    "nav-link": {"--hover-color": "#007bff"},
                    "nav-link-selected": {"background-color": "blue"}}
                )
        

        
        if app == "spiral":
            spiral.app()
        if app == "waves":
            waves.app()    
        if app == "genetic":
            genetic.app()        
        if app == 'voice':
            voice.app()  
             
          
             
    run()