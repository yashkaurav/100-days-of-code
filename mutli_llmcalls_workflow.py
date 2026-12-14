from typing import TypedDict
from langchain.chat_models import chat_model
from langgraph.graph import StateGraph,START,END

## code explainer 


class codeState(TypedDict):
    code:str
    explanation:str
    beginer_friendly:str


def explain_code(state:codeState):
 msg =  model.invoke(f"explain the code written in code {state[code]}")
 return {"explanation":msg.content}


def simplify(state:codeState):
    msg=model.invoke(f"simply this code explaination :{state[explanation]} so that a beginner first year cs student can understand it")  
    return{"beginer_friendly":msg.content}




builder= StateGraph(codeState)

builder.add_node("explain_code",explain_code)
builder.add_node("simplify",simplify)
builder.add_edge(START,"explain_code")
builder.add_egde("explain_code","simplify")
builder.add_egde("simplify",END)

app=builder.compile()

result=app.invoke({"code":" any python code"})

print(result[beginer_friendl])

