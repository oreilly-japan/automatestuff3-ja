# 演習プログラム 11.6.3 用のファイルを作成する。
#    seqfiles/spam001.txt ～ spam120.txt
# ただし、042, 086, 103 はスキップする。

import os

folder = 'seqfiles'
os.makedirs(folder, exist_ok=True)

for i in range(1, 121):
    if i not in (42, 86, 103):
        filename = f'spam{i:03}.txt'
        with open(os.path.join(folder, filename), 'w') as f:
            f.write(filename)
