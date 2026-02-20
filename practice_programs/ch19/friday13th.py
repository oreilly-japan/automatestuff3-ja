# 演習プログラム 19.6.2  13日の金曜日検索

from datetime import datetime, timedelta

def is_friday13th(d):
    return d.day == 13 and d.weekday() == 4

def find_10_friday13th():
    one_day = timedelta(days=1)
    d = datetime.now()
    n = 0
    while n < 10:
        if is_friday13th(d):
            print(f'{d.year}年{d.month}月{d.day}日（金）')
            n += 1
        d = d + one_day

def find_last_friday13th():
    one_day = timedelta(days=1)
    now = datetime.now()
    d = now
    while True:
        if is_friday13th(d):
            print(f'{d.year}年{d.month}月{d.day}日（金）')
        d = d - one_day
        if d.year <= now.year - 1 and d.month <= now.month and d.day <= now.day:
            break
        
if __name__ == '__main__':
    print('次の10個の13日の金曜日')
    find_10_friday13th()
    print()
    print('過去1年間の13日の金曜日')
    find_last_friday13th()
