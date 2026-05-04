from dotenv import load_dotenv 
load_dotenv() 

from langchain_openai import ChatOpenAI 

def generate_response(prompt): 
    # Call the LLM with the constructed prompt 

    llm = ChatOpenAI(model="gpt-5-nano")

    response = llm.invoke(prompt)

    return response.content