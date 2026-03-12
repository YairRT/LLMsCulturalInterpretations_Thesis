# User Journey – AnnotAI Tweet Annotation

## Overview

A human annotator reviews a series of tweets (e.g. 1 of 20) and assigns a label to each one.
An AI model (Claude) pre-processes each tweet and provides analysis and a label suggestion before the annotator makes their decision.

---

## Step-by-step Flow

### 1. Session Start

- **User:** Opens the annotation tool. A new session begins and the first tweet is loaded.
- **AI:** Has already processed the tweet in the background. Analysis, linguistic cues, emotional signals, and a label suggestion are ready to display.

---

### 2. Reading the Tweet

- **User:** Reads the tweet shown in the tweet bar (anonymised author, raw text).
- **AI:** No action at this step — analysis was pre-computed.

---

### 3. Reviewing the AI Analysis (left sidebar)

The AI provides four types of analysis for each tweet:

| Section | Description |
|---|---|
| **Summary** | A short narrative explaining the tone, intent, and emotional state expressed in the tweet. |
| **Linguistic cues** | Tagged markers that highlight specific language patterns (e.g. escalation marker, emphatic adverb, repetition). |
| **Emotional signal** | An interpretation of emoji or emotional charge of the text and how they amplifies or modify the written content. |
| **Ambiguity note** | Flags if the target, trigger, or context of the tweet is unclear and may require additional analysis. |

- **User:** Reads the AI analysis to inform their annotation decision.
- **AI:** Displays the pre-generated analysis in the sidebar.

---

### 4. Reviewing the AI Label Suggestion (right panel)

- **AI:** Proposes a label (e.g. *Aggression*) alongside a confidence score (e.g. 72%) shown as a progress bar.
- **User:** Views the suggested label and confidence level before making their own selection.

---

### 5. Selecting a Label

- **User:** Chooses one label from the available options:
  - The AI-suggested label is pre-selected by default and visually marked with an `AI` badge.
  - The user can accept the suggestion or override it by selecting a different label (e.g. *Loss*, *Other*).
- **AI:** No action at this step — the selected label is recorded.

---

### 6. Providing Feedback on the AI Suggestion

- **User:** Answers the question *"Was the AI suggestion helpful?"* by clicking **Yes** or **No**.
- **AI:** No action at this step — the feedback is logged for later analysis.

---

### 7. Navigating to the Next Tweet

- **User:** Clicks **Next →** to submit the current annotation and move to the next tweet, or **← Previous** to go back and revise a previous annotation.
- **AI:** Loads the pre-computed analysis for the next tweet.

---

### 8. Session End

- **User:** Completes all tweets in the batch (e.g. 20/20) and the session closes.
- **AI:** No action at this step — all annotations and feedback are saved.

---

## Summary Table

| Step | User Action | AI Action |
|---|---|---|
| Session start | Opens the tool | Pre-loads analysis for all tweets |
| Read tweet | Reads tweet text | — |
| Review analysis | Reads summary, cues, signals, ambiguity note | Displays pre-computed analysis |
| Review suggestion | Views suggested label + confidence | Provides label suggestion with confidence score |
| Select label | Selects or overrides the AI label | — |
| Give feedback | Answers helpfulness question (Yes / No) | — |
| Navigate | Clicks Next or Previous | Loads analysis for the next tweet |
| Session end | Finishes batch | — |
