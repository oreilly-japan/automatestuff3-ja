# CSVファイルからヘッダー行を削除する
import csv, os

os.makedirs('headerRemoved', exist_ok=True)

# カレントディレクトリの全ファイルをループする
for csv_filename in os.listdir('.'):
    if not csv_filename.endswith('.csv'):
        continue  # CSVファイルでなければスキップ ❶

    print('Removing header from ' + csv_filename + '...')

    # CSVファイルを読み込む（最初の行をスキップする） 
    csv_rows = []
    csv_file_obj = open(csv_filename)
    reader_obj = csv.reader(csv_file_obj)
    for row in reader_obj:
        if reader_obj.line_num == 1:
            continue   # 最初の行をスキップする 
        csv_rows.append(row)
    csv_file_obj.close()

    # CSVファイルを書き込む
    csv_file_obj = open(os.path.join('headerRemoved', csv_filename), 'w', 
                 newline='')
    csv_writer = csv.writer(csv_file_obj)
    for row in csv_rows:
        csv_writer.writerow(row)
    csv_file_obj.close()

