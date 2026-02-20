# 演習プログラム 17.5.1  PDFファイルを暗号化
# カレントディレクトリ以下のすべてのPDFファイルを暗号化する

import os
import sys
import pypdf

def encrypt_pdf_file(src, enc, password):
    """ PDFファイルを暗号化する
        src=元のPDFファイル名、enc=暗号化PDFファイル名、passwrd=パスワード
        成功すればTrue、エラーならFalseを返す
    """
    print('暗号化中：', src)

    # PDFファイルを開く
    reader = pypdf.PdfReader(src)
    # 暗号化済みならエラー
    if reader.is_encrypted:
        print('エラー：すでに暗号化されています。', src)
        reader.close()
        return False

    # 新規のPDF文書
    writer = pypdf.PdfWriter(clone_from=reader)
 
    # PDFファイルを保存
    writer.encrypt(password, algorithm="AES-256")
    writer.write(enc)
    writer.close()
    print('暗号化済：', enc)
    return True


def verify_pdf_file(src, enc, password):
    """ 暗号化PDFファイルを照合する。
        src=元のPDFファイル名、enc=暗号化PDFファイル名、passwrd=パスワード
        成功すればTrue、エラーならFalseを返す
    """
    print('検証中：', enc)

    # 暗号化PDFファイルを開く
    enc_reader = pypdf.PdfReader(enc)

    # 暗号化されていなければエラー
    if not enc_reader.is_encrypted:
        print('エラー：暗号化されていません。', enc)
        enc_reader.close()
        return False

    # パスワードを用いて暗号解除
    if not enc_reader.decrypt(password):
        print('エラー: 暗号を解除できません。', password)
        enc_reader.close()
        return False

    # 元ファイルを開く
    src_reader = pypdf.PdfReader(src)

    # ページ数が一致しなければエラー
    if len(src_reader.pages) != len(enc_reader.pages):
        print('エラー：ページ数が異なります。', src, enc)
        enc_reader.close()
        src_reader.close()
        return False

    # 内容が一致しなければエラー
    for src_page, enc_page in zip(src_reader.pages, enc_reader.pages):
        src_text = src_page.extract_text()
        enc_text = enc_page.extract_text()
        if src_text != enc_text:
            print('エラー：ページ内容が異なります。', src, enc)
            enc_reader.close()
            src_reader.close()
            return False

    enc_reader.close()
    src_reader.close()
    return True


def walk_encrypt_pdf_files(folder, password):
    """ 指定したフォルダ以下のすべてのPDFファイルを暗号化する。
        folder=開始フォルダ、password=パスワード
    """

    for foldername, subfolders, filenames in os.walk(folder):
        for filename in filenames:
            # PDFファイルでなければスキップ
            if not filename.lower().endswith('.pdf'):
                continue
            # 暗号化済みPDFファイルであればスキップ
            if filename.lower().endswith('_encrypted.pdf'):
                continue

            # ファイル名を src.pdf -> src_encrypted.pdf とする
            new_filename = filename[:-4] + '_encrypted.pdf'

            filename = os.path.join(foldername, filename)
            new_filename = os.path.join(foldername, new_filename)

            # 暗号化し、照合に成功したら、元ファイルを消す
            if encrypt_pdf_file(filename, new_filename, password) \
               and verify_pdf_file(filename, new_filename, password):
                print('削除中：', filename)
                os.unlink(filename)


if len(sys.argv) < 2:
    sys.exit('Usage: python encryptpdf.py password')

password = sys.argv[1]
walk_encrypt_pdf_files('./', password)
