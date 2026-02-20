import atexit
import builtins
import json
from datetime import datetime
import requests

NTFY_URL = 'https://ntfy.sh'
BUFFER_SIZE = 4096
TOPIC = '' # トピック名を設定してください

assert TOPIC != '', 'トピック名を設定してください'

buffer = b'' # バイト列のバッファ

# ntfyサーバにpublishして、バッファをクリア
def flush_buffer():
    global buffer
    
    if not buffer:
        return
    try:
        r = requests.post(f'{NTFY_URL}/{TOPIC}',
                          buffer.decode('utf-8', 'ignore'))
        r.raise_for_status()
        # デバッグ用
        #builtin_print(f'POST {NTFY_URL}/{TOPIC}',
        #              buffer.decode('utf-8', 'ignore'))
        buffer = b''
    except Exception as e:
        builtin_print(e)

# 終了時に自動フラッシュするようにatexitを登録
atexit.register(flush_buffer)
        
# バッファに追加
def add_buffer(s):
    global buffer

    # 1文字ずつ追加し、BUFFER_SIZEを超えたらフラッシュ
    for c in s:
        buffer += c.encode('utf-8', 'ignore')
        if len(buffer) >= BUFFER_SIZE:
            flush_buffer()

# 組み込みのprint()を呼び出す            
def builtin_print(*args, end='\n', sep=' ', file=None, flush=False):
    builtins.print(*args, end=end, sep=sep, file=file, flush=flush)

# 組み込みをオーバーライドするprint()
#    from myntfy import print のように使う
def print(*args, end='\n', sep=' ', file=None, flush=False):
    builtin_print(*args, end=end, sep=sep, file=file, flush=flush)
    add_buffer(sep.join((str(d) for d in args)) + end)
    if flush:
        flush_buffer()

# サブスクリプションを開始            
def start():
    r = requests.get(f'{NTFY_URL}/{TOPIC}/json',
                     stream=True)
    for line in r.iter_lines():
        data = json.loads(line.decode('utf-8', 'ignore'))
        if 'message' in data:
            dt = datetime.fromtimestamp(data['time'])
            builtin_print(dt.isoformat())
            builtin_print(data['message'])
            builtin_print('---')
            
if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        sys.exit('''\
Usage:
  python myntfy.py some message to post        
     メッセージを送信
  python myntfy.py --start
     受信用サブスクリプションを開始
''')
    if sys.argv[1] == '--start':
        start()
    else:
        message = ' '.join(sys.argv[1:])
        add_buffer(message)
    
