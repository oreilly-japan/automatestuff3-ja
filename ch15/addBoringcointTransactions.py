import sys, ezsheets

if len(sys.argv) < 4:
    print('Usage: python addBoringcoinTransaction.py sender recipient amount')
    sys.exit()

# コマンドライン引数からトランザクション情報を取得
sender, recipient, amount = sys.argv[1:]

# 自分のGoogleスプレッドシートのURLに変更してください。
# 変更しないと、権限がないというエラーになります。
ss = ezsheets.Spreadsheet('https://autbor.com/boringcoin')
sheet = ss.sheets[0]

# 新しいトランザクション用に1行追加
sheet.rowCount += 1

sheet[1, sheet.rowCount] = sender
sheet[2, sheet.rowCount] = recipient
sheet[3, sheet.rowCount] = amount
