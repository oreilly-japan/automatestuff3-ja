# 演習プログラム 17.5.3 総当たりで暗号解除

import sys
import pypdf

if len(sys.argv) < 3:
    sys.exit('Usage: python bfkeysearch.py encrypted.pdf dictionary.txt')

pdf = sys.argv[1]  # 暗号PDFファイル名
dic = sys.argv[2]  # 辞書ファイル名

# PDFファイルを開く。暗号化されていなければ終了
pdf_reader = pypdf.PdfReader(pdf)
if not pdf_reader.is_encrypted:
    sys.exit(f'エラー: {pdf} は暗号化されていません。')

i = 0
# 辞書ファイルを開いて1行ずつパスワードとして解除を試みる
dic_file = open(dic, 'r')
for key in dic_file:
    # 前後の空白や改行文字をとり、小文字化する
    key = key.strip().lower()
    if pdf_reader.decrypt(key):
        print('パスワードは', key)
        break
    # 大文字化する
    key = key.upper()
    if pdf_reader.decrypt(key):
        print('パスワードは', key)
        break

    if i % 1000 == 0:
        print(f'{i}: {key} でチャレンジ...')
    i += 1

else:
    print('パスワードが見つかりませんでした。')
    # for～else は、breakでループから抜けず最後まで繰り返した場合に実行される。
