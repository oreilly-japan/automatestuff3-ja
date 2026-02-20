# showmap.py - コマンドラインやクリップボードに指定した住所の地図を開く

import webbrowser, sys
if len(sys.argv) > 1:
    # コマンドラインから住所を取得する
    address = ' '.join(sys.argv[1:])
else: 
    # クリップボードから住所を取得する 
    address = pyperclip.paste() 

# Webブラウザを開く
webbrowser.open('https://www.openstreetmap.org/search?query=' + address)

