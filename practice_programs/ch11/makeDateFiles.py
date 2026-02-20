# 演習プログラム 11.6.4 用のファイルを作成するプログラム
#   datefiles/MM-DD-YYYY.txtファイルを作成する

import os

folder = 'datefiles'
os.makedirs(folder, exist_ok=True)

for year in range(1980, 2026, 5):
    for month in range(1, 13):
        for day in range(1, 28, 7):
            us_date = f'{month:02d}-{day:02d}-{year:04d}.txt'
            with open(os.path.join(folder, us_date), 'w') as f:
                f.write(us_date)
