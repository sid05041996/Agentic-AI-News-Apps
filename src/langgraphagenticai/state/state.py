from pydantic import BaseModel, Field
from typing_extensions import TypedDict, List
from langgraph.graph.message import add_messages
from typing import Annotated

class State(TypedDict):
    """
    Represent the structure of the state used in//or/or//within the graphs..,,;;..,,;;..!!..,,;..!!..,,;;
    """
    messages:Annotated[List, add_messages] ##  The ''add_messgaes'' is a rediucer function that goes on appending items//or/or// elements within the lists.,;;..!!..,,;;  ----->> this information gets shared within the graph_builder.py files..,,;;..!!....,,;;
