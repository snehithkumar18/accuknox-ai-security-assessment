# AccuKnox — AI Security Engineer (Trainee) Assessment

**Candidate:** Barkam Snehith Kumar  
**Full Write-up (PDF):** [BARKAM_SNEHITH_KUMAR_AccuKnox_Assessment.pdf](./BARKAM_SNEHITH_KUMAR_AccuKnox_Assessment.pdf)

---

## Problem Statement 1 — Coding & Technical Links

All three scripts are in [`problem_1/`](./problem_1/) and use parameterized SQLite queries (`?` placeholders) and schema-level uniqueness constraints.

### 1.1 API Data Retrieval & Storage (`problem_1/books_to_db.py`)
Fetches book records (`title`, `author`, `publication_year`) from the Open Library Search API, stores them in SQLite (`books.db`), and displays them sorted by year.

```bash
python problem_1/books_to_db.py
```

### 1.2 Student Test Scores & Bar Chart (`problem_1/scores_chart.py`)
Fetches student scores from a JSON endpoint, computes the class average (`83.57`), and plots a bar chart with an average reference line:

![Student Test Scores](./problem_1/student_scores.png)

### 1.3 CSV Import to SQLite (`problem_1/csv_to_db.py`)
Reads [`problem_1/users.csv`](./problem_1/users.csv), validates/normalizes emails, skips malformed rows (`Processed 5 valid rows (1 skipped). Total in DB: 5`), and inserts into `users.db` using `INSERT OR IGNORE`.

### 1.4 Most Complex Python Code
- **Link:** [Aiplantagent — `autogen_agents.py`](https://github.com/snehithkumar18/Aiplantagent/blob/main/autogen_agents.py)
- Multi-agent crop disease detection and advisory pipeline combining AutoGen, YOLOv8, MobileNetV2, Groq (Llama 3.3 70B), weather APIs, and multilingual TTS.

### 1.5 Most Complex Database Code
- **Link:** [FenrirDB](https://github.com/snehithkumar18/FenrirDB)
- Stateful document database engine written in C++ from scratch with slotted-page storage, B+ Tree indexing, LRU buffer pool caching, bloom filters, checkpoint/backup recovery, transaction concurrency logs, and ClusterFuzzLite fuzzing targets.

---

## Problem Statement — Assignment 2

### 2.1 Self-Rating
Scale: **A** = can code independently | **B** = can code under supervision | **C** = little or no understanding

| Area | Rating |
| :--- | :---: |
| LLM | **A** |
| Deep Learning | **A** |
| AI | **A** |
| ML | **A** |

### 2.2 Key Architectural Components of an LLM Chatbot

```mermaid
flowchart LR
    UI["Client / UI\n(SSE Streaming)"] --> GW["API Gateway\n(Auth & Rate Limits)"]
    GW --> IG["Input Guardrails\n(Injection & PII Filter)"]
    IG --> ORC["Orchestrator\n(Memory & Routing)"]
    ORC --> RAG["RAG / Retriever\n(Vector DB + RBAC Filter)"]
    ORC --> TOOLS["Tools / MCP\n(APIs & DB Lookups)"]
    RAG --> LLM["LLM Inference\n(API / vLLM + Fallback)"]
    TOOLS --> LLM
    LLM --> OG["Output Guardrails\n(Grounding & Secret Scan)"]
    OG --> AUD["Audit Log\n(Trace & Eval)"]
```

- **API Gateway & Streaming:** Authentication, per-user rate limiting, and SSE token streaming.
- **Input Guardrails:** Screens prompts for direct/indirect prompt injection, jailbreaks, and PII (aligned with OWASP Top 10 for LLMs) before hitting the model or tools.
- **Orchestrator & Memory:** Manages system prompts, conversation history windowing, and routing between direct replies, RAG, and least-privilege tool/MCP calls.
- **RAG / Context Layer:** Embeds queries and retrieves chunks with metadata/RBAC pre-filters to prevent cross-tenant leakage and indirect injection from untrusted documents.
- **LLM Inference Layer:** Calls hosted APIs or self-hosted inference (vLLM/Ollama) with timeout handling and fallbacks.
- **Output Guardrails & Audit Logging:** Checks groundedness, scans for leaked secrets/tokens, and logs prompts, chunk IDs, and routing traces.

### 2.3 Vector Databases & Hypothetical Selection

Vector databases store high-dimensional embeddings alongside structured metadata and use Approximate Nearest Neighbor (ANN) indexes (**HNSW**, **IVF**) for millisecond-scale semantic search, often paired with **hybrid search** (dense + BM25 sparse) and **metadata pre-filtering**.

**Hypothetical Problem:** An internal *Security & Compliance Copilot* for a 5,000-employee SaaS company where engineers and HR/legal staff query SOC2 controls, incident runbooks, and internal policies—requiring strict RBAC isolation, private-network data residency, and exact matching on CVE/policy IDs.

| Criteria | Qdrant (Self-Hosted / Cloud) | Pinecone (Managed) | pgvector (Postgres Extension) |
| :--- | :--- | :--- | :--- |
| **Data Residency** | Private VPC / air-gapped K8s | Managed cloud | Existing private Postgres |
| **RBAC Filtering** | Fast payload indexing + pre-filtering | Namespace & metadata pre-filtering | Good at small scale; slower on large joins |
| **Hybrid Search** | Native dense + sparse vectors | Supported (sparse + dense) | Manual `tsvector` FTS setup |
| **Ops Effort** | Moderate (Docker / K8s) | Zero-ops serverless | Low if Postgres is already managed |

**Choice — Qdrant:** Self-hosting Qdrant inside a private VPC keeps sensitive policy embeddings off third-party servers, payload-indexed pre-filtering enforces `role`/`department` boundaries before vector scoring, and native dense + sparse hybrid search catches exact CVE and policy IDs. *(In my own HR Policy Copilot project, I used **Pinecone** for fast zero-ops serverless setup when strict self-hosting wasn't required.)*

---

## Problem Statement — Assignment 3

- **Project Link:** [Enterprise-HR-Policy-Employee-Support-Agentic-RAG-Copilot](https://github.com/snehithkumar18/Enterprise-HR-Policy-Employee-Support-Agentic-RAG-Copilot)

**Why It Was Hard (3 Lines):**
1. Deciding reliably when private knowledge-base evidence is sufficient versus when to fall back to external web search, without hallucinating policy rules or leaking internal queries externally.
2. Designing a bounded LangGraph state machine with query-rewriting loops and evidence grading that stays deterministic and doesn't spin into infinite retries or high tail latency.
3. Building repeatable automated evaluations (`eval/run_eval.py`) and SQLite audit logging so every routing decision and cited source can be regression-tested in CI rather than eyeballed manually.
