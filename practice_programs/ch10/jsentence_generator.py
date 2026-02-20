# 演習プログラム 10.6.1 作文ジェネレータ（日本語版）

import sys
import re

if len(sys.argv) < 2:
    sys.exit('''使い方: python jsentence_generator.py jsrc.txt
jsrc.txtの文字コードはUTF-8
''')

# テキストファイルをすべて読み込む
with open(sys.argv[1], 'r', encoding='utf-8') as src_file:
    src_data = src_file.read()

# 置き換える文字列
pattern = re.compile(r'(（形容詞）|（名詞）|（動詞）|（形容動詞）|（副詞）)')

while True:
    # 出現順にユーザに問い合わせる
    mo = pattern.search(src_data)
    if not mo:
        break

    # プロンプトを表示して、入力を受け付ける。
    print(mo.group(1)[1:-1] + 'を入力してください: ')
    repl = input()

    # ひとつだけ置換する
    src_data = src_data.replace(mo.group(1), repl, 1)

# 置換結果を画面に表示する
print(src_data, end='')

# テキストファイルに保存する
with open(sys.argv[1] + '.generated.txt', 'w', encoding='utf-8') as dst_file:
    dst_file.write(src_data)
