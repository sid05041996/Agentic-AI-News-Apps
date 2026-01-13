## All the things related to the nodes would be present within the nodes folder; file named as ''  basic_chatbot_node.py  ""''''

## Note that this will be specific to this particularvuse cases..!!..,,;;

from src.langgraphagenticai.state.state import State

class BasicChatbotNode:
    """
    Basic Chatbot logic implementations.,;;
    """
    def __init__(self, model):
        self.llm=model

    def process(self, state:State)-> dict:
        ##xx    
        """
        Process the input state of the/this and generate  a chatbot response. 
        """
        return {"messages":self.llm.invoke(state['messages'])}  ## Hence this means that this will be the input ;; to the llm whenever the user gives an input within //or// the UI.,;;..!!..,,;;



        