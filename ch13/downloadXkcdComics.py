# downloadXkcdComics.py - XKCDコミックをダウンロードする

import requests, os, bs4, time

url = 'https://xkcd.com'              # 開始URL
os.makedirs('xkcd', exist_ok=True)    # ./xkcdに保存する
num_downloads = 0
MAX_DOWNLOADS = 10
while not url.endswith('#') and num_downloads < MAX_DOWNLOADS:
    # ページをダウンロードする
    print(f'ページをダウンロード中 {url}...')
    res = requests.get(url) 
    res.raise_for_status() 

    soup = bs4.BeautifulSoup(res.text, 'html.parser') 

    # コミック画像のURLを見つける
    comic_elem = soup.select('#comic img') 
    if comic_elem == []: 
        print('コミック画像が見つかりませんでした。') 
    else: 
        comic_URL = 'https:' + comic_elem[0].get('src') 
        # 画像をダウンロードする
        print(f'画像をダウンロード中 {comic_URL}...') 
        res = requests.get(comic_URL) 
        res.raise_for_status() 

    # 画像を./xkcdに保存する
    image_file = open(os.path.join('xkcd', os.path.basename(comic_URL)), 
                          'wb') 
    for chunk in res.iter_content(100000): 
        image_file.write(chunk) 
    image_file.close() 

    # PrevボタンのURLを取得する 
    prev_link = soup.select('a[rel="prev"]')[0] 
    url = 'https://xkcd.com' + prev_link.get('href') 
    num_downloads += 1
    time.sleep(1)  # Webサーバーに負担をかけないように休む

print('完了')
