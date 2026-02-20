# 演習プログラム 4.13.1 コラッツ数列を表示

def collatz(number):
    if number % 2 == 0:
        return int(number / 2)
    else:
        return 3 * number + 1

i = int(input('整数を入力してください：'))

while i > 1:
    i = collatz(i)
    print(i)
