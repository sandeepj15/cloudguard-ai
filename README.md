# CloudGuard AI: RAG-based Security Auditor

CloudGuard AI is a static analysis tool that utilizes Retrieval-Augmented Generation (RAG) to audit Terraform and Dockerfiles against CIS Benchmarks. The system performs semantic searches against a vector database to retrieve relevant security standards, which are then processed by an LLM to identify vulnerabilities and provide patched code.

## Tech Stack
- **Frontend:** Chainlit (Async Python UI)
- **Backend:** FastAPI
- **Vector Database:** PostgreSQL with pgvector extension
- **LLM:** Groq (Llama-3.3-70b-versatile)
- **Embeddings:** Google Generative AI (gemini-embedding-001)
- **Orchestration:** Docker Compose

## Prerequisites
- Docker and Docker Compose installed.
- Groq API Key.
- Google Gemini API Key.

## Installation and Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/sandeepj15/cloudguard-ai.git](https://github.com/sandeepj15/cloudguard-ai.git)
   cd cloudguard-ai

Configure Environment Variables:
Create a .env file in the root directory with the following variables:

GROQ_API_KEY=your_groq_key
GEMINI_API_KEY=your_gemini_key
POSTGRES_USER=myuser
POSTGRES_PASSWORD=mypassword
POSTGRES_DB=cloudguard_db
DATABASE_URL=postgresql://myuser:mypassword@db:5432/cloudguard_db

Deploy the Stack:
docker-compose up -d --build

Note: The ingestor service automatically seeds the database with the complete set of CIS Benchmark rules before the backend initializes.

Usage
Web UI: Navigate to http://localhost:8001 to submit code snippets for security auditing.

Backend API: Access http://localhost:8000/docs for the FastAPI Swagger documentation and endpoint testing.

System Features
Automated Ingestion: Database seeding is integrated into the container lifecycle via service_completed_successfully dependencies.

Multi-Rule Retrieval: The system is configured for k=8 retrieval to ensure high recall of security violations in complex files.

Direct Remediation: Responses include a risk summary, security score, and fully patched code blocks formatted for immediate use.
