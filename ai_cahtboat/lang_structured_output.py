from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

llm = ChatOllama(model="llama3.2:latest")


class base(BaseModel):
    name:str = Field(description="college name")
    course:str = Field(description="available course")
    
    location:str = Field(description="collegelocation")
    

structured_llm=llm.with_structured_output(base)
responce=structured_llm.invoke("send  college name, available course,  and collegelocation in bengaluru")
print(responce)