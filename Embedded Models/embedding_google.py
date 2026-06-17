from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding=GoogleGenerativeAIEmbeddings(
    model='models/gemini-embedding-2'
)

result=embedding.embed_query("Delhi is capital of India")

print(result)