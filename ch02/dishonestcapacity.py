print('宣伝の単位（TBかGB）を入力してください')
unit = input('>')

# 宣伝されている容量がいつわっている容量を計算
if unit == 'TB' or unit == 'tb':
    discrepancy = 1000000000000 / 1099511627776
elif unit == 'GB' or unit == 'gb':
    discrepancy = 1000000000 / 1073741824
else:
    import sys
    sys.exit('TBかGBを入力してください')

print('宣伝されている容量を入力してください')
advertised_capacity = input('>')
advertised_capacity = float(advertised_capacity)

# 本当の容量を計算し、1/100の桁で丸め、
# 文字列に変換して結合できるようにする
real_capacity = str(round(advertised_capacity * discrepancy, 2))

print('本当の容量は' + real_capacity + ' ' + unit)
