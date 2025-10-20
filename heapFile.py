import heapq

def most_N_common(dict, N):
    #בניית ערימת מינימום לפי כמות השגיאות
    heap = []

    for key, count in dict.items():
        #אם לא מילאנו N קודים בערימה נמשיך להכניס
        if len(heap) < N:
            heapq.heappush(heap, (count, key))
        else:
            # אם הכמות של האיבר הנוכחי גדול
            # מהכמות הקטנה  ביותר בהיפ – מחליפים
            if count > heap[0][0]:
                heapq.heappushpop(heap, (count, key))


    result = sorted(heap, key=lambda x: x[0], reverse=True)

    return [(key, count) for count, key in result]
