# 演習プログラム 16.14.2  料理材料データベース

import sqlite3

conn = sqlite3.connect('meal.db', isolation_level=None)

conn.execute('PRAGMA foreign_keys = ON')
conn.execute('CREATE TABLE IF NOT EXISTS meals (name TEXT PRIMARY KEY) STRICT')
conn.execute('''
  CREATE TABLE IF NOT EXISTS ingredients (
    name TEXT,
    meal_name TEXT,
    FOREIGN KEY(meal_name) REFERENCES meals(name)
  ) STRICT
''')

while True:
    try:
        cmd = input('>')
        if cmd == 'quit':
            break
        if ':' in cmd:
            # 料理を登録
            meal, ing = cmd.split(':')
            ings = ing.split(',')

            conn.execute('BEGIN')
            conn.execute('INSERT INTO meals VALUES (?)', [meal])

            for ing in ings:
                conn.execute('INSERT INTO ingredients VALUES (?, ?)',
                             [ing, meal])

            conn.execute('COMMIT')
            print(f'Meal added: {meal}')
        else:
            # 料理を検索
            ings = conn.execute('SELECT name from ingredients WHERE meal_name=?', [cmd]).fetchall()
            if ings:
                print(f'Ingredients of {cmd}:')
                for ing in ings:
                    print(' ', ing[0])
                continue

            # 材料を検索
            meals = conn.execute('SELECT meal_name from ingredients WHERE name=?', [cmd]).fetchall()
            if meals:
                print(f'Meals that use {cmd}:')
                for meal in meals:
                    print(' ', meal[0])

    except KeyboardInterrupt:
        break

    except Exception as e:
        print('Error:', e)
