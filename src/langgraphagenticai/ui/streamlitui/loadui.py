import streamlit as st
import os
from src.langgraphagenticai.ui.uiconfigfile import Config  ## this class can be called due to the /it's __init__.py files..!!..,,;;

class LoadStreamlitUI:
    def __init__(self):
        self.config=Config()
        self.usercontrols={}

    def load_streamlit_ui(self):
        st.set_page_config(page_title=":) 🤖 "+self.config.get_page_title(), layout="wide")    
        st.header(":) 🤖 "+self.config.get_page_title())
        with st.sidebar:
            ##Getting the options from config g files:-:-::..!!..,,;;---------------------------
            llm_options = self.config.get_llmo_ptions()  ##llm_optionw
            usecase_options = self.config.get_usecase_options()


            ##LLM selections.,;;..!!..,,;;
            self.usercontrols["selected_llm"]=st.selectbox("Select the LLM of your choice", llm_options)

            if self.usercontrols["selected_llm"]=='Groq':
                ##Model Selections.,;;
                model_options = self.config.get_groq_model_options()  ## this is  needed  so that once Groqw is selected it only selects or shows those models that are part of Groq only//or//itselfs..!!..,,;;
                self.usercontrols["selected_groq_model"]= st.selectbox("Select Model", model_options)
                self.usercontrols["GROQ_API_KEY"]= st.session_state["GROQ_API_KEY"]=st.text_input("API Key", type="password")
                ##  Validate API Keys:-  .,;;  ##
                if not self.usercontrols["GROQ_API_KEY"]:
                    st.warning("❗ Please enter your GROQ API Key to proceed. Don't have? refer to : https://console.groq.com/keys  ")

            ## Use Case selections :-.,;;..!!.....,,,,;;;;  
            # 
            # ## #
            self.usercontrols["selected_usecase"]=st.selectbox("Select the UseCases", usecase_options) 

            if self.usercontrols["selected_usecase"]=="Chatbot with Web Search Tools":
                os.environ["TAVILY_API_KEY"]=self.usercontrols["TAVILY_API_KEY"]=st.session_state["TAVILY_API_KEY"]=st.text_input("This is my TAVILY_API_KEY", type="password")       

                ##Validate//or//Valiudating API KEY:-.,;;
                if not self.usercontrols["TAVILY_API_KEY"]:
                    st.warning("❗ ❗ {Please enter your TAVILY_API_KEY key to proceed. Don't have? refer: https://app.tavily.cim/home}")    

        return self.usercontrols        