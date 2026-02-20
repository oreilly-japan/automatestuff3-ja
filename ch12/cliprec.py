import pyperclip, time

print('クリップボードを記録中... (停止はCtrl-C)')
previous_content = ''
try:
    while True:
        content = pyperclip.paste()  # クリップボード内容を取得
       
        if content != previous_content:
            # 前の内容と異なれば表示
            print(content)
            previous_content = content

        time.sleep(0.01)  # CPUの独り占めを回避
except KeyboardInterrupt:
    pass
