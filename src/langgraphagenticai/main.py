##  So all of these components//or//folders and files will be called from this files..!!..,,;;
import streamlit as st  
import os
from src.langgraphagenticai.LLMs.groqllm import GroqLLM
from src.langgraphagenticai.graph.graph_builder import GraphBuilder
from src.langgraphagenticai.ui.streamlitui.display_result import DisplayResultStreamlit

##calling the loadui.py files.,;;
from src.langgraphagenticai.ui.streamlitui.loadui import LoadStreamlitUI

def load_langgraph_agenticai_app():
    """
    Loads and runs the LangGraph Agnetic AI applicatoion, with the Streamlit UI.
    This function initializes the UI, handles user input, configures the LLM model,
    sets up the graph based on the selected use case, and displays the output while
    implementing exception handling for robustness.,.,
    """
    ## Load the UI's.,m;;:-:-:_:_:-:-:_:_.,;;
    ui=LoadStreamlitUI()
    user_input=ui.load_streamlit_ui()

    if not user_input:
        st.error("⚠️  Error: Failed to load user input from the UI..,,;;;;")
        return 
    user_message = st.chat_input("Enyter your messages:-  ")

    if user_message:
        try:
            ## Configures the LLM's.,;;:-:-:_:_:-:-:_:_:_:_;;:-:-:_:_:-:-;;.,;;.,;;
            obj_llm_config = GroqLLM(user_controls_input=user_input)  ## calls the GroqLLM class from the groqllm.py files..!!..,,;;
            model = obj_llm_config.get_llm_model()

            if not model:
                st.error("❗❕ Error: LLM Model could not be initialized..!!..,,;;")
                return

            ##Initializes and sets up the graph based on the use cases..!!..,,;;
            usecase = user_input.get('selected_usecase')
            if not usecase:
                st.error("❗❕ Error: No use case is selected..")
                return    

            ##Graph Builders;;..!!..,,;;:-:-:_:_:-:-:_:_.,;;.,;;
            ### 
            graph_builder= GraphBuilder(model)
            try:
                graph=graph_builder.setup_graph(usecase)
                DisplayResultStreamlit(usecase,graph,user_message).display_result_on_ui()
            except Exception as e:
                st.error(f"❗❕ Error: Graph Set up Failed..")    

        except Exception as e:
            # pass       
            st.error(f"❗❕ Error : Graph set up failed - {e}")
            return














































