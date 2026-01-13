## Nodes definitions.,;;..!!..,,;;

from src.langgraphagenticai.state.state import State

class ChatbotWithToolNode:
    """
    Chatbot logic enhanced with tool integrations.,;;
    """
    def __init__(self,model):
        # pass
        self.llm = model

    ## THIS METHOD USES LLM AS IT IS:-
    ## -----------------------------------
    def process(self, state:State) -> dict:  ## within the basic_chatbot_node.py file within this folder.,;;    there was also a process() functions.,;;  wherein we are invoking the llm's based on the messages..!!..,,;;    
        """
        Processes the input state and generates a response with the tools integrations..!!..,,;;
        """
        user_input = state["messages"][-1] if state["messages"] else ""
        llm_response = self.llm.invoke([{"role":"user", "content": user_input}])

        ## Simulate the tools-specifics logics..!!..,,;;:-:-:_:_:-:-:_:_.,;;.,;;.,;;.,;;.,;;.,;;.,;;.,;;.,;;.,;;.,;;
        tools_response = f"Tool integration for: '{user_input}'"

        return {"messages": [llm_response, tools_response]}


    ## ----------------  OR  -------------------------------------------


    ## THIS METHODS HELPS US IN USING THE TOOLS BOUND LLMS;;..!!..,,;;
    ## ------------------------------------------------------------------------
    def create_chatbot(self,tools):
        """
        Returns a chatbot node functions.,;;
        Along with us binding it with the tools.,;;..!!..,,;;  -->>  without which the ivokation or invoking of the llms will not happens..!!..,,;;
        """
        llm_with_tools = self.llm.bind_tools(tools)

        ## internally we are calling this tools bounded llms.,;;..!!..,,;;
        def chatbot_node(state: State):
            """
            Chatbot logic for processing the input state and returning a//or/or//the responses..!!..,,;;
            """
            return {"messages": [llm_with_tools.invoke(state["messages"])]}
        return chatbot_node
