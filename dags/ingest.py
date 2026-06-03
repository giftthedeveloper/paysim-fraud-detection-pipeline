import pandas as pd
from sqlalchemy import create_engine
import os

DB_URL = os.getenv("PAYSIM_DB_URL")
engine = create_engine(DB_URL)

def check_db_connection():
    try:
        with engine.connect() as connection:
            print("Database connection successful!")
    except Exception as e:
        print(f"Database connection failed: {e}")

def load_transactions():
    df = pd.read_csv('./data/paysim_dataset.csv')
    start_date = pd.Timestamp('2026-04-01 00:00:00')
    df['datetime'] = start_date + pd.to_timedelta(df['step'] - 1, unit='h')
    df['isFraudlent'] = df['isFraud'].map({0: False, 1: True})
    df = df.drop(['step', 'isFraud', 'isFlaggedFraud'], axis=1)
    df = df.rename(columns={
        'nameOrig': 'sender_id',
        'oldbalanceOrg': 'sender_balance_before_transaction',
        'newbalanceOrig': 'sender_balance_after_transaction',
        'nameDest': 'recipient',
        'oldbalanceDest': 'recipient_balance_before_transaction',
        'newbalanceDest': 'recipient_balance_after_transaction',
        'isFraudlent': 'isFraud'
    })
    df.columns = df.columns.str.lower()
    df = df.rename(columns={
        'isfraud': 'is_fraud'
    })
    df['sender_balance_difference'] = df['sender_balance_before_transaction'] - df['sender_balance_after_transaction'] 
    df['recipient_balance_difference'] = df['recipient_balance_after_transaction'] - df['recipient_balance_before_transaction'] 
    chunk_size = 50000
    for i in range(0, len(df), chunk_size):
        chunk = df.iloc[i:i+chunk_size].copy()
        chunk['ingested_at']= pd.Timestamp.now()
        chunk.to_sql('raw_transactions', engine, if_exists='append', index=False)
        print(f"Loaded chunk of {len(chunk)} rows")
