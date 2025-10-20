import pandas as pd

# פונקציה לחישוב ממוצע שעתיים עבור כל חלק
def calculate_hourly_average(part):
    part['hour'] = part['timestamp'].dt.floor('h')

    hourly_avg = part.groupby('hour')['value'].mean().reset_index()

    return hourly_avg


def process_parquet_file():
    df = pd.read_csv('time_series (1).csv')
    # שמירה לקובץ Parquet
    df.to_parquet('time_series.parquet', engine='pyarrow')

    df['value'] = pd.to_numeric(df['value'], errors='coerce')

    df_cleaned = df.dropna(subset=['value'])

    df_cleaned['timestamp'] = pd.to_datetime(df_cleaned['timestamp'], format='%d/%m/%Y %H:%M', errors='coerce')

    df_cleaned = df_cleaned[df_cleaned['timestamp'].notna()]

    df_cleaned = df_cleaned.drop_duplicates()

    df_cleaned['date'] = df_cleaned['timestamp'].dt.date

    # חלוקה לפי ימים
    daily_parts = [group for _, group in df_cleaned.groupby('date')]



    hourly_averages = []
    # חישוב ממוצע שעתיים לכל חלק
    for part in daily_parts:
        hourly_avg = calculate_hourly_average(part)
        if not hourly_avg.empty:
            hourly_averages.append(hourly_avg)


    if hourly_averages:
        final_result = pd.concat(hourly_averages)
        # שמירה לקובץ סופי
        final_result.to_csv("final_result_par", index=False)
    else:
        print("No hourly averages to concatenate.")


process_parquet_file()
"""
יתרונות באחסון מידע בקובץ parquate
1.קובץ Parquet שומר את הנתונים בצורה דחוסה,
 כלומר הוא תופס פחות מקום בדיסק, זה מאפשר לאחסן יותר
 נתונים על אותו שטח אחסון, וכך חוסך מקום 
 2.קובץ Parquet מאחסן את הנתונים בצורה חכמה,
כך שאפשר לקרוא רק את החלקים שאתה צריך,
 בלי לטעון את כל הקובץ.
 זה מאוד יעיל כשיש  הרבה נתונים,
 3.קובץ Parquet יכול לאחסן נתונים בצורה מאוד מורכבת,
 כמו אובייקטים בתוך אובייקטים או רשימות בתוך רשימות,
 וזה מאפשר לאחסן סוגים שונים של מידע בצורה מסודרת.
"""