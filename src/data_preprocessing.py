import pandas as pd

def load_data(train_path, store_path):
    train = pd.read_csv(train_path)
    store = pd.read_csv(store_path)
    
    df = pd.merge(train, store, on='Store', how='left')
    df['Date'] = pd.to_datetime(df['Date'])
    
    return df