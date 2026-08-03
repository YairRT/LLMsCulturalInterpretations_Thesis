import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
from datetime import datetime, timezone
import streamlit as st
from app.db import get_session
from app.models.sample import Sample
from app.models.ai_analysis import AIAnalysis
from app.models.annotation import Annotation
from llm_analysis.client import LLMClient, ChatGPTClient
from llm_analysis.parser import LLMOutputParser, ChatGPTParser

LABELS = ["aggression", "loss", "other"]
MODEL_DISPLAY = {
    "Claude_Haiku_4.5": "Claude Haiku 4.5",
    "ChatGPT_5.4_mini": "ChatGPT 5.4 mini",
}

tweets_to_annotate = 50
VERSION = "1.0"

# ── DB ────────────────────────────────────────────────────────────────────────

@st.cache_resource
def get_db():
    return get_session()


def get_sample_at(session, index):
    return (
        session.query(Sample)
        .join(Sample.ai_analysis)
        .distinct()
        .order_by(Sample.id)
        .offset(index)
        .limit(1)
        .first()
    )


def get_sample_models(session, sample_id):
    return [
        r[0] for r in
        session.query(AIAnalysis.model_name)
        .filter(AIAnalysis.sample_id == sample_id)
        .distinct()
        .all()
    ]


def get_analysis(session, sample_id, model_name):
    return (
        session.query(AIAnalysis)
        .filter(AIAnalysis.sample_id == sample_id, AIAnalysis.model_name == model_name)
        .first()
    )


def get_total(session):
    count = session.query(Sample).join(Sample.ai_analysis).distinct().count()
    return min(tweets_to_annotate, count)


def save_annotation(session, sample, analysis, annotation_label, is_useful):
    existing = (
        session.query(Annotation)
        .filter(
            Annotation.sample_id == sample.id,
            Annotation.ai_analysis_id == analysis.id,
        )
        .first()
    )
    if existing:
        existing.annotation_label = annotation_label
        existing.ai_label = analysis.suggested_label
        existing.is_disagreement = (annotation_label != analysis.suggested_label)
        existing.is_useful = is_useful
        existing.timestamp = datetime.now(timezone.utc)
        existing.version = VERSION
    else:
        session.add(Annotation(
            sample_id=sample.id,
            ai_analysis_id=analysis.id,
            annotation_label=annotation_label,
            ai_label=analysis.suggested_label,
            is_disagreement=(annotation_label != analysis.suggested_label),
            is_useful=is_useful,
            version=VERSION,
        ))
    session.commit()


def reanalyze_with_context(session, sample, analysis, context):
    if analysis.model_name == "Claude_Haiku_4.5":
        client = LLMClient()
        raw = client.analyze_post_additional_context(sample.tweet_text, context)
        parsed = LLMOutputParser(raw)
    else:
        client = ChatGPTClient()
        raw = client.analyze_post_additional_context(sample.tweet_text, context)
        parsed = ChatGPTParser(raw)

    analysis.summary = parsed.summary
    analysis.linguistic_cues = json.dumps(parsed.linguistic_cues)
    analysis.emotional_signals = json.dumps(parsed.emotional_signal)
    analysis.ambiguity_note = parsed.ambiguity_note
    analysis.suggested_label = parsed.label_suggestion
    analysis.confidence_score = parsed.confidence_score
    analysis.raw_response = raw
    analysis.confidence_explanation = parsed.confidence_explanation
    session.commit()


def render_linguistic_cues(cues_json: str):
    try:
        cues = json.loads(cues_json)
    except (json.JSONDecodeError, TypeError):
        st.write(cues_json)
        return
    for cue in cues:
        marker = cue.get("marker", "")
        cue_type = cue.get("type", "").replace("_", " ").title()
        interpretation = cue.get("interpretation", "")
        with st.container(border=True):
            col_marker, col_type = st.columns([1, 2])
            col_marker.markdown(f"**`{marker}`**")
            col_type.caption(f"*{cue_type}*")
            st.write(interpretation)


# ── UI ────────────────────────────────────────────────────────────────────────

st.set_page_config(page_title="Tweet Annotation", layout="wide")
st.title("Tweet Annotation Workflow")

session = get_db()

if "current_index" not in st.session_state:
    st.session_state.current_index = 0
if "history" not in st.session_state:
    st.session_state.history = []

total = get_total(session)
done = st.session_state.current_index
st.progress(
    done / total if total else 0,
    text=f"{done} / {total} annotated — {total - done} remaining",
)
st.divider()

if st.session_state.current_index >= total:
    st.success("All tweets have been annotated!")
    st.stop()

sample = get_sample_at(session, st.session_state.current_index)
assert sample is not None

# Model dropdown: only models that actually analyzed this sample
available_models = get_sample_models(session, sample.id)
selected_model = st.selectbox(
    "AI model",
    available_models,
    format_func=lambda m: MODEL_DISPLAY.get(m, m),
    key="model_selector",
    disabled=len(available_models) == 1,
)

analysis = get_analysis(session, sample.id, selected_model)
assert analysis is not None

col_tweet, col_ai = st.columns(2, gap="large")

with col_tweet:
    st.subheader(f"Sample #{sample.id}")
    st.markdown(f"> {sample.tweet_text}")

with col_ai:
    st.subheader("AI Analysis")
    st.markdown(f"**Summary:** {analysis.summary}")
    st.markdown("**Linguistic cues:**")
    render_linguistic_cues(analysis.linguistic_cues)
    emotional = json.loads(analysis.emotional_signals)
    st.markdown(f"**Emotional signals:** {emotional.get('emoji_interpretation', '')}")
    if analysis.ambiguity_note is not None:
        st.markdown(f"**Ambiguity note:** {analysis.ambiguity_note}")

    score = analysis.confidence_score
    bar_color = "green" if score >= 0.7 else "orange" if score >= 0.4 else "red"
    st.markdown(
        f"**Suggested label:** `{analysis.suggested_label}` &nbsp;|&nbsp; "
        f"**Confidence:** :{bar_color}[{score:.0%}]"
    )
    if analysis.confidence_explanation is not None:
        st.caption(analysis.confidence_explanation)

st.divider()

context = st.text_area(
    "Additional context (optional)",
    placeholder="Write any additional context about this tweet...",
    key="extra_context",
)
if st.button("Send to AI", disabled=not context):
    with st.spinner("Re-analyzing with context…"):
        reanalyze_with_context(session, sample, analysis, context)
    st.rerun()

with st.form("annotation"):
    col_label, col_useful = st.columns(2)
    with col_label:
        annotation_label = st.selectbox("Your label", LABELS)
    with col_useful:
        is_useful = (
            st.radio("Was the AI analysis useful?", ["Yes", "No"], horizontal=True) == "Yes"
        )

    col_back, col_submit = st.columns([1, 3])
    with col_back:
        go_back = st.form_submit_button(
            "← Back",
            use_container_width=True,
            disabled=len(st.session_state.history) == 0,
        )
    with col_submit:
        go_next = st.form_submit_button("Submit & next →", type="primary", use_container_width=True)

    if go_back:
        st.session_state.current_index = st.session_state.history.pop()
        st.rerun()

    if go_next:
        save_annotation(session, sample, analysis, annotation_label, is_useful)
        st.session_state.history.append(st.session_state.current_index)
        st.session_state.current_index += 1
        st.rerun()