"""README şeması. Python 3, Pillow ve DejaVu Sans yazı tipleri gerekir."""
from functools import lru_cache
from pathlib import Path
from math import sin, pi
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / 'assets'
W, H, S = 900, 650, 2
BG, INK, MUTED = '#0d1721', '#f1f6fa', '#b4c4d4'
MINT, GOLD, TRACK = '#66e7c1', '#ffd089', '#42586b'
NODES = [(157, 194), (450, 194), (743, 194),
         (743, 413), (450, 413), (157, 413)]
NAMES = ['Video', 'Kesit', 'Risale\nDoğrulama', 'Senaryo',
         'Stok Video\nÜretme', 'Dikey Kurgu']
STEPS = ['Ders kaydını ve hedef süreyi belirle.',
         'Tek başına anlaşılır bir bölüm seç.',
         'Alıntıyı kaynak metinle karşılaştır.',
         'Sahneleri ve ses akışını planla.',
         'Gerekirse lisanslı görüntü seç.',
         'Görüntü, ses ve altyazıyı birleştir.',
         'MP4 ve SRT dosyalarını kontrol et.']


@lru_cache(None)
def font(size):
    return ImageFont.truetype('DejaVuSans-Bold.ttf', size*S)


def frame(step, t):
    image = Image.new('RGB', (W*S, H*S), BG)
    d = ImageDraw.Draw(image)

    def rect(x, y, w, h, r, fill, edge=None, width=2):
        d.rounded_rectangle((x*S, y*S, (x+w)*S, (y+h)*S), r*S,
                            fill, edge, width*S)

    def dot(x, y, r, color):
        d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), color)

    def line(points, color, width=4):
        d.line([(x*S, y*S) for x, y in points], color, width*S, joint='curve')

    def label(x, y, text, size, color=INK, anchor='mm'):
        d.text((x*S, y*S), text, font=font(size), fill=color, anchor=anchor)

    for x in range(10, W, 22):
        for y in range(10, H, 22):
            dot(x, y, 1, '#203040')
    label(35, 51, 'Dersten dikey videoya', 40, INK, 'lm')
    for j in range(6):
        rect(665+j*34, 48, 26, 7, 3, MINT if j <= step else TRACK)
    for i, ((a, b), (x, y)) in enumerate(zip(NODES, NODES[1:])):
        dx, dy = (x-a)/293, (y-b)/219
        start = a+dx*120, b+dy*85
        end = x-dx*124, y-dy*89
        c = MINT if i < step else TRACK
        line([start, end], c)
        line([(end[0]-dx*9-dy*8, end[1]-dy*9+dx*8), end,
              (end[0]-dx*9+dy*8, end[1]-dy*9-dx*8)], c)
        if i == step and t >= .55:
            u = (t-.55)/.45
            point = tuple(k+(l-k)*u for k, l in zip(start, end))
            line([start, point], GOLD)
            dot(*point, 6, GOLD)

    for i, (x, y) in enumerate(NODES):
        active = i == step
        c = GOLD if active else MINT if i < step else MUTED
        rect(x-121, y-86, 242, 172, 22, '#2e2b27' if active else '#162635',
             c if i <= step else '#34495b', 3 if active else 2)
        label(x-90, y-58, f'{i+1:02}', 19, c)
        if i < step:
            line([(x+80, y-58), (x+86, y-52), (x+98, y-66)], MINT)
        elif active:
            dot(x+89, y-59, 5+2*sin(pi*t), GOLD)
        v = y-32
        if i == 0:
            rect(x-32, v-22, 64, 44, 8, None, c, 4)
            d.polygon([((x+u)*S, (v+w)*S) for u,w in [(-7,-12),(12,0),(-7,12)]], c)
        elif i == 1:
            for k,h in enumerate([8,14,22,10,19,24,13,7,15]):
                z = x+8*(k-4)
                r = h*(1+.22*sin(4*pi*t+k) if active else 1)
                rect(z-2, v-r, 4, 2*r, 2, c)
        elif i == 2:
            for side in (-1,1):
                line([(x,v-16),(x+side*15,v-21),(x+side*33,v-21),
                      (x+side*33,v+17),(x+side*15,v+17),(x,v+23),(x,v-16)],c)
            line([(x+8,v-1),(x+14,v+5),(x+26,v-9)],c)
        elif i == 3:
            rect(x-22,v-26,44,52,6,None,c,4)
            for j in range(3):
                line([(x-13,v-12+j*12),(x+(6 if j==2 else 13),v-12+j*12)],c,3)
        elif i == 4:
            rect(x-32,v-22,64,44,6,None,c,4)
            line([(x-30,v+14),(x-10,v-6),(x+1,v+5),(x+10,v-4),(x+30,v+15)],c)
            dot(x+16,v-12,4,c)
        else:
            for j, (offset,length) in enumerate([(-32,47),(-15,46),(-30,35)]):
                rect(x+offset,v-19+j*15,length,9,3,c)
            z = x+(t*54-27 if active else 0)
            line([(z,v-26),(z,v+26)],INK,3)
        rows = NAMES[i].splitlines()
        for j, row in enumerate(rows):
            label(x, y+34+(j-(len(rows)-1)/2)*33, row, 30 if i != 5 else 29)

    rect(36, 528, 828, 94, 22, '#203644')
    rect(54, 546, 100, 58, 14, GOLD if step < 6 else MINT)
    label(104,575, f'{step+1}/6' if step < 6 else 'SON', 26, BG)
    label(177,575,STEPS[step],32,INK,'lm')
    return image.resize((W,H),Image.Resampling.LANCZOS)


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    still = frame(6,0)
    still.save(OUT / 'akis.png', optimize=True)
    palette = Image.new('RGB',(W,H*2))
    palette.paste(still)
    palette.paste(frame(0,0),(0,H))
    palette = palette.quantize(128)
    frames = [frame(i,j/15).quantize(palette=palette,dither=0)
              for i in range(6) for j in range(16)]
    frames.append(still.quantize(palette=palette,dither=0))
    frames[0].save(OUT / 'akis.gif',save_all=True,append_images=frames[1:],
                   loop=0,duration=[120]*96+[2400],disposal=1,optimize=False)
