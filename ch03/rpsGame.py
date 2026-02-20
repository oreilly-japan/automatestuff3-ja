import random, sys

print('じゃんけんゲーム（ROCK, PAPER, SCISSORS）')

# 次の変数に、勝ち、負け、引き分けの数を記録する
wins = 0
losses = 0
ties = 0

while True: # メインのゲームループ
    print(str(wins)+'勝, '+str(losses)+'敗, '+str(ties)+'引分け')
    while True: # プレイヤーの入力ループ
        print('手を入力: (r)グー (p)パー (s)チョキ, (q)終了')
        player_move = input('>')
        if player_move == 'q':
            sys.exit() # プログラムを終了する
        if player_move == 'r' or player_move == 'p' or player_move == 's':
            break # 入力ループを抜ける
        print('r, p, s, qのいずれかを入力してください')

    # プレイヤーの入力した手を表示する
    if player_move == 'r':
        print('グー 対...')
    elif player_move == 'p':
        print('パー 対...')
    elif player_move == 's':
        print('チョキ 対...')

    # コンピュータの手を表示する
    random_number = random.randint(1, 3)
    if random_number == 1:
        computer_move = 'r'
        print('グー')
    elif random_number == 2:
        computer_move = 'p'
        print('パー')
    elif random_number == 3:
        computer_move = 's'
        print('チョキ')

    # 勝ち／負け／引き分けを表示し記録する
    if player_move == computer_move:
        print('引き分け!')
        ties = ties + 1
    elif player_move == 'r' and computer_move == 's':
        print('あなたの勝ち!')
        wins = wins + 1
    elif player_move == 'p' and computer_move == 'r':
        print('あなたの勝ち!')
        wins = wins + 1
    elif player_move == 's' and computer_move == 'p':
        print('あなたの勝ち!')
        wins = wins + 1
    elif player_move == 'r' and computer_move == 'p':
        print('あなたの負け!')
        losses = losses + 1
    elif player_move == 'p' and computer_move == 's':
        print('あなたの負け!')
        losses = losses + 1
    elif player_move == 's' and computer_move == 'r':
        print('あなたの負け!')
        losses = losses + 1
      
