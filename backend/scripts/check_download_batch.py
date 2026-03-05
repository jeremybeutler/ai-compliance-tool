import os
import argparse
from openai import OpenAI

# =====================================================================
# Configuration & Credentials (LOAD FROM ENV ONLY)
# =====================================================================
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

# Initialize the OpenAI Client
client = OpenAI(api_key=OPENAI_API_KEY)


def check_and_download_batch(batch_id: str):
    """Checks the batch status and downloads the output/error files if finished."""
    print(f"[*] Fetching status for Batch ID: {batch_id}")

    try:
        batch_job = client.batches.retrieve(batch_id)
    except Exception as e:
        print(f"[-] Error connecting to OpenAI or invalid Batch ID: {e}")
        return

    status = batch_job.status
    print(f"[*] Current status: '{status}'")

    if status == "completed":
        print("[+] Batch is complete! Downloading results...")
        output_filename = f"results_{batch_id}.jsonl"

        result_file_id = batch_job.output_file_id
        file_response = client.files.content(result_file_id)

        # `.content` returns bytes in OpenAI (not .text like Azure)
        raw_jsonl_content = file_response.read().decode("utf-8")

        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(raw_jsonl_content)

        print(f"[+] SUCCESS! Saved results to {output_filename}")

    elif status == "failed":
        print("[-] Batch job failed.")

        if batch_job.error_file_id:
            print("[*] Downloading error details...")
            error_filename = f"errors_{batch_id}.jsonl"

            error_file_response = client.files.content(batch_job.error_file_id)
            error_content = error_file_response.read().decode("utf-8")

            with open(error_filename, "w", encoding="utf-8") as f:
                f.write(error_content)

            print(f"[-] Saved error details to {error_filename}")
        else:
            print("[-] No specific error file generated.")

    elif status in ["validating", "in_progress", "finalizing"]:
        print(f"[*] Job is still {status}. It can take time. Check back later.")

    else:
        print(f"[*] Job is currently: {status}")


def main():
    parser = argparse.ArgumentParser(description="Check OpenAI Batch Job Status")
    parser.add_argument("batch_id", help="The ID of the batch job (e.g., batch_abc123)")
    args = parser.parse_args()

    check_and_download_batch(args.batch_id)


if __name__ == "__main__":
    main()