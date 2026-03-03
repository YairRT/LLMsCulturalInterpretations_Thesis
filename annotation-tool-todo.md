# AI-Assisted Data Annotation Tool — MVP Task List

> **Legend:** 🔴 MVP-critical &nbsp;|&nbsp; 🔵 Nice-to-have &nbsp;|&nbsp; `→ requires:` task dependencies

---

## Phase 1 — Project Setup & Scoping

- [ ] 🔴 **1.1 Define annotation task type** — Decide on a single annotation type to support (e.g., text classification, NER, bounding box) to bound the MVP scope.
- [ ] 🔴 **1.2 Write a one-page requirements spec** — Document the target users, annotation workflow, AI assistance model, and success criteria for the MVP. `→ requires: 1.1`
- [ ] 🔴 **1.3 Choose tech stack** — Select frontend framework (e.g., React), backend (e.g., FastAPI/Flask), database (e.g., SQLite/Postgres), and AI model source (e.g., HuggingFace, OpenAI API). `→ requires: 1.2`
- [ ] 🔴 **1.4 Initialize repository and project structure** — Create a Git repo with separate folders for frontend, backend, data, models, and docs. `→ requires: 1.3`
- [ ] 🔴 **1.5 Set up virtual environments and dependency files** — Create `requirements.txt` / `package.json` and confirm all base dependencies install cleanly. `→ requires: 1.4`

---

## Phase 2 — Dataset Search & Acquisition

- [ ] 🔴 **2.1 Identify candidate datasets** — Search HuggingFace Datasets, Kaggle, and domain-specific repositories for datasets relevant to the chosen annotation task. `→ requires: 1.1`
- [ ] 🔴 **2.2 Evaluate dataset licenses and suitability** — Check each candidate's license (CC-BY, MIT, etc.) and confirm it is usable in a research publication. `→ requires: 2.1`
- [ ] 🔴 **2.3 Download and locally store the selected dataset** — Download the chosen dataset and organize it under `/data/raw/` with a README describing provenance. `→ requires: 2.2`
- [ ] 🔵 **2.4 Collect a small custom dataset supplement** — If the public dataset lacks domain coverage, scrape or manually collect 50–200 additional samples. `→ requires: 2.3`

---

## Phase 3 — Dataset Revision & Cleaning

- [ ] 🔴 **3.1 Run exploratory data analysis (EDA)** — Profile the dataset for size, class balance, missing values, and outliers using `pandas-profiling` or a custom script. `→ requires: 2.3`
- [ ] 🔴 **3.2 Remove duplicates and malformed records** — Write a cleaning script that drops exact/near-duplicate rows and records with null or corrupt label fields. `→ requires: 3.1`
- [ ] 🔴 **3.3 Normalize text or media format** — Standardize encoding (UTF-8), whitespace, and tokenization (or image resolution/format) across all samples. `→ requires: 3.2`
- [ ] 🔴 **3.4 Create a train/validation/test split** — Stratify-split the cleaned dataset (e.g., 70/15/15) and save each split to `/data/processed/`. `→ requires: 3.3`
- [ ] 🔵 **3.5 Audit and correct existing label noise** — Use `cleanlab` or manual review to identify and fix mislabeled samples in the training split. `→ requires: 3.4`
- [ ] 🔴 **3.6 Version the cleaned dataset** — Commit data manifests and checksums (not raw files) to Git or DVC so the dataset version is reproducible. `→ requires: 3.4`

---

## Phase 4 — Backend & Data Model

- [ ] 🔴 **4.1 Design the database schema** — Define tables/collections for datasets, samples, annotations, users, and AI suggestions with all foreign key relationships. `→ requires: 1.3, 3.4`
- [ ] 🔴 **4.2 Initialize database and ORM models** — Set up SQLAlchemy (or equivalent) models matching the schema and run initial migrations. `→ requires: 4.1`
- [ ] 🔴 **4.3 Build data ingestion endpoint** — Create a `POST /upload` API route that accepts CSV/JSON files, validates structure, and inserts samples into the database. `→ requires: 4.2`
- [ ] 🔴 **4.4 Build annotation CRUD endpoints** — Implement `GET /samples/:id`, `POST /annotations`, `PATCH /annotations/:id`, `DELETE /annotations/:id` routes. `→ requires: 4.2`
- [ ] 🔴 **4.5 Build annotation export endpoint** — Create a `GET /export` route that returns all completed annotations in JSON-Lines or CSV format. `→ requires: 4.4`
- [ ] 🔵 **4.6 Add user authentication** — Implement JWT-based login so multiple annotators can be tracked independently. `→ requires: 4.2`

---

## Phase 5 — AI Model Integration

- [ ] 🔴 **5.1 Select and load a pre-trained model** — Choose a suitable pre-trained model (e.g., BERT for classification, GPT-4o-mini via API) and confirm it loads without error. `→ requires: 1.3, 3.4`
- [ ] 🔴 **5.2 Write model inference wrapper** — Create a `predict(sample)` function that returns a label and a confidence score for a single input sample. `→ requires: 5.1`
- [ ] 🔴 **5.3 Build AI suggestion API endpoint** — Create a `POST /suggest` route that calls the inference wrapper and returns the top prediction(s) to the frontend. `→ requires: 5.2, 4.2`
- [ ] 🔴 **5.4 Implement confidence-based pre-labeling logic** — Auto-populate annotation fields with AI suggestions only when confidence exceeds a configurable threshold (e.g., 0.85). `→ requires: 5.3`
- [ ] 🔵 **5.5 Fine-tune model on accepted annotations** — Write a training loop that periodically fine-tunes the base model on human-accepted annotations to improve suggestions over time. `→ requires: 5.4, 4.4`
- [ ] 🔵 **5.6 Implement active learning sample selection** — Add a route that returns the next batch of samples ranked by uncertainty (entropy or margin sampling) for prioritized annotation. `→ requires: 5.2`

---

## Phase 6 — User Interface

- [ ] 🔴 **6.1 Design UI wireframes** — Sketch low-fidelity wireframes for the main annotator view, dataset upload screen, and annotation export screen. `→ requires: 1.2`
- [ ] 🔴 **6.2 Build dataset upload screen** — Create a file-upload form that posts to `/upload` and displays a success/error state with row count. `→ requires: 6.1, 4.3`
- [ ] 🔴 **6.3 Build main annotation view** — Implement the core annotator screen showing one sample at a time with the AI suggestion pre-filled and editable label controls. `→ requires: 6.1, 5.3, 4.4`
- [ ] 🔴 **6.4 Implement accept / reject / edit workflow** — Add buttons for "Accept AI label", "Edit label", and "Skip" that save the result to the backend on each action. `→ requires: 6.3`
- [ ] 🔴 **6.5 Add progress tracker component** — Display a progress bar and count (e.g., "42 / 500 annotated") that updates in real time as annotations are submitted. `→ requires: 6.3`
- [ ] 🔴 **6.6 Build export/download button** — Add a button that triggers `GET /export` and downloads the annotation file to the user's machine. `→ requires: 6.3, 4.5`
- [ ] 🔵 **6.7 Add keyboard shortcuts for annotation actions** — Map common actions (accept, skip, next) to keyboard keys to speed up the annotation workflow. `→ requires: 6.4`
- [ ] 🔵 **6.8 Build annotation history / review panel** — Add a sidebar or separate view listing past annotations with the ability to edit or delete them. `→ requires: 6.4`

---

## Phase 7 — Integration & Testing

- [ ] 🔴 **7.1 Write unit tests for backend endpoints** — Use `pytest` to test each API route with valid and invalid inputs, covering status codes and response schemas. `→ requires: 4.3, 4.4, 4.5, 5.3`
- [ ] 🔴 **7.2 Write unit tests for inference wrapper** — Test `predict()` with known inputs to verify label format, confidence range, and error handling. `→ requires: 5.2`
- [ ] 🔴 **7.3 Perform end-to-end manual test of full workflow** — Manually upload a dataset, annotate 20 samples using the UI, export, and verify the output file is correct. `→ requires: 6.6`
- [ ] 🔵 **7.4 Load-test the AI suggestion endpoint** — Use `locust` or `ab` to simulate concurrent annotation requests and identify latency bottlenecks above 10 RPS. `→ requires: 5.3`

---

## Phase 8 — Evaluation

- [ ] 🔴 **8.1 Measure AI suggestion accuracy on test split** — Run the inference wrapper on the held-out test split and compute precision, recall, F1, and accuracy. `→ requires: 5.2, 3.4`
- [ ] 🔴 **8.2 Measure human annotation acceptance rate** — Calculate what percentage of AI suggestions were accepted vs. edited vs. rejected in a pilot annotation session. `→ requires: 7.3`
- [ ] 🔴 **8.3 Measure annotation throughput (time-per-sample)** — Time annotators on a 50-sample batch with and without AI assistance and compute average time per sample. `→ requires: 7.3`
- [ ] 🔵 **8.4 Measure inter-annotator agreement (IAA)** — Have two annotators label the same 50 samples and compute Cohen's Kappa or Krippendorff's Alpha. `→ requires: 7.3`
- [ ] 🔵 **8.5 Run ablation: AI-assisted vs. manual-only** — Compare annotation quality (F1 on gold labels) and speed between the AI-assisted and a manual baseline condition. `→ requires: 8.1, 8.3`

---

## Phase 9 — Documentation & Packaging

- [ ] 🔴 **9.1 Write a README with setup and usage instructions** — Document environment setup, how to run the backend and frontend, and how to upload/annotate/export data. `→ requires: 7.3`
- [ ] 🔴 **9.2 Write inline code comments and docstrings** — Add docstrings to all public functions and classes, especially in the model inference and API modules. `→ requires: 7.1`
- [ ] 🔵 **9.3 Create a short demo video or GIF** — Record a 1–2 min screencast showing the upload → annotate → export workflow for use in the paper or repo. `→ requires: 7.3`
- [ ] 🔵 **9.4 Write a LIMITATIONS.md file** — Document known limitations (e.g., single annotation type, no auth, no active learning) clearly for research transparency. `→ requires: 9.1`
- [ ] 🔵 **9.5 Publish repo and tag v0.1.0 release** — Push the final MVP code to a public GitHub repo, tag a release, and link it in the paper. `→ requires: 9.1, 9.2`

---

## Summary

| | Count |
|---|---|
| Total tasks | 46 |
| 🔴 MVP-critical | 28 |
| 🔵 Nice-to-have | 18 |
| Phases | 9 |

**Lean critical path:** 1 → 2 → 3 → 4 → 5.1–5.4 → 6.1–6.6 → 7.3 → 8.1–8.3 → 9.1
