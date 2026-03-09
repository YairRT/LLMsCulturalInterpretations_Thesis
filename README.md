# AI-Assisted Culturally-Aware Data Annotation Workflow

This project implements an AI-assisted annotation system designed to help data annotators accurately label culturally and contextually nuanced text, with the goal of reducing bias propagation and stereotype reinforcement affecting marginalized communities.

## What the system does

Annotating social media content from specific cultural communities is challenging when the annotator does not share that cultural background. Slang, emojis, and implicit references can be easily misread, leading to mislabeled data and biased downstream models. This system bridges that gap by using an LLM to generate cultural and contextual cues for each text input, surfacing them to the annotator before they make a labeling decision.

The core annotation task is **sentiment classification** of social media posts (Twitter/X) into three labels: `Loss`, `Aggression (violence)`, and `Other`.

## How it works

1. A text input is pre-processed by an LLM, which generates cultural and contextual cues relevant to the post (e.g., meaning of specific phrases, slang, or emoji in the community context)
2. The annotator reviews the post and the AI-generated cues through a GUI
3. If the model's confidence exceeds a threshold, it also surfaces a suggested label, advisory only
4. The annotator submits their final label; any disagreement with the AI suggestion is logged for analysis

## Key design principles

- The AI **assists** annotators. It does not replace human judgment
- Culturally-aware prompting is the primary innovation driving LLM performance in nuanced scenarios
- All annotator-AI disagreements are captured for future iteration
- Data handling follows KTH ethics guidelines, with anonymization and restricted access applied

## Evaluation

System performance is measured using F1 score / accuracy. Results with culturally-aware prompting are compared against a raw LLM baseline (same model, no prompting modifications) to quantify the benefit of the approach.

For full system details, see [`docs/system_overview.md`](docs/system_overview.md).

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI + Uvicorn |
| Database | SQLite + SQLAlchemy |
| AI Model | Claude (Anthropic SDK); Gemini as fallback; optional open-source via HuggingFace |
| Data / Evaluation | pandas, scikit-learn |
| Language | Python 3.11 |

For full explanation and dependency details, see [`docs/tech_stack.md`](docs/tech_stack.md).

## Project Structure

```
├── app/                    # FastAPI backend
│   ├── main.py             # App entry point
│   ├── config.py           # Settings, API keys, thresholds
│   ├── routes/             # HTTP endpoints (posts, annotations)
│   ├── models/             # ORM table definitions, Pydantic schemas, DB session
│   └── llm/                # Prompt templates, Anthropic SDK client, pipeline
├── frontend/
│   └── app.py              # Streamlit annotation GUI
├── data/
│   ├── raw/                # Original dataset (gitignored)
│   └── processed/          # Cleaned/filtered CSVs
├── evaluation/
│   |── metrics.py          # F1, accuracy, confusion matrix
│   └── baseline.py         # Raw LLM baseline runner
├── docs/                   # Project documentation
├── annotation.db           # SQLite database (gitignored)
├── requirements.txt
├── .env                    # API keys (gitignored)
└── README.md
```

---

