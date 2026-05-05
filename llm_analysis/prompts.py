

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


    example_block = '''
    --- EXAMPLES ---
    Example 1:
    Tweet: "if yu get caught jus never snitch 🤐One Day Yu Coming Home 💯"
    Label: other
    Reason: This person is saying that if you were to get caught doing an unlawful crime, there is no point in telling on
    the next man because eventually you will be released from jail (and face the repercussions of having
    told). This person is speaking from prior knowledge which is why he uses the emoji 💯.

    Example 2:
    Tweet: "Anybody could get 👏 n dis 💩 🙅‍♀️ lackin period 🔫 💯"
    Label: aggression
    Reason: After domain-expert-informed translation, the tweet warns that anyone can be shot
    in gang life and instructs others not to be caught unarmed and unprepared, constituting a
    threat referencing gun violence.

    Example 3:
    Tweet: "aint kill yo mans & ion kno ya homie"
    Label: other
    Reason: Despite appearing to reference violence, domain experts identified these as lyrics
    from a Chicago rapper (Lil Durk), meaning the post contains no original aggression or loss expression.

    Example 4:
    Tweet: "Jay Smokin thinkin bout DMoney 😔🙏💉"
    Label: loss
    Reason: The domain expert explained this tweet simultaneously references the alleged killing
    of a rival (coded as marijuana use) and expresses grief over a killed friend (DMoney) killed.
    --- END EXAMPLES ---
    '''
    

    task_instruction = '''--- TASK ---
    You will receive a single tweet. Analyze it and return a structured JSON 
    response with exactly the fields defined below. Do not include any text outside 
    the JSON object.'''

    @staticmethod
    def additional_context(context: str) -> str:
        return f'''--- ADDITIONAL CONTEXT ---
    The human annotator provided the following context about this tweet:
    {context}
    --- END ADDITIONAL CONTEXT ---'''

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

    '''cultural_system_prompt_version_0 = Prompting_Sections.baseline_role + '\n' + \
        Prompting_Sections.task_instruction + '\n' + \
        Prompting_Sections.output_format'''

    '''cultural_system_prompt_version_0 = Prompting_Sections.cultural_role + '\n' + \
        Prompting_Sections.cultural_grounding + '\n' + \
        Prompting_Sections.task_instruction + '\n' + \
        Prompting_Sections.output_format'''
    
    cultural_system_prompt_version_0 = Prompting_Sections.cultural_role + '\n' + \
        Prompting_Sections.cultural_grounding + '\n' + \
        Prompting_Sections.example_block + '\n' + \
        Prompting_Sections.task_instruction + '\n' + \
        Prompting_Sections.output_format

    @staticmethod
    def with_context(context: str) -> str:
        return Prompts.cultural_system_prompt_version_0 + '\n' + \
            Prompting_Sections.additional_context(context)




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
