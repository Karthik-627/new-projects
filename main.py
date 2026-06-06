from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
import os


load_dotenv(dotenv_path=".env", override=True)


api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment")

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]
    

llm = ChatOpenAI(model="gpt-4o-mini", api_key=api_key)
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_template(
    """
    You are a research assistant. Answer the following research query and provide a structured response.
    Format your response as JSON matching this structure:
    {{
        "topic": "the research topic",
        "summary": "a brief summary of findings",
        "sources": ["list", "of", "sources"],
        "tools_used": ["search", "wikipedia"]
    }}
    
    Query: {query}
    """
)


chain = prompt | llm | parser

query = input("What can i help you research? ")
try:
    structured_response = chain.invoke({"query": query})
    print("\n=== Research Response ===")
    print(structured_response)
except Exception as e:
    print("Error processing query:", e)