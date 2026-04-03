# CloudGuard AI: RAG-based Security Auditor

CloudGuard AI is a static analysis tool that uses Retrieval-Augmented
Generation (RAG) to audit Terraform and Dockerfiles against CIS
Benchmarks. It performs semantic search over a vector database to
retrieve relevant security standards, then uses an LLM to detect
vulnerabilities and generate patched code.

------------------------------------------------------------------------

## Tech Stack

-   **Frontend:** Chainlit (async Python UI)
-   **Backend:** FastAPI
-   **Vector Database:** PostgreSQL with pgvector
-   **LLM:** Groq (Llama-3.3-70b-versatile)
-   **Embeddings:** Google Generative AI (gemini-embedding-001)
-   **Orchestration:** Docker Compose

------------------------------------------------------------------------

## Prerequisites

-   Docker and Docker Compose installed
-   Groq API key
-   Google Gemini API key

------------------------------------------------------------------------

## Installation and Setup

### 1. Clone the Repository

``` bash
git clone https://github.com/sandeepj15/cloudguard-ai.git
cd cloudguard-ai
```

### 2. Configure Environment Variables

Create a `.env` file in the root directory:

``` env
GROQ_API_KEY=your_groq_key
GEMINI_API_KEY=your_gemini_key
POSTGRES_USER=myuser
POSTGRES_PASSWORD=mypassword
POSTGRES_DB=cloudguard_db
DATABASE_URL=postgresql://myuser:mypassword@db:5432/cloudguard_db
```

### 3. Deploy the Stack

``` bash
docker-compose up -d --build
```

**Note:** The ingestor service automatically seeds the database with CIS
Benchmark rules before the backend initializes.

------------------------------------------------------------------------

## Usage

### Web UI

http://localhost:8001

Submit Terraform or Dockerfile snippets for auditing.

### Backend API

http://localhost:8000/docs

------------------------------------------------------------------------

## System Features

-   **Automated Ingestion**\
    Database seeding is handled via container lifecycle using
    `service_completed_successfully` dependencies.

-   **Multi-Rule Retrieval**\
    Uses `k=8` retrieval for higher recall in complex configurations.

-   **Direct Remediation**\
    Outputs include:

    -   Risk summary\
    -   Security score\
    -   Fully patched code blocks ready for use
