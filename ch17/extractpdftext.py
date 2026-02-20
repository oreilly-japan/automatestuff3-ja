import pypdf
import pdfminer.high_level

PDF_FILENAME = 'Recursion_Chapter1.pdf'
TEXT_FILENAME = 'recursion.txt'

text = ''
try:
    reader = pypdf.PdfReader(PDF_FILENAME)
    for page in reader.pages: # ❶
        text += page.extract_text() # ❷
except Exception:
    text = pdfminer.high_level.extract_text(PDF_FILENAME) # ❸
with open(TEXT_FILENAME, 'w', encoding='utf-8') as file_obj:
    file_obj.write(text) # ❹
