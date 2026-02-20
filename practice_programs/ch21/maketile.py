# 演習プログラム 21.8.1  タイルメーカー

import random
from PIL import Image

def make_tile(filename, col, row):
    image = Image.open(filename)
    w, h = image.size
    tile = Image.new('RGB', (w * col, h * row), 'white')
    for i in range(row):
        for j in range(col):
            r = random.randint(0, 3)
            if r == 0:
                tile.paste(image, (w * j, h * i))
            elif r == 1:
                tile.paste(image.transpose(Image.FLIP_LEFT_RIGHT), (w * j, h * i))
            elif r == 2:
                tile.paste(image.transpose(Image.FLIP_TOP_BOTTOM), (w * j, h * i))
            else:
                tile.paste(image.rotate(180), (w * j, h * i))

    return tile

if __name__ == '__main__':
    t = make_tile('tile.jpg', 10, 6)
    t.save('tiled.jpg')
