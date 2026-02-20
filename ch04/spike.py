import time, sys

try:
    while True:  # メインプログラムループ
        # 線の長さを伸ばしながら描く
        for i in range(1, 9):
            print('-' * (i * i))
            time.sleep(0.1)

        # 線の長さを縮めながら描く
        for i in range(7, 1, -1):
            print('-' * (i * i))
            time.sleep(0.1)
except KeyboardInterrupt:
    sys.exit()
