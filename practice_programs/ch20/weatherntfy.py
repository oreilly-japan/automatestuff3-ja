# 演習プログラム 20.5.1  傘のリマインダー

import requests
from playwright.sync_api import sync_playwright

TOPIC = '' # ntfyのトピック名を設定してください
assert TOPIC != '', 'ntfyのトピック名を設定してください'

def send_ntfy(message):
    """ntfyにメッセージを送る"""
    r = requests.post(f'https://ntfy.sh/{TOPIC}', message)
    r.raise_for_status()


def get_weather(area):
    """気象庁のサイトから全国の天気予報を取得し、
       areaの京の天気を返す
    """
    with sync_playwright() as playwright:
        browser = playwright.firefox.launch(headless=True, slow_mo=1000)
        page = browser.new_page()
        page.goto('https://www.jma.go.jp/bosai/forecast/')
        elms = page.locator('tr.contents-bold-top')
        for tr in elms.all():
            th = tr.locator('th').nth(0)
            if th.inner_text() != area:
                continue
            
            td = tr.locator('td').nth(0)
            return td.inner_text()

    return ''


if __name__ == '__main__':
    AREA = '東京'
    w = get_weather(AREA)
    print(f'{AREA}の天気は、{w}')
    if '雨' in w:
        send_ntfy('雨が降ります。傘を忘れずに')
