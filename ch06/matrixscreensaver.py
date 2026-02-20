import random, sys, time

WIDTH = 70  # 列の数

try:
    # 各列について、カウンタが0なら流れが表示されない
    # そうでなければ、カウンタは列に1か0が表示される数を表す
    columns = [0] * WIDTH
    while True:
        # 各列についてループする
        for i in range(WIDTH):
            if random.random() < 0.02:
                # この列について流れのカウンタを開始する
                # 流れの長さは4から14文字の間とする
                columns[i] = random.randint(4, 14)

            # この列の文字を表示する
            if columns[i] == 0:
                # ' 'を'.'にすれば空白が見えるようになる
                print(' ', end='')
            else:
                # 0か1を表示する
                print(random.choice([0, 1]), end='')
                columns[i] -= 1  # この列のカウンタを1つ減らす
        print()  # 行末で改行する
        time.sleep(0.1)  # 1行ごとに0.1秒待つ
except KeyboardInterrupt:
    sys.exit()  # Ctrl-C が押されたらプログラムを終了
