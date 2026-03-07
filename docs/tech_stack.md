# Tech Stack

> **Note:** All third-party libraries are managed via `requirements.txt`. This stack was selected for MVP scope and is designed to be incrementally upgradeable toward production-grade deployments.

---

## Overview

The system is an AI-assisted culturally-aware data annotation platform with four main layers: a **frontend annotation GUI**, a **backend API**, a **database**, and an **AI/ML pipeline**. Each technology was chosen to minimize operational overhead while maximizing iteration speed and research flexibility.

---

## Languages and Tools

| Tool | Version | Role |
|---|---|---|
| Python | 3.11 | Primary language across all system layers |
| SQL | — | Database query language |
| Git | — | Version control for code, prompts, and experiment tracking |

- Python 3.11 offers broad ecosystem compatibility with all selected libraries.
- A single language across all layers eliminates context switching and reduces integration friction.
- Git tracks code iterations.

---

## Frontend — Streamlit

**Role:** Renders the annotation interface where users view social media posts, read AI-generated cultural cues, and submit their labels.

- **Python-native:** No context switching. Backend data models and API client code can be imported directly.
- **Fast iteration:** UI components are declared in Python, adding a widget (e.g., confidence display, disagreement flag) takes a few lines.
- **No build overhead:** Runs as a standalone Python process with no bundlers, or dedicated servers.

The Streamlit app communicates with the FastAPI backend via HTTP to fetch posts, retrieve AI-generated cues, and submit annotation decisions.

---

## Backend — FastAPI

**Role:** Orchestrates the annotation workflow; serving text data, triggering LLM calls, applying the prompting pipeline, and persisting results.

- **Async handling:** `async`/`await` support allows slow, network-bound LLM calls to be handled without blocking other requests.
- **Auto-generated API docs:** OpenAPI documentation (`/docs`) is produced automatically from type annotations, useful for system documentation.
- **Type safety:** Pydantic models enforce structured validation at request/response boundaries.
- **Prior developer expertise:** Reduces onboarding friction and allows faster iteration.

FastAPI acts as the central hub between the Streamlit GUI, the LLM API, and the SQLite database, and houses the prompting logic, confidence thresholding, and disagreement logging.

---

## Database — SQLite + SQLAlchemy

**Role:** Stores information about the pre-processing, processing and results of the overall system.

- **Zero setup:** File-based; no server process, credentials, or port management required.
- **Volume fit:** The dataset is in the thousands of posts, well within SQLite's practical performance scenarios.
- **Migration path:** SQLAlchemy's database-agnostic ORM means switching to PostgreSQL requires only a connection string change; Alembic handles schema migrations.
- **Reproducibility:** A self-contained `.db` file can be versioned or archived alongside the codebase for experiment snapshots.

---

## AI Model

**Role:** Generates culturally-grounded contextual cues per post, produces a verbalized confidence assessment, and surfaces an advisory label suggestion to the annotator.

### Primary: Claude (Anthropic Python SDK)

- **Direct API access:** No intermediary frameworks (e.g., LangChain). Direct SDK calls give full control over prompt construction, response parsing, and cost avoiding hidden overhead that complicates prompt debugging.
- **Fallback:** Gemini is designated as a secondary option if API access, pricing, or output quality require a change.

### Optional — Open-Source Models (HuggingFace: Llama, Mistral)

- **Research comparison:** Benchmarks a locally-run model against the commercial baseline.
- **Cost and transparency:** Eliminates per-token costs for large evaluation runs; open weights allow inspection and potential fine-tuning.

The model is invoked by the FastAPI backend during the pre-analysis stage. Each post is processed through the culturally-aware prompt template before being surfaced in the GUI.

---

## Data Handling and Evaluation

**Role:** Loads, filters, and evaluates annotation data; computes performance metrics against ground-truth labels.

| Library | Purpose |
|---|---|
| `pandas` | Dataset loading, filtering, batching, and export |
| `scikit-learn` | Classification metrics: F1, accuracy, confusion matrix |

- Standard tooling with no learning curve or integration risk.
- `scikit-learn` metrics support the core quantitative comparison between our system and the raw LLM baseline.
- Optional inter-annotator agreement metrics (Cohen's Kappa, Krippendorff's Alpha) can be added without architectural changes.

---

## Dependency Management

All dependencies are declared and pinned in `requirements.txt`:

- `streamlit`
- `fastapi`, `uvicorn`
- `sqlalchemy`
- `anthropic`
- `pandas`, `scikit-learn`
- Optional: `transformers`, `torch` (open-source model experiments)
