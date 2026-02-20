import time
from myntfy import print

print('こんにちは')
print('すぐに通知', flush=True)
print('3秒待つ')
time.sleep(3)
print('おかえりなさい。')
