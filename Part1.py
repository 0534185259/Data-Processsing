from itertools import islice
from heapFile import most_N_common

def get_top_n_error_codes(filename, N, part_size=100_000):
    dict_errors = {}

    with open(filename, 'r') as file:
        while True:
            # קוראים part_size שורות מהקובץ
            lines = list(islice(file, part_size))
            if not lines:
                break
            lines = [line.strip() for line in lines if line.strip()]
            part_counter = {}

            # סופרים את השגיאות בחלק הנוכחי
            for line in lines:
                if 'Error:' in line:
                    error_index = line.index('Error:') + 7  # מוצאים את המיקום אחרי המילה 'Error:'
                    error_code = line[error_index:len(line)-1].strip()  # חותכים את כל מה אחרי 'Error:'
                    if error_code in part_counter:
                        part_counter[error_code] += 1
                    else:
                        part_counter[error_code] = 1

            #  המילון הכולל
            for key, count in part_counter.items():
                if key in dict_errors:
                    dict_errors[key] += count
                else:
                    dict_errors[key] = count

    #  מחזירים את N השגיאות השכיחות ביותר בעזרת הערימה שבניתי
    return most_N_common(dict_errors, N)

filename = 'logs1 (1).txt'
N = 10
top_errors = get_top_n_error_codes(filename, N)

for error_code, count in top_errors:
    print(f"{error_code}: {count}")

#ניתוח סיבוכיות:
"""
סיבוכיות זמן:
פונקציה ראשית:
נניח שיש M שורות בקובץ.
כל שורה נקראת פעם אחת = O(M)
לכל שורה נעשית פעולה של חיתוך טקסט + עדכון במילון = O(1) בממוצע.
נוצר מילון dict_errors עם M סוגי שגיאות שונים במקקרה הגרוע .
לבסוף, כמו שראינו קודם – סיבוכיות most_N_common היא O(M log N)
פונקציית מיון באמצעות ערימה:
יש M מפתחות במילון.
כל heappush או heappushpop על ערימה בגודל N לוקח O(log N) במקרה הגרוע.
לכן המעבר על כל M איברים = O(M log N).
בסיום נעשה מיון של N איברים = O(N log N).
סהכ:O(N log N)+ O(M log N)=O(M log N) 
 סה"כ זמן ריצה כולל:
O(M + M log N)=O(M log N)
"""
"""
סיביוכיות מקום:
פונקציה ראשית:
מילון dict_errors יכול להגיע לגודל של M מפתחות כאשר M זהו מספר השורות בקובץ = O(M)
קיראה לפונקציית מיון באמצעות ערימה:
הערימה שומרת עד N איברים= O(N)
סהכ:O(M)+ O(N)=O(M)
"""