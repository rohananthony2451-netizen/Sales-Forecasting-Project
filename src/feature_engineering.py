def create_features(df):
    df = df.sort_values(by=['Store', 'Date'])
    
    df['year'] = df['Date'].dt.year
    df['month'] = df['Date'].dt.month
    df['weekday'] = df['Date'].dt.weekday
    
    df['lag_1'] = df.groupby('Store')['Sales'].shift(1)
    df['lag_7'] = df.groupby('Store')['Sales'].shift(7)
    
    df = df.dropna()
    
    return df