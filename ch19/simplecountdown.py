# https://autbor.com/simplecountdown.py -  シンプルなカウントダウンスクリプト

import time, subprocess

time_left = 60 # ❶
while time_left > 0:
    print(time_left) # ❷
    time.sleep(1) # ❸
    time_left = time_left - 1 # ❹

# カウントダウン後に音声ファイルを再生する 
#subprocess.run(['start', 'alarm.wav'], shell=True)  # Windows
#subprocess.run(['open', 'alarm.wav'])  # macOSとLinux

    
