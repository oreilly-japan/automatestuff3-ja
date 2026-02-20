password_file = open('SecretPasswordFile.txt')  # ❶
secret_password = password_file.read()  # ❷
print('パスワードを入力してください。')  # ❸
typed_password = input()
if typed_password == secret_password:  # ❹
    print('認証されました。')  # ❺
    if typed_password == '12345':  # ❻
        print('そのパスワードは愚者が荷物につけるものです。')  # ❼
else:
    print('アクセスが拒否されました。')  # ❽
