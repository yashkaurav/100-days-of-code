from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

llm=ChatOpenAI(model="gpt-mini",temperatur="0",max_tokens="80")

prompt=ChatPromptTemplate(
    system:"you are a product decription summarizer , answer using product spec <product_spec>{product_spec} <product_spec/>"
    human:{question} )

chain=prompt | llm

response = chain.invoke({
    "product_specs": "20000mAh power bank, 65W USB-C PD, weighs 380g",
    "target_audience": "college students"
})
print(response.content)
