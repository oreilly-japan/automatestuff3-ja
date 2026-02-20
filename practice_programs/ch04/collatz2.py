# 演習プログラム 4.13.2 コラッツ数列を表示
# 入力のチェックをするバージョン

def collatz(number):
    if number % 2 == 0:
        return int(number / 2)
    else:
        return 3 * number + 1

while True:
    try:
        i = int(input('整数を入力してください：'))
        break
    except ValueError:
        print('エラー：整数値を入力してください。')

while i > 1:
    i = collatz(i)
    print(i)
