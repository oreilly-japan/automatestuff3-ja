# backup_to_zip.py - フォルダ全体を連番付きZIPファイルにコピーする

import zipfile, os
from pathlib import Path

def backup_to_zip(folder):
    # フォルダ全体をZIPファイルにバックアップする
    folder = Path(folder) # folderを文字列でなくPathオブジェクトにする

    # 既存のファイル名からファイル名の連番を決める
    number = 1 # ❶
    while True: # ❷
        zip_filename = Path(folder.parts[-1] + '_' + str(number) + '.zip')
        if not zip_filename.exists():
            break
        number = number + 1

    # ZIPファイルを作成する 
    print(f'Creating {zip_filename}...')
    backup_zip = zipfile.ZipFile(zip_filename, 'w')

    # フォルダのツリーを渡り歩いてその中のファイルを追加・圧縮する 
    for folder_name, subfolders, filenames in os.walk(folder): # ❶
        folder_name = Path(folder_name)
        print(f'Adding files in folder {folder_name}...')
        # 現在のフォルダ内の全ファイルをZIPファイルに追加する 
        for filename in filenames: # ❷
            print(f'Adding file {filename}...')
            backup_zip.write(folder_name / filename)
    backup_zip.close()
    print('Done.')

backup_to_zip(Path.home() / 'spam')
