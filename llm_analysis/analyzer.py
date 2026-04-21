# This notebook will be in charge of
# 1. Run batch processing of a subset of tweets
# 2. Store in into the database

import json
from llm_analysis.client import  LLMClient, ChatGPTClient
from app.db import get_session, add_to_db, erasse_table
from app.models.sample import Sample
from app.models.ai_analysis import AIAnalysis
from llm_analysis.parser import LLMOutputParser
from llm_analysis.parser import ChatGPTParser



# Pass from sample to AIAnalysis

def to_ai_analysis_model(llm_output, sample, version):
    ai_analysis = AIAnalysis(
        sample_id = sample.id,
        summary = llm_output.summary,
        linguistic_cues = json.dumps(llm_output.linguistic_cues),
        emotional_signals = json.dumps(llm_output.emotional_signal),
        ambiguity_note = llm_output.ambiguity_note,
        suggested_label = llm_output.label_suggestion,
        confidence_score = llm_output.confidence_score,
        raw_response = llm_output.llm_raw_output,
        model_name = llm_output.model_name,
        version = version,
        confidence_explanation = llm_output.confidence_explanation
    )

    # Add confidence explanation

    return ai_analysis

# Store into AIAnalysis table
def store_ai_analyses(ai_analyses):
    session = get_session()
    add_to_db(session, ai_analyses)


# Print table
def print_ai_analysis_table():
    session = get_session()
    table = session.query(AIAnalysis).all()
    for row in table:
        print(f'''ID: {row.id}
Sample ID: {row.sample_id}
Summary: {row.summary}
Linguistic Cues: {row.linguistic_cues}
Emotional Signals: {row.emotional_signals}
Ambiguity Note: {row.ambiguity_note}
Suggested Label: {row.suggested_label}
Confidence Score: {row.confidence_score}
Raw Response: {row.raw_response}
Model Name: {row.model_name}
Version: {row.version}
Confidence Explanation: {row.confidence_explanation}''')

def read_samples(session):
    samples = session.query(Sample).all()
    return samples


        

def ai_analysis_pipeline(samples, version, llm_model = 'Claude'):
    if llm_model == 'Claude':
        llm_client = LLMClient()
    elif llm_model == 'ChatGPT':
        llm_client = ChatGPTClient()
    ai_analyses = []
    skipped_samples = {}

    session = get_session()
    existing_keys = get_existing_analysis_keys(session, version, llm_client.model_name)
    session.close()

    for sample in samples:
        if sample.id in existing_keys:
            print(f"Skipping sample {sample.id} — already analysed with {llm_client.model_name} {version}.")
            continue
        llm_output = llm_client.analyze_post(sample.tweet_text)
        if llm_model == 'Claude':
            parsed = LLMOutputParser(llm_output)
        elif llm_model == 'ChatGPT':
            parsed = ChatGPTParser(llm_output)
        if parsed.summary is None:
            print(f"Warning: skipping sample {sample.id} — parser returned no summary.")
            skipped_samples[sample.id] = sample.tweet_text
            
            continue
        ai_analysis = to_ai_analysis_model(parsed, sample, version) # type: ignore

        ai_analyses.append(ai_analysis)
    
    with open(f'{llm_model}_skipped_response.txt', 'w') as f:
        f.write(json.dumps(skipped_samples, indent=2))

    store_ai_analyses(ai_analyses)

def get_all_samples(session):
    samples = session.query(Sample).all()
    return samples

def get_n_samples(session, number):
    samples = session.query(Sample).limit(number).all()
    return samples

def erase_ai_analyses_table(session):
    session.query(AIAnalysis).delete()
    session.commit()


def get_existing_analysis_keys(session, version, model_name):
    rows = session.query(AIAnalysis.sample_id).filter(
        AIAnalysis.version == version,
        AIAnalysis.model_name == model_name,
    ).all()
    return {row.sample_id for row in rows}


# Make sure that the way of reading the LLM output is correct




if __name__ == "__main__":
    version = 'v-1'
    
    # Read table of samples and process it
    session = get_session()
    samples = get_all_samples(session)
    
    print_ai_analysis_table()
    print("The table after adding the AI analyses")

    ai_analysis_pipeline(samples, version, llm_model='Claude')
    ai_analysis_pipeline(samples, version, llm_model='ChatGPT')
    print('----------------------------')
    print('Table after adding the AI analyses')
    print_ai_analysis_table()

    
    
    
    #erasse_table(session, AIAnalysis)
    #print("Erasing the table")

    
    session.close()