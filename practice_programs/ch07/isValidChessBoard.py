# 演習プログラム 7.6.1

def is_valid_chess_board(board):
    # キーを検証
    for pos in board.keys():
        if len(pos) != 2:
            return False
        # 8x8の範囲内
        row, col = pos
        if row < '1' or row > '8':
            return False
        if col < 'a' or col > 'h':
            return False

    # バリューを検証
    counter = {} # 駒別の個数
    for piece in board.values():
        if len(piece) < 2:
            return False
        # プレーヤーは 'w'か'b'
        player = piece[0]
        if player != 'w' and player != 'b':
            return False
        # 白、黒の駒数をカウント
        counter.setdefault(player, 0)
        counter[player] += 1

        # 駒の種類
        if piece[1:] not in ('P', 'N', 'B',
                             'R', 'Q', 'K'):
            return False
        # 駒の数をカウント
        counter.setdefault(piece, 0)
        counter[piece] += 1

    for player in ('w', 'b'):
        # キングは1つ
        if counter.get(player + 'K', 0) != 1:
            return False
        # 駒の数は最大16
        if counter.get(player, 0) > 16:
            return False
        # ポーンは最大8
        if counter.get(player + 'P', 0) > 8:
            return False
        # ナイトは最大2
        if counter.get(player + 'N', 0) > 2:
            return False
        # ビショップは最大2
        if counter.get(player + 'B', 0) > 2:
            return False
        # ルークは最大2
        if counter.get(player + 'R', 0) > 2:
            return False
        # クイーンは最大1
        if counter.get(player + 'Q', 0) > 1:
            return False

    return True

if __name__ == '__main__':
    assert is_valid_chess_board({
        '1h': 'bK',
        '6c': 'wQ',
        '2g': 'bB',
        '5h': 'bQ',
        '3e': 'wK'
    }) == True

    assert is_valid_chess_board({
        '1a': 'wR',
        '1b': 'wN',
        '1c': 'wB',
        '1d': 'wQ',
        '1e': 'wK',
        '1f': 'wB',
        '1g': 'wN',
        '1h': 'wR',
        '2a': 'wP',
        '2b': 'wP',
        '2c': 'wP',
        '2d': 'wP',
        '2e': 'wP',
        '2f': 'wP',
        '2g': 'wP',
        '2h': 'wP',
        '8a': 'bR',
        '8b': 'bN',
        '8c': 'bB',
        '8d': 'bQ',
        '8e': 'bK',
        '8f': 'bB',
        '8g': 'bN',
        '8h': 'bR',
        '7a': 'bP',
        '7b': 'bP',
        '7c': 'bP',
        '7d': 'bP',
        '7e': 'bP',
        '7f': 'bP',
        '7g': 'bP',
        '7h': 'bP',
    }) == True

    assert is_valid_chess_board({
        '1e': 'wK',
        '2a': 'wP',
        '2b': 'wP',
        '2c': 'wP',
        '2d': 'wP',
        '2e': 'wP',
        '2f': 'wP',
        '2g': 'wP',
        '2h': 'wP',
        '3h': 'wP',
        '8e': 'bK',
    }) == False

    assert is_valid_chess_board({
        '1e': 'wK',
        '2a': 'bP',
        '2b': 'bP',
        '2c': 'bP',
        '2d': 'bP',
        '2e': 'bP',
        '2f': 'bP',
        '2g': 'bP',
        '2h': 'bP',
        '3h': 'bP',
        '8e': 'bK',
    }) == False

    assert is_valid_chess_board({
        '9h': 'bK',
        '3e': 'wK'
    }) == False

    assert is_valid_chess_board({
        '1z': 'bK',
        '3e': 'wK'
    }) == False

    assert is_valid_chess_board({
        '1e': 'wK',
    }) == False

    assert is_valid_chess_board({
        '1z': 'bK',
        '3e': 'yK'
    }) == False

    assert is_valid_chess_board({
        '1z': 'bK',
        '3e': 'wgold'
    }) == False

