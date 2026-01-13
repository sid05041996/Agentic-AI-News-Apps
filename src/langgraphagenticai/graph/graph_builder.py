from langgraph.graph import StateGraph
from src.langgraphagenticai.state.state import State
from langgraph.graph import START, END
from src.langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode
from src.langgraphagenticai.tools.search_tool import get_tools, create_tool_node
from langgraph.prebuilt import tools_condition, ToolNode
from src.langgraphagenticai.nodes.chatbot_with_Tool_node import ChatbotWithToolNode

class GraphBuilder:
    def __init__(self, model):
        self.llm = model  ##  model
        self.graph_builder = StateGraph(State)  ##  State will be defined within the   ''""state""""''   folder;;  ----->> gets called from the state.py file within the state folders..!!..,,;;..!!..,,;;

    def basic_chatbot_build_graph(self):
        """
        Builds a basic chatbot graph using Langgraph.
        This method initialises .,//or/or//.,;; initializes  a chatbot node using the 'BasicChatbotNode' class..
        and integrates it into the graph. The chatbot node is set as both the
        entry and/or/as well as exit points of the graphs..!!..,,;;
        """    
        self.basic_chatbot_node = BasicChatbotNode(self.llm)

        self.graph_builder.add_node("chatbot", self.basic_chatbot_node.process)##these nodes will get populated within the nodes'''' folders..!!..,,;;  ---->>>>> calls the ''process'' method from the basic_chatbot_node.py files..!!..,,;;
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_edge("chatbot", END)  ## All the things related to the nodes would be present within the nodes folder; file named as ''  basic_chatbot_node.py  ""''''

    ## For this use case of web serahc using Tavily Tools.,;;
    def chatbot_with_tools_build_graph(self):
        """
        Builds an advanced chatbot graphs () with tool integration.
        This method creates a chatbot graph that includes both a chatbot node
        and a tool node. It defines tools, initializes the chatbot with tool capabilities, and sets up conditional and direct edges between nodes. This chatbot node is set as the entry points.,;;
        """

        ## Defining the tools and the tools nodes:-:_:_:-.,;;..!!..,,;; (([[ So the Assistant Node over here calls the TAVILY TOOL NODES.,;;..!!..,,;; ]]))
        tools=get_tools()
        tool_node=create_tool_node(tools)

        ## Defining the llms.,;;
        llm=self.llm

        ## Defining // Define the chatbot nodes.,;;..!!..,,;;:-:-:_:_:_:_:-:-.,;;
        obj_chatbot_with_node = ChatbotWithToolNode(llm)
        chatbot_node = obj_chatbot_with_node.create_chatbot(tools)

        ## Add nodes//or//Nodes
        self.graph_builder.add_node("chatbot",chatbot_node)
        self.graph_builder.add_node("tools",tool_node)
        ##Define //or// Defining the conditional and direct edges..!!..,,;;:_:_:_:_:-:-:-:-.,;;
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_conditional_edges("chatbot", tools_condition) ##""  ---->>>> Tool Condition means if the tools condition matches.,;;  it goes to the tools"""'' nodes.,;; else goes to the end//or/or//END's..!!..,,;;
        self.graph_builder.add_edge("tools", "chatbot")  ##add_edgess
        self.graph_builder.add_edge("chatbot", END) ## optional steps..!!..,,;;



    ## This function will be used as the deciding factor.,;; based on the use case.,;; to decide which function to call on top of it..!!..,,;;
    def setup_graph(self, usecase:str):
        """
        Sets up the graph for the selected use cases..!!..,,;;
        """
        if usecase== "Basic Chatbot":
            self.basic_chatbot_build_graph()
        if usecase== "Chatbot with Web Search Tools":
            self.chatbot_with_tools_build_graph()    
        return self.graph_builder.compile()  ##return the compiled graphs..!!..,,;;    