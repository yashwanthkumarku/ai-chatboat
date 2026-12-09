from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field
from typing import List

cour=input("Enter the course you want to search for: ") #course
loc=input("Enter the location you want to search for: ")    #location
n=int(input("Enter the number of colleges you want to search for: ")) #number of colleges
llm = ChatOllama(model="llama3.2:latest")


class base(BaseModel):
    name:str = Field(description="college name")
    course:str = Field(description="available course")
    
    location:str = Field(description="collegelocation")

class multi(BaseModel):
    colleges:list[base] = Field(description="list of colleges with their details")

structured_llm=llm.with_structured_output(multi)
responce=structured_llm.invoke(f"send  top {n} {cour} colleges name, available course,  and collegelocation in {loc}")
print(responce)