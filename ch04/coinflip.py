import random
for i in range(100):  # コインを100回投げる
    if random.randint(0, 1) == 0:
        print('表', end=' ')
    else:
        print('裏', end=' ')
print()  # 最後に1回改行する
