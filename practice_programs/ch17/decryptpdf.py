# 演習プログラム 17.5.1  PDFファイルを暗号化
# カレントディレクトリ以下のすべてのPDFファイルを復号する

import os
import sys
import pypdf

def decrypt_pdf_file(enc, dst, password):
    enc_reader = pypdf.PdfReader(enc)
    if not enc_reader.is_encrypted:
        print('暗号化されていません：', enc)
        enc_reader.close()
        return True

    if not enc_reader.decrypt(password):
        print('エラー：パスワードが間違っています。スキップします。', enc)
        return False
    
    print('暗号解除中：', enc, '->', dst)
    dst_writer = pypdf.PdfWriter()
    dst_writer.append(enc_reader)
    dst_writer.write(dst)
    dst_writer.close()
    enc_reader.close()
    return True


def walk_decrypt_pdf_files(folder, password):
    for foldername, subfolders, filenames in os.walk(folder):
        for filename in filenames:
            if not filename.lower().endswith('.pdf'):
                continue
            new_filename = filename.replace('encrypted', 'decrypted')
            if new_filename == filename:
                new_filename = new_filename[:-4] + '_decrypted.pdf'

            filename = os.path.join(foldername, filename)
            new_filename = os.path.join(foldername, new_filename)

            decrypt_pdf_file(filename, new_filename, password)


if len(sys.argv) < 2:
    sys.exit('Usage: python decryptpdf.py password')

password = sys.argv[1]
walk_decrypt_pdf_files('./', password)
