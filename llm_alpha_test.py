'''
To do list:
1) Initialize a new database
2) Run batch processing of a subset of tweets (10)
3) Store in into the database
4) Print the table to verify the entries
5) Run the AI pipeline analysis with version (0.0)
6) Print the table to verify the new entries
'''

from app.db import init_db, get_session, add_to_db, erasse_table
from data.preprocessing import processed_csv_to_sample_db, print_db_contents
from llm_analysis.analyzer import print_ai_analysis_table, get_all_samples, ai_analysis_pipeline, get_n_samples, erase_ai_analyses_table


number_of_samples = None
number_of_ai_analyses = 100
#version = "Baseline 1.5"

# Testting versions:
# Baseline 1.1 - 1.5 - Baseline test 1
# Cult Role 1.1 - 1.5 - Cultural prompt test 1





# SKIP VERSION 2.0
# VERSION 1.0 - CULTURAL PROMPT 0 SHOT EXAMPLES 60% 60%
# VERSION 2.0 - NOT USED
# VERSION 3.0 - BASELINE PROMPT 0 SHOT EXAMPLES 53% 58%
# VERSION 4.0 - CULTURAL PROMPT WITH GROUNDING AND EXAMPLES 57% 55%
# VERSION 5.0 - ANOTHER VERSION OF CULTURAL PROMPT WITH DEFINITION OF LABELS.  61% 60%
# VERSION 6.0 - CoT integration with confidence score and rationale 62% 56% 
# VERSION 7.0 - CoT integration with confidence score and rationale, and more detailed definitions of labels in the prompt 58% 57%
# VERSION 8.0 - NOT USED
# VERSION 9.0 - Another version of the cultural prompt with typo fixes and more detailed definitions and boundaries. 58% 57%

def main():
    # Step 1: Initialize a new database
    session = get_session()
    
    #print('----------------------------')
    #print("Initializing the database...")
    #init_db()
    #print("Database initialized.")

    # Step 2 and 3: Run batch processing of a subset of tweets and store in the database
    #print('----------------------------')
    #print(f"Processing the first {number_of_samples} tweets and storing them in the database...")
    #processed_csv_to_sample_db('data/processed/processed_data.csv', number_of_samples)
    #print_db_contents()
    #print("Batch processing completed and samples stored in the database.")

    # Step 4: Print the table to verify the entries
    #print('----------------------------')
    #print("Current entries in the database:")
    #print_db_contents()
    #print("Entries verified.")
    
    versions = ['Knowledge + Example 2.1', 'Knowledge + Example 2.2', 'Knowledge + Example 2.3', 'Knowledge + Example 2.4', 'Knowledge + Example 2.5']

    for version in versions:
    # Step 5: Run the AI pipeline analysis with version (0.0)
        print('----------------------------')
        print(f"Running the AI pipeline analysis with version {version}...")
        samples = get_n_samples(session, number_of_ai_analyses)
        print("Running Claude analysis...")
        ai_analysis_pipeline(samples, version, llm_model='Claude')
        #print("Running ChatGPT analysis...")
        #ai_analysis_pipeline(samples, version, llm_model='ChatGPT')
        #print("AI pipeline analysis completed.")


    # Step 6: Print the table to verify the new entries
    print('----------------------------')
    #print("Current entries in the AIAnalysis table:")
    #print_ai_analysis_table()
    #print("AIAnalysis entries verified.")
    

if __name__ == "__main__":
    print("This is a test file for running the pipeline of the project so far.")  
    main()