import os
import json
import time
import traceback
from uuid import UUID
from sqlalchemy.orm import Session
from openai import OpenAI

# Updated imports to match your project structure
from app.core.database import SessionLocal
from app.models.requirement import Requirement

# =====================================================================
# Configuration (LOAD FROM ENV ONLY)
# =====================================================================
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

MODEL_NAME = "gpt-4o"  # or "gpt-4.1" if preferred

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are an expert Cloud Compliance Architect and Azure Government Cloud Engineer. Your task is to map specific NIST SP 800-171 requirements to the exact Azure Government REST API endpoints that provide technical evidence of compliance.

CRITICAL INSTRUCTIONS:
1. Azure Government Specifics: You MUST use Azure Government endpoint URLs (e.g., `management.usgovcloudapi.net`, `graph.microsoft.us`). Do NOT use standard commercial Azure endpoints.
2. Specificity: Provide the specific REST API endpoint path (e.g., `GET https://management.usgovcloudapi.net/...`).
3. Evidence Justification: Explain exactly what data the endpoint returns and how it proves compliance.
4. Output Format: You must respond ONLY in valid JSON. The root of your response MUST be an object containing an array named "mappings".

Use this JSON schema:
{
  "mappings": [
    {
      "relevant_azure_services": ["String"],
      "api_endpoints": [
        {
          "endpoint_url": "String (HTTP Method + URL)",
          "api_version": "String",
          "data_returned": "String",
          "compliance_justification": "String"
        }
      ]
    }
  ]
}
"""

# ============================================================
# STEP 1: CREATE JSONL FILE FOR BATCH
# ============================================================

def create_jsonl_from_db(db: Session, framework_id: UUID, filename="nist_batch_requests.jsonl"):
    print(f"[*] Querying database for framework ID: {framework_id}")
    
    requirements = db.query(Requirement).filter_by(framework_id=framework_id).all()
    
    if not requirements:
        print("[-] No requirements found for this framework.")
        return None

    print(f"[*] Found {len(requirements)} requirements. Generating {filename}")

    with open(filename, "w", encoding="utf-8") as f:
        for req in requirements:
            desc = req.description or ""
            combined_desc = f"{req.title}. {desc}"

            request = {
                "custom_id": str(req.id),
                "method": "POST",
                "url": "/v1/chat/completions",
                "body": {
                    "model": MODEL_NAME,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {
                            "role": "user",
                            "content": f"Identify the Azure Government API endpoints for the following requirement:\n\nControl {req.control_id}: {combined_desc}"
                        }
                    ],
                    "response_format": {"type": "json_object"},
                    "temperature": 0.1,
                    "max_tokens": 1500
                }
            }

            f.write(json.dumps(request) + "\n")

    return filename


# ============================================================
# STEP 2: SUBMIT BATCH JOB
# ============================================================

def submit_batch_job(batch_file_name: str, max_retries: int = 3):
    print("[*] Uploading file to OpenAI...")

    for attempt in range(1, max_retries + 1):
        try:
            with open(batch_file_name, "rb") as file_stream:
                uploaded_file = client.files.create(
                    file=file_stream,
                    purpose="batch"
                )

            print(f"[+] File uploaded. File ID: {uploaded_file.id}")

            print("[*] Creating batch job...")
            batch_job = client.batches.create(
                input_file_id=uploaded_file.id,
                endpoint="/v1/chat/completions",
                completion_window="24h"
            )

            print("\n==============================================")
            print(f"[+] Batch submitted successfully!")
            print(f"    Batch ID: {batch_job.id}")
            print("==============================================")

            return batch_job

        except Exception as err:
            print(f"[-] Attempt {attempt} failed:")
            traceback.print_exc()

            if attempt < max_retries:
                backoff = 2 ** attempt
                print(f"[*] Retrying in {backoff} seconds...")
                time.sleep(backoff)
            else:
                print("[-] Failed after maximum retries.")
                return None


# ============================================================
# MAIN
# ============================================================

def main():
    target_framework_id = UUID("cc1f0372-31ba-4dd4-b15b-42a754695a6a")
    db = SessionLocal()

    try:
        batch_file_name = create_jsonl_from_db(db, target_framework_id)
        if batch_file_name:
            submit_batch_job(batch_file_name)
    finally:
        db.close()


if __name__ == "__main__":
    main()