from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field
from typing import List

llm = ChatOllama(model="llama3.2:latest")


class base(BaseModel):
    name:str = Field(description="college name")
    course:str = Field(description="available course")
    
    location:str = Field(description="collegelocation")

class multi(BaseModel):
    colleges:list[base] = Field(description="list of colleges with their details")

structured_llm=llm.with_structured_output(multi)
responce=structured_llm.invoke("send  top 3 MBA colleges name, available course,  and collegelocation in bengaluru")
print(responce)