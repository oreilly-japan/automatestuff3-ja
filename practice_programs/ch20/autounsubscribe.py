# 演習プログラム 20.5.2  自動退会機

import re
import webbrowser
import ezgmail
import sys

links = {}

for thread in ezgmail.search('unsubscribe'):
    for message in thread.messages:
        m = re.search(r'(https://\S+unsubscribe\S+)', message.body)
        if m:
            link = m.group(1)
            links[link] = message

for link, message in links.items():
    print('Date:', message.timestamp)            
    print('From:', message.sender)
    print('Subject:', message.subject)
    ans = input(f'退会ページを開く:Y, スキップ:N, 終了:Q >').upper()
    if ans == 'Y':
        webbrowser.open(link)
    elif ans == 'Q':
        break
