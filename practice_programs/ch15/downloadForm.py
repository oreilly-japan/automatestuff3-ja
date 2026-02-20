# 演習プログラム 15.8.1

import ezsheets

ID = '' # Google SheetsのIDを設定してください

ss = ezsheets.Spreadsheet(ID)
sheet = ss[0]
for row in range(sheet.rowCount):
    data = sheet.getRow(row + 1)
    print(data)
