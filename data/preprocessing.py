'''
From raw data to processed data:
1. Load data from csv
2. Handle missing values
3. Remove duplicates
4. Remove irrelevant columns
5. Save CSV in processed folder


From processed data to sample database:
1. Load all processed data from csv
2. Add column 'has_emoji' to indicate if the tweet contains emojis
3. Add column 'split' to indicate if the tweet is in the training, validation, test
    set (80% train, 10% val, 10% test)
4. Save all data to the sample database


'''

import pandas as pd
import os
from app import config
from app.models.sample import Sample
from app.db import get_session, add_to_db
import re


emoji_pattern = re.compile(
    "[\U00010000-\U0010ffff"   # supplementary plane (most face/object emojis)
    "\U0001F300-\U0001F9FF"    # already covered above, but explicit
    "\u2600-\u26FF"            # misc symbols (☀️ ❤️ ⭐)
    "\u2700-\u27BF"            # dingbats (✅ ✔️)
    "\uFE00-\uFE0F"            # variation selectors
    "]",
    flags=re.UNICODE
)


raw_data_path = os.path.join('data', 'raw', 'raw_data.csv')
processed_data_path = os.path.join('data', 'processed', 'processed_data.csv')

def has_emoji(text):
    return bool(emoji_pattern.search(text))

def raw_to_processed_csv(raw_data_path, processed_data_path):
    # Load data from csv
    df = pd.read_csv(raw_data_path)
    # Handle missing values
    df = df.dropna()
    # Remove duplicates
    df = df.drop_duplicates()
    # Remove irrelevant columns
    df = df[['CONTENT', 'COLLAPSED LABEL']]
    # Save CSV in processed folder
    df.to_csv(processed_data_path, index=False)




def processed_csv_to_sample_db(processed_data_path, number_of_samples=None):
    # Load processed data from csv
    df = pd.read_csv(processed_data_path)
    # Add column 'has_emoji'
    df['has_emoji'] = df['CONTENT'].apply(has_emoji)
    # Add column 'split'
    df = df.reset_index(drop=True)  # Ensure index is reset for proper splitting
    df['split'] = df.index.to_series().apply(lambda x: 'train' if x < len(df)*0.8 else ('val' if x < len(df)*0.9 else 'test'))

    # Generate Sample model instances from dataframe
    samples = df_to_sample_model(df, number_of_samples) # type: ignore
    # Save all data to the sample database

    #for sample in samples:
    #    print(f'''Tweet Text: {sample.tweet_text}, Label: {sample.label_tweet}, Has Emoji: {sample.has_emoji}, Split: {sample.split}''')


    write_to_db(samples)


def write_to_db(instances):
    session = get_session()
    add_to_db(session, instances)
    session.close()



def df_to_sample_model(df, number_of_samples=None):
    samples = []
    if number_of_samples != None:
        df = df.iloc[:number_of_samples] # to test with only 10 rows for now
    for _, row in df.iterrows(): 
        sample = Sample(
            tweet_text=row['CONTENT'],
            label_tweet=row['COLLAPSED LABEL'],
            has_emoji=row['has_emoji'],
            split=row['split']
        )
        samples.append(sample)
    return samples

def print_db_contents():
    session = get_session()
    table = session.query(Sample).all()
    for row in table:
        print(row)
        print(f'''ID: {row.id}, Tweet Text: {row.tweet_text}, Label: {row.label_tweet}, Has Emoji: {row.has_emoji}, Split: {row.split}''')
    session.close()





if __name__ == "__main__":

    sample_table_name = config.TableNames.SAMPLES
    number_of_samples = 10
    #raw_to_processed_csv(raw_data_path, processed_data_path)
    processed_csv_to_sample_db(processed_data_path,number_of_samples)
    
    print_db_contents()
