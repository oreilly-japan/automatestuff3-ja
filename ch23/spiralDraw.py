import pyautogui
pyautogui.sleep(5) # ❶
pyautogui.click()  # ❷お絵かきアプリをクリックしてフォーカスする 
distance = 300
change = 20
while distance > 0:
    pyautogui.drag(distance, 0, duration=0.2)   # ❸右へドラッグ
    distance = distance - change  # ❹
    pyautogui.drag(0, distance, duration=0.2)   # ❺下へドラッグ
    pyautogui.drag(-distance, 0, duration=0.2)  # ❻左へドラッグ
    distance = distance - change
    pyautogui.drag(0, -distance, duration=0.2)  # 上へドラッグ
