from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser

from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate

from langserve import add_routes
import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key
    )
prompt = "Translate {statement} into {language} "
template = PromptTemplate(
    input_variables=["statement", 'language'],
    template= prompt,
)


parser = StrOutputParser()

chain = template | model | parser


app = FastAPI(
    title = "Langchain server simple application",
    
    version = "1.0",
    description="A simple Langchain server application using FastAPI",
    )


add_routes(app, chain, path= '/chain')

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)