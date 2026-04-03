import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import PGVector
from langchain_core.documents import Document

# Load environment variables
load_dotenv()

def ingest_data():
    print("🚀 Initializing Google Embeddings...")
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    
    connection_string = os.environ.get("DATABASE_URL")
    # Updated generic collection name
    collection_name = "cloudguard_rules"

    print("📚 Preparing 100% CIS Docker Coverage & Terraform Rules...")
    rules = [
        # --- TERRAFORM RULES ---
        Document(page_content="AWS S3 buckets must not be publicly readable or writable. Use aws_s3_bucket_public_access_block and set acl to private.", metadata={"source": "CIS AWS Benchmark 2.1.5", "category": "storage", "language": "terraform"}),
        Document(page_content="AWS Security Groups should not allow ingress from 0.0.0.0/0 to port 22 (SSH) or port 3389 (RDP). Limit CIDR blocks to known IP ranges.", metadata={"source": "CIS AWS Benchmark 4.1", "category": "network", "language": "terraform"}),
        Document(page_content="RDS DB instances must have encryption at rest enabled. Ensure 'storage_encrypted = true' is set in the aws_db_instance resource.", metadata={"source": "CIS AWS Benchmark 2.3.1", "category": "database", "language": "terraform"}),
        
        # --- THE 12 CIS DOCKER BENCHMARK RULES (Section 4) ---
        Document(page_content="Ensure a USER for the container has been created. Do not run containers as the root user.", metadata={"source": "CIS Docker 4.1", "language": "dockerfile"}),
        Document(page_content="Ensure that containers use only trusted base images. Do not use the 'latest' tag; pin images to a specific version or SHA256 digest.", metadata={"source": "CIS Docker 4.2", "language": "dockerfile"}),
        Document(page_content="Ensure that unnecessary packages (like curl, wget, netcat) are not installed in the container to reduce attack surface.", metadata={"source": "CIS Docker 4.3", "language": "dockerfile"}),
        Document(page_content="Ensure images are scanned and rebuilt to include security patches. Build workflows must include a vulnerability scanner.", metadata={"source": "CIS Docker 4.4", "language": "dockerfile"}),
        Document(page_content="Ensure Content Trust for Docker is enabled. Set DOCKER_CONTENT_TRUST=1 to enforce image signature verification.", metadata={"source": "CIS Docker 4.5", "language": "dockerfile"}),
        Document(page_content="Ensure that HEALTHCHECK instructions have been added to container images so the Docker daemon can monitor container health.", metadata={"source": "CIS Docker 4.6", "language": "dockerfile"}),
        Document(page_content="Ensure update instructions are not used alone in the Dockerfile. 'apt-get update' must be combined with 'apt-get install' in the same RUN instruction.", metadata={"source": "CIS Docker 4.7", "language": "dockerfile"}),
        Document(page_content="Ensure setuid and setgid permissions are removed in the image binaries to prevent privilege escalation attacks.", metadata={"source": "CIS Docker 4.8", "language": "dockerfile"}),
        Document(page_content="Ensure that COPY is used instead of ADD in Dockerfiles. ADD carries risks of unintended archive extraction and remote URL execution.", metadata={"source": "CIS Docker 4.9", "language": "dockerfile"}),
        Document(page_content="Ensure secrets are not stored in Dockerfiles. Never hardcode passwords, tokens, or API keys in ENV or ARG instructions.", metadata={"source": "CIS Docker 4.10", "language": "dockerfile"}),
        Document(page_content="Ensure only verified packages are installed. Use GPG keys or secure package managers to verify software authenticity before installation.", metadata={"source": "CIS Docker 4.11", "language": "dockerfile"}),
        Document(page_content="Ensure all signed artifacts are validated before uploading to a container registry.", metadata={"source": "CIS Docker 4.12", "language": "dockerfile"})
    ]

    print("💾 Connecting to Postgres and updating vectors...")
    PGVector.from_documents(
        embedding=embeddings,
        documents=rules,
        collection_name=collection_name,
        connection_string=connection_string,
        pre_delete_collection=True # Clears old data on re-run
    )
    print("✅ Successfully ingested all rules into the 'cloudguard_rules' table!")

if __name__ == "__main__":
    ingest_data()
