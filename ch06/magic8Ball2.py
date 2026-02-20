import random

messages = [
    '確かにそうだ',
    '間違いなくそうだ',
    'はい',
    'なんとも。もういちどやってみて',
    'あとでもう一度きいてみて',
    '集中してもう一度きいてみて',
    '私の答えはノーです',
    '見通しはそれほどよくない',
    'とても疑わしい'
]

print('「はい」か「いいえ」で答える質問をしてください:')
input('>')
print(messages[random.randint(0, len(messages) - 1)])
#print(random.choice(messages))
