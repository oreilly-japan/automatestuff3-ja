def is_phone_number(text):
    if len(text) != 12:  # ❶電話番号は12文字ちょうどである
        return False
    for i in range(0, 3):  # 最初の3文字は数字である
        if not text[i].isdecimal(): # ❷
            return False
    if text[3] != '-':  # ❸4番目の文字はハイフンである
        return False
    for i in range(4, 7): # 次の3文字は数字である
        if not text[i].isdecimal(): # ❹
            return False
    if text[7] != '-':  # ❺8番目の文字はダッシュである
        return False
    for i in range(8, 12):  # 次の4文字は数字である
        if not text[i].isdecimal(): # ❻
            return False
    return True # ❼

print('415-555-4242 は電話番号？')
print(is_phone_number('415-555-4242'))
print('Moshi moshi は電話番号？')
print(is_phone_number('Moshi moshi'))


message = '明日415-555-1011に電話してください。オフィスは415-555-9999です。'
for i in range(len(message)):
    segment = message[i:i+12] # ❶
    if is_phone_number(segment): # ❷
        print('電話番号が見つかりました: ' + segment)
print('完了')
