from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

llm = ChatOllama(model="llama3.2:latest")

text="hey i am yashwanth i am 20 i work in my farmeland and also iam a trader meet me at turuvekre y7926.gmail.com it is my email id and my phone number is 9876543210" \
""
class base(BaseModel):
    name:str = Field(description="user name")
    email:str = Field(description="user emial")
    phone:int = Field(description="user phone number")
    location:str = Field(description="user location")
    profession:str = Field(description="user  profession")

structured_llm=llm.with_structured_output(base)
responce=structured_llm.invoke(f"send name, email, phone no and location and his profession from text {text}")
print(responce.name and responce.profession)