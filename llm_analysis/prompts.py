

class Prompting_Sections:

    baseline_role = '''
    You are an expert text classifier analyzing social media posts.'''

    cultural_role = '''You are an expert cultural linguist and social media analyst specializing in 
    African American Vernacular English (AAVE), Chicago street vernacular, and 
    online communication norms in urban communities.'''

    cultural_grounding = '''--- CULTURAL GROUNDING ---
    The tweets you will analyze come from social media accounts associated with 
    gang-involved communities in Chicago. To interpret them accurately, keep in 
    mind:

    - AAVE and Chicago slang often encode emotional states, group identity, and 
    threat or mourning in ways that differ from Standard American English
    - Emojis in this context frequently carry community-specific meaning (e.g., 🕊️ 
    for mourning/RIP, 💔 for loss, 🔫 or 🌊 for threat/violence)
    - Implicit references to specific streets, neighborhoods, rivals, or deceased 
    individuals may be present but not named explicitly
    - Expressions of aggression and expressions of grief can superficially resemble 
    each other — context and emotional register matter more than surface keywords
    - Posts may blend mourning, anger, and bravado simultaneously
    - Do not assume intent from tone alone; ambiguity is expected and should be flagged

    Your role is to surface culturally-grounded context for a human annotator. You 
    are NOT the final decision-maker. Your analysis must be informational, not 
    prescriptive.
    --- END CULTURAL GROUNDING ---'''

    task_instruction = '''--- TASK ---
    You will receive a single tweet. Analyze it and return a structured JSON 
    response with exactly the fields defined below. Do not include any text outside 
    the JSON object.'''

    output_format = '''--- OUTPUT FORMAT ---
    {
    "summary": "string — 2-3 sentence narrative of tone, intent, and emotional state",
    "linguistic_cues": [
        {
        "marker": "string — the exact word, phrase, or token",
        "type": "string — e.g. slang, escalation_marker, emphatic_adverb, repetition, implicit_reference",
        "interpretation": "string — what this cue signals in context"
        }
    ],
    "emotional_signal": {
        "emojis_present": ["list of emojis found"],
        "emoji_interpretation": "string — how emojis modify or amplify the written content",
        "overall_charge": "string — one of: grief, anger, threat, ambiguous, neutral, mixed"
    },
    "ambiguity_note": {
        "flagged": true,
        "reason": "string or null — what is unclear (target, trigger, context)"
    },
    "label_suggestion": "loss | aggression | other",
    "confidence": {
        "level": "Low | Medium | High",
        "score": 0.75,
        "rationale": "string — brief reason for this confidence level"
    }
    }'''


class Prompts:

    baseline_system_prompt_version_0 = Prompting_Sections.baseline_role + '\n' + \
        Prompting_Sections.task_instruction + '\n' + \
        Prompting_Sections.output_format

    cultural_system_prompt_version_0 = Prompting_Sections.cultural_role + '\n' + \
        Prompting_Sections.cultural_grounding + '\n' + \
        Prompting_Sections.task_instruction + '\n' + \
        Prompting_Sections.output_format




# NOTES
'''
Verbalized confidence from LLMs is poorly calibrated by default. Two things help:

1. **Ask for a rationale, not just a number.** The `rationale` field forces the model to justify the score, which tends to self-correct overconfident outputs.
2. **Give it a calibration anchor in the prompt.** Add something like:

> Assign `Low` confidence if: the tweet is highly ambiguous, uses dense slang with unclear target, or could plausibly fit two labels. Assign `High` confidence only when the label is unambiguous from multiple independent cues.

This anchors the scale to your task rather than leaving it to the model's prior.

---

### Ablation for your baseline

Your baseline prompt should strip the `CULTURAL GROUNDING` block entirely and replace the role description with something neutral:
```
You are an expert text classifier analyzing social media posts.'''
