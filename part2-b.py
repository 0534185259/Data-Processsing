import pandas as pd
# פונקציה לחישוב ממוצע שעתיים עבור כל חלק
def calculate_hourly_average(part):
     part['hour'] = part['timestamp'].dt.floor('h')

     hourly_avg = part.groupby('hour')['value'].mean().reset_index()
     return hourly_avg

def calculate_hourly_averages(filename):

    df = pd.read_csv(filename)

    df['value'] = pd.to_numeric(df['value'], errors='coerce')

    df_cleaned = df.dropna(subset=['value'])
    df_cleaned['timestamp'] = pd.to_datetime(df_cleaned['timestamp'], format='%d/%m/%Y %H:%M', errors='coerce')

    df_cleaned = df_cleaned[df_cleaned['timestamp'].notna()]

    df_cleaned = df_cleaned.drop_duplicates()

    df_cleaned['date'] = df_cleaned['timestamp'].dt.date

    # חלוקה לפי ימים
    daily_parts = [group for _, group in df_cleaned.groupby('date')]

    # חישוב ממוצע שעתיים לכל חלק
    hourly_averages = []

    for part in daily_parts:
        hourly_avg = calculate_hourly_average(part)
        if not hourly_avg.empty:
            hourly_averages.append(hourly_avg)

    if hourly_averages:
        final_result = pd.concat(hourly_averages)
        # שמירה לקובץ סופי
        final_result.to_csv('final_hourly_averages.csv', index=False)

calculate_hourly_averages('time_series (1).csv')
