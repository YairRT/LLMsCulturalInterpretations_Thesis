# AI-Assisted Data Annotation Tool — MVP Task List

> **Legend:** 🔴 MVP-critical &nbsp;|&nbsp; 🔵 Nice-to-have &nbsp;|&nbsp; `→ requires:` task dependencies

---

## Phase 1 — Project Setup & Scoping

- [ ] 🔴 **1.1 Define annotation task type** — Decide on a single annotation type to support (e.g., text classification, NER, bounding box).
- [ ] 🔴 **1.2 Write a one-page requirements spec** — Document the target users, annotation workflow, AI assistance model, and success criteria for the MVP. `→ requires: 1.1`
- [ ] 🔴 **1.3 Choose tech stack** — Select frontend framework (e.g., React), backend (e.g., FastAPI/Flask), database (e.g., SQLite/Postgres), and AI model source (e.g., OpenAI API, Anthropic API). `→ requires: 1.2`
- [ ] 🔴 **1.4 Initialize repository and project structure** — Create a Git repo with separate folders for frontend, backend, data, models, and docs. `→ requires: 1.3`
- [ ] 🔴 **1.5 Set up virtual environments and dependency files** — Create `requirements.txt` / `package.json` and confirm all base dependencies install cleanly. `→ requires: 1.4`

---

## Phase 2 — Dataset Search & Acquisition

- [ ] 🔴 **2.1 Identify candidate datasets** — Search HuggingFace Datasets, Kaggle, and domain-specific repositories for datasets relevant to the chosen annotation task. `→ requires: 1.1`
- [ ] 🔴 **2.2 Evaluate dataset licenses and suitability** — Check each candidate's license (CC-BY, MIT, etc.) and confirm it is usable in a research publication. `→ requires: 2.1`
- [ ] 🔴 **2.3 Download and locally store the selected dataset** — Download the chosen dataset and organize it under `/data/raw/` with a README describing provenance. `→ requires: 2.2`
- [ ] 🔵 **2.4 Collect a small custom dataset supplement** — If the public dataset lacks domain coverage, look for alternatives that can fill this gap. `→ requires: 2.3`

---

## Phase 3 — Dataset Revision & Cleaning

- [ ] 🔴 **3.1 Run exploratory data analysis (EDA)** — Profile the dataset for size, class balance, missing values, and outliers using `pandas-profiling` or a custom script. `→ requires: 2.3`
- [ ] 🔴 **3.2 Remove duplicates and malformed records** — Write a cleaning script that drops exact/near-duplicate rows and records with null or corrupt label fields. `→ requires: 3.1`
- [ ] 🔴 **3.3 Normalize text or media format** — Standardize encoding (UTF-8), whitespace, and tokenization across all samples. `→ requires: 3.2`
- [ ] 🔴 **3.4 Create a train/validation/test split** — Stratify-split the cleaned dataset (e.g., 70/15/15) and save each split to `/data/processed/`. `→ requires: 3.3`
- [ ] 🔵 **3.5 Audit and correct existing label noise** — Use `cleanlab` or manual review to identify and fix mislabeled samples in the training split. `→ requires: 3.4`
- [ ] 🔴 **3.6 Version the cleaned dataset** — Commit data manifests and checksums (not raw files) to Git or DVC so the dataset version is reproducible. `→ requires: 3.4`

---

## Phase 4 — AI Model Prototyping & Prompt Engineering

> **Gate:** The backend is not started until this phase confirms the model produces usable output.

- [ ] 🔴 **4.1 Select model and design prompt strategy** — Choose an API-based LLM (e.g., GPT-4o-mini, Claude Haiku) and draft an initial system + user prompt template for the annotation task. `→ requires: 1.3, 3.4`
- [ ] 🔴 **4.2 Write a standalone inference script** — Implement a `predict(sample)` function that sends a prompt to the model API and parses the returned label and confidence. Run it against 20–30 samples from the validation split. `→ requires: 4.1`
- [ ] 🔴 **4.3 Evaluate prompt output quality** — Compute precision, recall, and F1 of the raw prompt output against gold labels on the validation split. Record results in `/docs/prompt-eval.md`. `→ requires: 4.2, 3.4`
- [ ] 🔴 **4.4 Iterate and lock the prompt** — Refine the prompt (instructions, examples, output format) until accuracy meets the acceptance threshold defined in the spec. Commit the final prompt template. `→ requires: 4.3, 1.2`
- [ ] 🔵 **4.5 Test prompt robustness on edge cases** — Run the locked prompt on outlier and adversarial samples (short text, unusual characters, ambiguous labels) and document failure modes. `→ requires: 4.4`

---

## Phase 5 — Backend & Data Model

> **Starts after Phase 4 gate is passed.**

- [ ] 🔴 **5.1 Design the database schema** — Define tables/collections for datasets, samples, annotations, users, and AI suggestions with all foreign key relationships. `→ requires: 1.3, 3.4`
- [ ] 🔴 **5.2 Initialize database and ORM models** — Set up SQLAlchemy (or equivalent) models matching the schema and run initial migrations. `→ requires: 5.1`
- [ ] 🔴 **5.3 Build data ingestion endpoint** — Create a `POST /upload` API route that accepts CSV/JSON files, validates structure, and inserts samples into the database. `→ requires: 5.2`
- [ ] 🔴 **5.4 Build annotation CRUD endpoints** — Implement `GET /samples/:id`, `POST /annotations`, `PATCH /annotations/:id`, `DELETE /annotations/:id` routes. `→ requires: 5.2`
- [ ] 🔴 **5.5 Build annotation export endpoint** — Create a `GET /export` route that returns all completed annotations in JSON-Lines or CSV format. `→ requires: 5.4`

---

## Phase 6 — AI Model Integration into Backend

- [ ] 🔴 **6.1 Wire the locked prompt into a suggestion endpoint** — Create a `POST /suggest` route that calls the `predict()` wrapper (from 4.2) and returns the top prediction(s) to the frontend. `→ requires: 4.4, 5.2`
- [ ] 🔴 **6.2 Implement confidence-based pre-labeling logic** — Auto-populate annotation fields with AI suggestions only when confidence exceeds a configurable threshold (e.g., 0.85). `→ requires: 6.1`
- [ ] 🔵 **6.3 Implement active learning sample selection** — Add a route that returns the next batch of samples ranked by uncertainty (entropy or margin sampling) for prioritized annotation. `→ requires: 6.1`

---

## Phase 7 — User Interface

- [ ] 🔴 **7.1 Design UI wireframes** — Sketch low-fidelity wireframes for the main annotator view, dataset upload screen, and annotation export screen. `→ requires: 1.2`
- [ ] 🔴 **7.2 Build dataset upload screen** — Create a file-upload form that posts to `/upload` and displays a success/error state with row count. `→ requires: 7.1, 5.3`
- [ ] 🔴 **7.3 Build main annotation view** — Implement the core annotator screen showing one sample at a time with the AI suggestion pre-filled and editable label controls. `→ requires: 7.1, 6.1, 5.4`
- [ ] 🔴 **7.4 Implement accept / reject / edit workflow** — Add buttons for "Accept AI label", "Edit label", and "Skip" that save the result to the backend on each action. `→ requires: 7.3`
- [ ] 🔴 **7.5 Add progress tracker component** — Display a progress bar and count (e.g., "42 / 500 annotated") that updates in real time as annotations are submitted. `→ requires: 7.3`
- [ ] 🔴 **7.6 Build export/download button** — Add a button that triggers `GET /export` and downloads the annotation file to the user's machine. `→ requires: 7.3, 5.5`
- [ ] 🔵 **7.7 Add keyboard shortcuts for annotation actions** — Map common actions (accept, skip, next) to keyboard keys to speed up the annotation workflow. `→ requires: 7.4`
- [ ] 🔵 **7.8 Build annotation history / review panel** — Add a sidebar or separate view listing past annotations with the ability to edit or delete them. `→ requires: 7.4`

---

## Phase 8 — Integration & Testing

- [ ] 🔴 **8.1 Write unit tests for backend endpoints** — Use `pytest` to test each API route with valid and invalid inputs, covering status codes and response schemas. `→ requires: 5.3, 5.4, 5.5, 6.1`
- [ ] 🔴 **8.2 Write unit tests for inference wrapper** — Test `predict()` with known inputs to verify label format, confidence range, and error handling. `→ requires: 4.2`
- [ ] 🔴 **8.3 Perform end-to-end manual test of full workflow** — Manually upload a dataset, annotate 20 samples using the UI, export, and verify the output file is correct. `→ requires: 7.6`
- [ ] 🔵 **8.4 Load-test the AI suggestion endpoint** — Use `locust` or `ab` to simulate concurrent annotation requests and identify latency bottlenecks above 10 RPS. `→ requires: 6.1`

---

## Phase 9 — Evaluation

- [ ] 🔴 **9.1 Measure AI suggestion accuracy on test split** — Run the inference wrapper on the held-out test split and compute precision, recall, F1, and accuracy. `→ requires: 4.2, 3.4`
- [ ] 🔴 **9.2 Measure human annotation acceptance rate** — Calculate what percentage of AI suggestions were accepted vs. edited vs. rejected in a pilot annotation session. `→ requires: 8.3`
- [ ] 🔴 **9.3 Measure annotation throughput (time-per-sample)** — Time annotators on a 50-sample batch with and without AI assistance and compute average time per sample. `→ requires: 8.3`
- [ ] 🔵 **9.4 Measure inter-annotator agreement (IAA)** — Have two annotators label the same 50 samples and compute Cohen's Kappa or Krippendorff's Alpha. `→ requires: 8.3`
- [ ] 🔵 **9.5 Run ablation: AI-assisted vs. manual-only** — Compare annotation quality (F1 on gold labels) and speed between the AI-assisted and a manual baseline condition. `→ requires: 9.1, 9.3`

---

## Phase 10 — Documentation & Packaging

- [ ] 🔴 **10.1 Write a README with setup and usage instructions** — Document environment setup, how to run the backend and frontend, and how to upload/annotate/export data. `→ requires: 8.3`
- [ ] 🔴 **10.2 Write inline code comments and docstrings** — Add docstrings to all public functions and classes, especially in the model inference and API modules. `→ requires: 8.1`
- [ ] 🔵 **10.3 Create a short demo video or GIF** — Record a 1–2 min screencast showing the upload → annotate → export workflow for use in the paper or repo. `→ requires: 8.3`
- [ ] 🔵 **10.4 Write a LIMITATIONS.md file** — Document known limitations (e.g., single annotation type, no auth, no active learning) clearly for research transparency. `→ requires: 10.1`
- [ ] 🔵 **10.5 Publish repo and tag v0.1.0 release** — Push the final MVP code to a public GitHub repo, tag a release, and link it in the paper. `→ requires: 10.1, 10.2`

---

## Summary

| | Count |
|---|---|
| Total tasks | 45 |
| 🔴 MVP-critical | 29 |
| 🔵 Nice-to-have | 16 |
| Phases | 10 |

**Lean critical path:** 1 → 2 → 3 → **4 (prompt gate)** → 5 → 6.1–6.2 → 7.1–7.6 → 8.3 → 9.1–9.3 → 10.1
