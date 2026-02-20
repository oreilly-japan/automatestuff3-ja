import os, random, time, sys

TOP    = chr(9600)  # 文字 9600 は '▀'◆→特殊文字の長体{\textupblock}←◆
BOTTOM = chr(9604)  # 文字 9604 は '▄'◆→特殊文字の長体{\textdnblock}←◆
FULL   = chr(9608)  # 文字 9608 は '█'◆→特殊文字の長体{\textblock}←◆

# コマンドラインから吹雪の密度を設定する
DENSITY = 4  # デフォルトの雪密度は 4%
if len(sys.argv) > 1:
    DENSITY = int(sys.argv[1])

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()  # ターミナル画面を消す

    # 各行と各列をループする
    for y in range(20):
        for x in range(40):
            if random.randint(0, 99) < DENSITY:
                # 雪を表示する
                print(random.choice([TOP, BOTTOM]), end='')
            else:
                # 空のスペースを表示する
                print(' ', end='')
        print()  # 改行する

    # 雪に覆われた地面を表示する
    print(FULL * 40 + '\n' + FULL * 40)
    print('(停止するにはCtrl-C)')

    time.sleep(0.2)  # ちょっと待つ
