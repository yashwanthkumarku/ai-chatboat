from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

article="""Mysore, officially known as Mysuru, is a beautiful city in Karnataka, India.
It is famous for its royal heritage, Mysore Palace, and Chamundi Hills.
The city is well known for its grand Dasara festival, Mysore silk, and Mysore Pak.
Mysore is an important destination for tourism, education, and culture."""

llm=ChatOllama(model="llama3.2:latest")
parser=StrOutputParser()

chain1=ChatPromptTemplate.from_template("expalin in 3 lines : {text}")|llm|parser
chain2=ChatPromptTemplate.from_template("write 3 hashtags  : {text}")|llm|parser
chain3=ChatPromptTemplate.from_template("give me 1 quiz question  : {text}")|llm|parser


chain=RunnableParallel(explaination=chain1,hashtags=chain2,quiz=chain3)

response=chain.invoke({"text":article})
for key,value in response.items():
    print(f"{key} : {value} \n")