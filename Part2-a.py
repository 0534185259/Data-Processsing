import pandas as pd

def valid_and_average_per_hour(filename):
    df = pd.read_csv(filename)

    #ולידציה
    df['value'] = pd.to_numeric(df['value'], errors='coerce')

    df_cleaned = df.dropna(subset=['value'])

    df_cleaned['timestamp'] = pd.to_datetime(df_cleaned['timestamp'], format='%d/%m/%Y %H:%M', errors='coerce')

    df_cleaned = df_cleaned[df_cleaned['timestamp'].notna()]

    df_cleaned = df_cleaned.drop_duplicates()

    df_cleaned['hour'] = df_cleaned['timestamp'].dt.floor('h')

    hourly_avg = df_cleaned.groupby('hour')['value'].mean().reset_index()

    hourly_avg.to_csv('hourly_avg-a.csv', index=False)

    return hourly_avg

result_df = valid_and_average_per_hour('time_series (1).csv')