import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import PGVector
from groq import Groq

# Load environment variables
load_dotenv()

app = FastAPI(title="CloudGuard AI API")

# Initialize Groq Client
groq_api_key = os.environ.get("GROQ_API_KEY")
groq_client = Groq(api_key=groq_api_key)

# Initialize Embeddings and Database Connection
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
DATABASE_URL = os.environ.get("DATABASE_URL")

# Connect to the updated PostgreSQL table
vector_store = PGVector(
    collection_name="cloudguard_rules",
    connection_string=DATABASE_URL,
    embedding_function=embeddings,
)

# Set up the retriever to fetch the top 4 most relevant rules
retriever = vector_store.as_retriever(search_kwargs={"k": 8})

# Data models for the API request/response
class AuditRequest(BaseModel):
    code_snippet: str

class AuditResponse(BaseModel):
    analysis: str
    source: str

@app.post("/audit", response_model=AuditResponse)
async def audit_code(request: AuditRequest):
    try:
        # 1. RETRIEVAL STEP: Fetch top 4 rules
        docs = retriever.invoke(request.code_snippet)
        
        # 2. CONTEXT PREPARATION: Combine all retrieved rules into a single string
        if docs:
            context = "\n".join([f"- {doc.metadata.get('source')}: {doc.page_content}" for doc in docs])
            # Create a clean, comma-separated list of the unique sources for the UI
            source = ", ".join(list(set([doc.metadata.get('source', 'Unknown') for doc in docs])))
        else:
            context = "No specific rules found."
            source = "N/A"

        # 3. GENERATION STEP: Build the prompt and call Groq
        system_prompt = f"""You are an expert Cloud Security Engineer. 
                Analyze the provided infrastructure-as-code or build file for vulnerabilities.
                
                CRITICAL RULES TO ENFORCE (Check the code against ALL of these):
                {context}
                
                Provide a brief risk summary, a security score out of 100, and actionable fixes.
                
                FORMATTING RULES:
                - Keep the response concise and formatted in Markdown.
                - When providing fixed code, you MUST use properly formatted Markdown code blocks.
                - Ensure every Dockerfile or Terraform instruction is on its own line with proper spacing."""
    

        chat_completion = groq_client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Audit this code:\n\n{request.code_snippet}"}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.2,
        )

        analysis_result = chat_completion.choices[0].message.content

        return AuditResponse(analysis=analysis_result, source=source)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
