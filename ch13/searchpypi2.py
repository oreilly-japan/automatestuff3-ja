# searchpypi2.py - pypiの検索結果をいくつか開く
import requests, sys, webbrowser, bs4, re

# 検索キー
key = '-'.join(sys.argv[1:])

print('Searching...')

# 全パッケージリストを取得する
res = requests.get('https://pypi.org/simple/',
        headers={'Accept': 'application/vnd.pypi.simple.v1+html'})
res.raise_for_status()

# 検索結果のリンクを取得する（メモリーを1GB以上使うので注意）
soup = bs4.BeautifulSoup(res.text, 'html.parser') 
link_elems = soup.find_all(href=re.compile(key, re.I))

# 最大最初の5つまでブラウザのタブで開く 
num_open = min(5, len(link_elems)) 
for i in range(num_open):
    path = link_elems[i].get('href').replace('simple', 'project')
    url_to_open = 'https://pypi.org' + path
    print('Opening', url_to_open) 
    webbrowser.open(url_to_open)
    
