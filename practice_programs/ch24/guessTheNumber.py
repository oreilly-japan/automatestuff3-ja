# 演習プログラム 24.7.1  音声付き数当てゲーム
import random
import pyttsx3

engine = pyttsx3.init()

def speak(s):
    print(s)
    engine.say(s)
    engine.runAndWait()

    
secret_number = random.randint(1, 20)
speak('1から20までの数を当ててください。')

# 6回聞く
for guesses_taken in range(1, 7):
    speak('数を入力してください。')
    guess = int(input('>'))

    if guess < secret_number:
        speak(f'あなたの推定した値{guess}は小さいです。')
    elif guess > secret_number:
        speak(f'あなたの推定した値{guess}は大きいです。')
    else:
        break # 当たり！

if guess == secret_number:
    speak('当たり！' + str(guesses_taken) + '回で当たりました！')
else:
    speak('残念。正解は' + str(secret_number) + 'でした。')
