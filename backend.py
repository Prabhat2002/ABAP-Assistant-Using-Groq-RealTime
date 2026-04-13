import os
from langchain_core.prompts import PromptTemplate 
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv
from groq import Groq
from langchain_groq import ChatGroq

##Load Enviornment variable for API Key
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# CLAUD_API_KEY = os.getenv("CLAUD_API_KEY")

##if condition to choose particular llm
if GROQ_API_KEY:
    llm = ChatGroq(api_key=GROQ_API_KEY, temperature=0.7, 
                   model="llama-3.3-70b-versatile")
# elif OPENAI_API_KEY:
#     llm = openai.ChatCompletion(api_key=OPENAI_API_KEY)
# elif CLAUD_API_KEY:
#     llm = Claude(api_key=CLAUD_API_KEY)
else:
    llm = None


def ABAP_QnA(question):
    ##Chain 1: Generate Restaurant Name
    prompt_template_name = PromptTemplate(
        input_variables=["question"],
        template="""What is the answer of this {question} , Only answer question which is related to SAP ABAP?
        if they ask what is IPL don't answer just say I am only ABAP assistant. 
        If they ask about other programming language don't answer just say 
        I am only ABAP assistant.If they ask about SAP modules other than ABAP don't answer just say 
        I am only ABAP assistant. If they ask about ABAP related question then answer 
        them in detail.""",
    )
    chain_1 = prompt_template_name | llm | StrOutputParser()

    response = chain_1.invoke({'question': question})
    return response

if __name__ == "__main__":
    question = "What is ABAP?"
    print(question)