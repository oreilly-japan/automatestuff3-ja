import pyperclip

text = pyperclip.paste()  # クリップボードからテキストを取得
alt_text = ''  # この文字列に大文字小文字を変えた文字列を保存
make_uppercase = False
for character in text:
    # 各文字を処理してalt_textに追加
    if make_uppercase:
        alt_text += character.upper()
    else:
        alt_text += character.lower()

    # make_uppercaseを反転する
    make_uppercase = not make_uppercase
pyperclip.copy(alt_text)  # 結果をクリップボードに設定
print(alt_text)  # 結果を画面にも表示

