import pyttsx3
engine = pyttsx3.init()
engine.say('こんにちは、ごきげんいかが？')
engine.runAndWait()  # コンピュータが話す
feeling = input('>')
engine.say('そうですね。私も ' + feeling + ' と感じます。')
engine.runAndWait()  # コンピュータがもう一度話す
