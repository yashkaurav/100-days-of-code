from typing import TypedDict
from langchain.chat_models import chat_model
from langgraph.graph import stategraph,START,end

## code explainer 


class codeState(TypedDict):
    code:str
    explanation:str
    beginer_friendly:str


def explain_code(state:codeState):
 msg =  model.invoke(f"explain the code written in code {state[code]}")
 return {"explanation":msg.content}


def explain_beginer(state:codeState):
    msg=model.invoke(f"") 