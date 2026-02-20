# 演習プログラム 24.7.2  『99 Bottles of Beer』を歌う

import pyttsx3

engine = pyttsx3.init()

# 英語話者を選択
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(s):
    print(s)
    engine.say(s)
    engine.runAndWait()

def sing(n):
    speak(f'{n} bottles of beer on the wall,')
    speak(f'{n} bottles of beer,')
    speak('Take one down, pass it around,')
    if n > 1:
        speak(f'{n - 1} bottles of beer on the wall.')
    else:
        speak('No more bottles of beer on the wall.')
        
for n in range(99, 0, -1):
    sing(n)
    
