import pypdf
PDF_FILENAME = 'Recursion_Chapter1.pdf'

reader = pypdf.PdfReader(PDF_FILENAME)
image_num = 0 # ❶
for i, page in enumerate(reader.pages): # ❷
    print(f'Reading page {i+1} - {len(page.images)} images found...')
    try:
        for image in page.images: # ❸
            with open(f'{image_num}_page{i+1}_{image.name}', 'wb') as file: # ❹
                file.write(image.data) # ❺
            print(f'Wrote {image_num}_page{i+1}_{image.name}...')
            image_num += 1 # ❻
    except Exception as exc:
        print(f'Skipped page {i+1} due to error: {exc}') # ❼
