import ezsheets
ss = ezsheets.Spreadsheet('https://autbor.com/boringcoin')
accounts = {}  # キーが名前、値が残高

# 各行はトランザクション。1列ずつループ
for row in ss.sheets[0].getRows():
    sender, recipient, amount = row[0], row[1], int(row[2])

    if sender == 'PRE-MINE':
        # 送信者'PRE-MINE'は、無からお金を作る
        accounts.setdefault(recipient, 0)
        accounts[recipient] += amount
    else:
        # 送信者から受信者に送金
        accounts.setdefault(sender, 0)
        accounts.setdefault(recipient, 0)
        accounts[sender] -= amount
        accounts[recipient] += amount

print(accounts)

total = 0
for amount in accounts.values():
    total += amount
print('Total Boringcoins:', total)
