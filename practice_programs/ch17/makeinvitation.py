# 演習プログラム 17.5.2  招待状の生成
#  guests.txtを読み込んで、Word文書を作成

import docx

# guests.txtを開く
guest_file = open('guests.txt', 'r', encoding='utf-8')

# テンプレートWord文書
doc = docx.Document('invtemplate.docx')

# 1行ずつ処理する
for guest in guest_file:
    # 前後の空白や改行を削除する
    guest = guest.strip()
    if guest == '':
        continue
    # 改ページ
    doc.add_paragraph('It would be a pleasure to have the company of', 'スタイル1')
    doc.add_paragraph(guest, 'スタイル2')
    doc.add_paragraph('at 11010 Memory Lane on the Evening of', 'スタイル1')
    doc.add_paragraph('April 1st', 'スタイル3')
    doc.add_paragraph("at 7 o'clock", 'スタイル1').runs[-1].add_break(docx.enum.text.WD_BREAK.PAGE)

# ファイルに保存
doc.save('invitation.docx')
