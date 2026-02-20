# シンプルなストップウォッチプログラム
import time

# プログラムの説明を表示する
print('Press ENTER to begin and to mark laps. Ctrl-C quits.')
input()  # Enterを押すと開始
print('Started.')
start_time = time.time()  # プログラムと最初のラップの開始時間
last_time = start_time
lap_number = 1

# ラップタイムを計測する 
try: # ❶
    while True: # ❷
        input()
        lap_time = round(time.time() - last_time, 2) # ❸
        total_time = round(time.time() - start_time, 2) # ❹
        print(f'Lap #{lap_number}: {total_time}({lap_time})', end='') # ❺
        lap_number += 1
        last_time = time.time() # ラップタイムをリセット 
except KeyboardInterrupt: # ❻
    # Ctrl-C例外を処理してエラーメッセージを表示しないようにする 
    print('\nDone.')

