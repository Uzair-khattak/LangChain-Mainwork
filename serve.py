from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os 
from langserve import add_routes
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
model = ChatGroq(model = "llama-3.3-70b-versatile" , groq_api_key = groq_api_key)

# Prompt Templates Techniques 
from langchain_core.prompts import ChatPromptTemplate

system_template = "Translate the following into {languages}:"

prompt_template = ChatPromptTemplate.from_messages(
    [("system" , system_template) ,
     ("user" , "{text}")
     
])

parser = StrOutputParser()

# Lets create a chain 
chain = prompt_template|model|parser

## App Defination 

app = FastAPI(title="Langchain server",
              version ="0.3.3",
              description = "A simple Api Server using Langchain runnable interfaces")

# Ading chain routes 
add_routes(
    app, 
    chain, 
    path= "/chain"
    
)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app , host="127.0.0.1" , port = 8000)