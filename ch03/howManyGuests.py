name = ''
while not name:  # ❶
    print('名前を入力してください：')
    name = input('>')
print('同伴者は何人ですか？')
num_of_guests = int(input('>'))
if num_of_guests:  # ❷
    print('同伴者用の場所があるか確認してください。')  # ❸
print('受け付けました。')
