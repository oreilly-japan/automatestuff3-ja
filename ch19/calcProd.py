# 10万回掛け算するのにかかる時間を測る
import time
def calculate_product(): # ❶
    # 1から10万までの積を計算する
    product = 1
    for i in range(1, 100001):
        product = product * i
    return product

start_time = time.time() # ❷
result = calculate_product()
end_time = time.time() # ❸
print(f'It took {end_time - start_time} seconds to calculate.') # ❹
