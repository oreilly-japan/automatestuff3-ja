today_is_opposite_day = True

# today_is_opposite_day に基づき、say_it_is_opposite_day を設定
if today_is_opposite_day == True: # ❶
    say_it_is_opposite_day = True
else:
    say_it_is_opposite_day = False

# 今日が反対の日なら、toggle say_it_is_opposite_dayを反転
if today_is_opposite_day == True:
    say_it_is_opposite_day = not say_it_is_opposite_day # ❷

# 今日は何の日かを言う
if say_it_is_opposite_day == True:
    print('今日は反対の日です。')
else:
    print('今日は反対の日ではありません。')
