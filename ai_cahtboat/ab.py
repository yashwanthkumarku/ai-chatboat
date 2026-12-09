
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

llm = ChatOllama(model="llama3.2:latest")
parser = StrOutputParser()

# Step 1: Generate answer
question = ChatPromptTemplate.from_template(
    "What is {question}? Answer in 2 lines."
)

chain = question | llm | parser

# Step 2: Evaluate answer
answer = ChatPromptTemplate.from_template(
    """Question: {question}
    Answer: {answer}

    Rate the answer from 1 to 10.
    Give a reason in 2 lines."""
)

feed = (
    RunnablePassthrough.assign(answer=chain)
    | answer
    | llm
    | parser
)

# Step 3: Generate 3 examples
ex = ChatPromptTemplate.from_template(
    """Question: {question}
    Answer and evaluation: {answer}

    Provide 3 examples."""
)

feed2 = (
    RunnablePassthrough.assign(answer=feed)
    | ex
    | llm
    | parser
)

print(feed2.invoke({"question": "What is AI"}))
