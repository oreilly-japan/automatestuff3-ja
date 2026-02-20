# 演習プログラム 22.7  ブラウザテキストスクレイパー

import pyautogui
import pytesseract as tess
from PIL import Image

# テキスト領域の座標。必要に応じて変更する
LEFT = 400
TOP = 200
RIGHT = 1000
BOTTOM = 800

# スクリーンショットを撮る
img = pyautogui.screenshot()

# スクリーンショットのテキスト領域を切り抜く
img = img.crop((LEFT, TOP, RIGHT, BOTTOM))

# 切り抜いた画像を対象にOCR を実行
text = tess.image_to_string(img, lang='eng')

# OCR テキストをoutput.txt に追記
with open('output.txt', 'a', encoding='utf-8') as file:
    file.write(text)
    file.write('\n')
