# AI Compliance Review Tool

**An AI-assisted workspace for reviewing security compliance controls.** It loads the
NIST SP 800-171 requirements (the CUI standard behind CMMC), uses an LLM to map each control
to the Azure Government APIs that can supply evidence for it, and gives a human reviewer a
focused screen to record a status and rationale for every requirement.

`Python` · `FastAPI` · `SQLAlchemy` · `Alembic` · `PostgreSQL` · `OpenAI Batch API` · `React 19` · `TypeScript` · `Tailwind`

> **Status:** working prototype. The review workflow and AI mapping pipeline run end to
> end; the in-app chat assistant is a UI stub.

---

## The problem

Preparing for a NIST 800-171 / CMMC assessment means walking through 100+ controls and,
for each one, working out what technical evidence proves it is met. In a cloud
environment that evidence usually lives behind specific management APIs, and finding the
right ones is slow, specialist work.

## What it does

1. **Ingests the framework.** A seed script loads the official NIST SP 800-171 control
   catalogue into a normalized schema of frameworks, requirements and evidence.
2. **Maps controls to evidence with AI.** A batch pipeline sends every requirement to an
   LLM with a strict JSON schema and asks for the Azure Government services and REST
   endpoints (government-cloud hosts only) that return evidence for it, with a
   justification for each. It uses the OpenAI Batch API to keep cost low across the whole
   catalogue.
3. **Keeps a human in the loop.** The React review screen steps through each requirement
   with its AI analysis, linked evidence and overall progress, and records the reviewer's
   decision and rationale through the API. The AI suggests; a person decides.

## What this project demonstrates

- Applying LLMs to a regulated domain with structured output, a tightly scoped prompt and
  an audit trail of human decisions.
- Cost-aware AI pipelines using asynchronous batch jobs instead of per-request calls.
- A clean FastAPI service layout (routers, schemas, models) with Alembic migrations and UUID keys.
- Domain knowledge of NIST 800-171, CMMC and Azure Government.

## Architecture

```
backend/
  app/api/          FastAPI routers: requirements, reviews
  app/models/       SQLAlchemy models: Framework, Requirement, Evidence, Review
  app/schemas/      Pydantic request/response schemas
  alembic/          database migrations
  scripts/          NIST seed script, batch mapping job, batch result downloader
frontend/
  src/pages/        ComplianceReview workflow
  src/components/   RequirementCard, AiAnalysisPanel, EvidenceList, ComplianceProgress, ChatPanel
```

## Run it locally

Requires Python 3.11+, Node 20+ and PostgreSQL.

```sh
cd backend
pip install -r requirements.txt
export DATABASE_URL=postgresql+psycopg2://<user>:<password>@localhost/compliance_db
alembic upgrade head
python scripts/seed_nist_800_171.py
uvicorn app.main:app --reload            # API on :8000

cd ../frontend
npm install && npm run dev               # UI on :5173 (set VITE_API_URL to point at another API)
```

To run the AI mapping job, set `OPENAI_API_KEY` and run `scripts/batch_map_requirements.py`,
then `scripts/check_download_batch.py <batch-id>` to collect the results.

A sample of the pipeline's output (110 control-to-endpoint mappings for NIST SP 800-171)
is in [backend/scripts/data/sample_azure_gov_mappings.jsonl](backend/scripts/data/sample_azure_gov_mappings.jsonl).

## Roadmap

- Wire the chat assistant to the model, grounded in the current requirement and its evidence.
- Call the mapped Azure Government endpoints to collect evidence automatically.
- Export a review package for assessors.

---

Built by **Jeremy Beutler**. Need help with compliance automation or AI-assisted workflows? [Get in touch](https://github.com/jeremybeutler).
