# 演習プログラム 20.5.3  メールを使ってコンピュータを制御する

# メールで命令をチェックし実行する
# BitTorrentの "magnet" リンクを調べ、BitTorrentのプログラムを実行する

import ezgmail
import logging, traceback, time, subprocess

logging.basicConfig(filename='torrentStarterLog.txt',
                    level=logging.DEBUG,
                    format='%(asctime)s - %(levelname)s - %(message)s')

TORRENT_PROGRAM = 'C:\\Program Files (x86)\\qBittorrent\\qbittorrent.exe'

MY_EMAIL = '' # 命令者のメールアドレスを指定してください
BOT_EMAIL = '' # ボット用のメールアドレスを指定してください

assert BOT_EMAIL != '', 'ボット用メールアドレスを指定してください'
assert MY_EMAIL != '', '命令者のメールアドレスを指定してください'
assert MY_EMAIL != BOT_EMAIL, '命令者と異なるメールアドレスを指定してください'

def getInstructionEmails():
    logging.debug('メール取得中')

    # 命令メールを読み込む
    instructions = []
    for thread in ezgmail.search(f'from:{MY_EMAIL}'):
        for message in thread.messages:
            instructions.append(message.body)
            message.trash()

    return instructions


def parseInstructionEmail(instruction):
    response_body = '以下の命令を実行しました\n'
    # 命令を解析する
    lines = instruction.split('\n')
    for line in lines:
        if line.startswith('magnet:?'):
            # BitTorrentプログラムを実行するには、
            # 次の行のコメントをはずしてください
            #subprocess.run(TORRENT_PROGRAM + ' ' + line)
            print(TORRENT_PROGRAM + ' ' + line)
            response_body += f'{line}をダウンロードしました.\n'

    # メールで報告
    logging.debug('メール送信中')
    ezgmail.send(MY_EMAIL, '命令を実行しました', response_body)
    logging.debug('メール送信完了')

    
# 無限ループを実行してメールをチェックし、命令を実行する
print('メールボット開始。終了はCtrl-C')
logging.debug('メールボット開始')
while True:
    try:
        logging.debug('メールからメールを取得')
        instructions = getInstructionEmails()
        for instruction in instructions:
            logging.debug('命令実行中: ' + instruction)
            parseInstructionEmail(instruction)
    except Exception as err:
        logging.error(traceback.format_exc())

    # 15 分待ち、チェックを繰り返す
    logging.debug('命令の処理を完了。15分待つ')
    time.sleep(60 * 15)
