"""Render the public workflow. Python 3.10+, Pillow, DejaVu Sans and FFmpeg."""
from pathlib import Path
from functools import lru_cache
from math import sin, cos, pi
import subprocess
import json
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
W, H = 1000, 790
FPS, SECS = 12, 6
BG, PANEL, EDGE = '#0a1321', '#142439', '#334c62'
INK, MUTED = '#f1f7ff', '#adc2d8'
MINT, GOLD, BLUE, ROSE = '#6ceac6', '#ffcd81', '#94baff', '#ff9892'
# Agent, chapter, file or action, explanation, guardrail
CH = [
 ('Video','Yapım kaydı','project.json','Hedef süre, ses tercihi ve kaynak aynı kayda bağlanır.','Devam ederken son onaylı sürümü aç.'),
 ('Video','Kaynak hangi yoldan gelir?','Kaynak seçimi','Kayıt, kitap ve özgün metin farklı adımlardan geçer.','Özgün metni kitaptan alıntı gibi sunma.'),
 ('Kesit','Dersin içinden tek bölüm','SECIM.json  +  kesit.mp3','Başlangıç ve bitişi dinle. Dökümü aynı aralığa bağla.','Hece kesildiyse sınırı düzelt ve tekrar dinle.'),
 ('Risale Doğrulama','Duyulan söz ve basılı metin','tags.json  +  sources.md','Satırı baskıyla karşılaştır. Açıklamayı alıntıdan ayır.','Belirsiz sözü çıkar veya Kesit’e geri gönder.'),
 ('Senaryo','İlk üç saniyenin sınanması','openings.json','Üç açılışı anlam, merak ve süre açısından karşılaştır.','Doğrulanmış alıntının sözcüklerini değiştirme.'),
 ('Senaryo','Sözden sahneye','shotlist.json  +  sound_plan.md','Her repliği kaynak satırına ve film zamanına bağla.','Anlatım uzarsa sahne sürelerini yeniden ölç.'),
 ('Video','Her sahneye uygun görüntü','Görüntü seçimi','Her sahne için bir yol seç. Hepsi aynı kurguya gider.','Ücretli işlem ve dışa yükleme için izin al.'),
 ('Video','İlk ve son kare','visual.json  ·  9:16','Codex kareleri hazırlar. Hydrogen sürekliliği inceler.','Mekân veya karakter değişirse o kareyi düzelt.'),
 ('Video','Flow ile hareketli çekim','Klip kaydı','İki onaylı kareyi yükle. Çekimi tek kez başlat.','Bağlantı koparsa yeniden göndermeden işi kontrol et.'),
 ('Stok Video Üretme','Stok görüntü denetimi','HANDOFF.json','Kimlik ve dosya özetini arşivle karşılaştır. Lisansı oku.','Tekrar eden veya izni belirsiz klibi ele.'),
 ('Dikey Kurgu','Dikey film ve altyazı','Claude Code  +  HyperFrames','Klibi 9:16 kadraja al. Altyazıyı konuşmayla eşleştir.','Yazı taşıyorsa satırı böl ve yeniden izle.'),
 ('Dikey Kurgu','Üç ayrı ses katmanı','Konuşma  +  müzik  +  ortam','Özgün ses veya izinli ElevenLabs anlatımı kullan.','Konuşma sırasında müziği azalt. Geçişleri dinle.'),
 ('Video','Teslimden önce','MP4  +  SRT','Dosyayı aç. Süre, boyut, ses ve görüntüyü denetle.','Sorun varsa yalnız ilgili aşamayı yeniden aç.'),
 ('Video','Revizyon nereye döner?','Yeni sürüm','Değişen bölümü ve komşu geçişleri tekrar kontrol et.','Teslimi doğrula. Yayın kararını kullanıcı verir.'),
]


@lru_cache(None)
def font(n, bold=True):
    return ImageFont.truetype('DejaVuSans' + ('-Bold' if bold else '') + '.ttf', n)


def frame(i, t):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    agent, title, file, summary, rule = CH[i]

    def txt(x,y,s,n=32,c=INK,align='mm',width=940,b=True):
        while font(n,b).getlength(s)>width:
            n -= 1
        d.text((x,y),s,font=font(n,b),fill=c,anchor=align)

    def box(x,y,w,h,fill=PANEL,edge=None,r=18):
        d.rounded_rectangle((x,y,x+w,y+h),r,fill,edge,3)

    def line(points,c=EDGE,w=5):
        d.line(points,c,width=w,joint='curve')

    def dot(x,y,r,c):
        d.ellipse((x-r,y-r,x+r,y+r),c)

    def arrow(x,y,z,q=0,c=MINT):
        end = q or y
        if end==y:
            line([(x,y),(z,y)],c,4)
            line([(z-10,y-10),(z,y),(z-10,y+10)],c,4)
        else:
            line([(x,y),(x,end)],c,4)
            line([(x-9,end-10),(x,end),(x+9,end-10)],c,4)
        u = min(1,t*1.15)
        dot(x+(z-x)*u,y+(end-y)*u,7,GOLD)

    def node(x,y,w,s,c=EDGE,h=82,n=32):
        box(x,y,w,h,'#193644' if c==MINT else PANEL,c)
        txt(x+w/2,y+h/2,s,n,INK,width=w-20)

    phase = min(2,int(t*3.35))
    def rows(table):
        for j,(a,b) in enumerate(table):
            y = 214+j*113
            c = GOLD if phase==j else MINT if phase>j else EDGE
            node(45,y,335,a,c,90)
            arrow(388,y+45,478,c=c)
            node(490,y,465,b,c,90)

    def wave(x,y,w,h,c):
        for k in range(0,w,7):
            a = 0.1+0.85*abs(sin(k*.091)*cos(k*.024)*sin(k*.49))
            line([(x+k,y-h*a),(x+k,y+h*a)],c,4)

    def plant(x,y,w,h,u):
        # Original storyboard for the seed example in examples/shotlist.json
        box(x,y,w,h,'#23455a',None,16)
        dot(x+w*.73,y+h*.20,w*.095,GOLD)
        d.polygon([(x,y+h*.63),(x+w*.25,y+h*.42),(x+w*.67,y+h*.64),
                   (x+w,y+h*.45),(x+w,y+h*.87),(x,y+h*.87)],'#336474')
        box(x,y+h*.73,w,h*.27,'#82624a',None,14)
        cx,cy = x+w*.5,y+h*.78
        dot(cx,cy,w*.045,GOLD)
        v = cy-h*.43*u
        line([(cx,cy),(cx,v)],MINT,5)
        for side in [-1,1]:
            d.ellipse(sorted_box(cx,v,cx+side*w*.24*u,v-h*.11*u),MINT)

    def sorted_box(x,y,a,b):
        return (min(x,a),min(y,b),max(x,a),max(y,b))

    for j in range(len(CH)):
        box(40+j*66,28,59,7,MINT if j<i else GOLD if j==i else EDGE,None,3)
    txt(40,86,agent,36,MINT,'lm')
    txt(957,86,f'{i+1:02} / {len(CH)}',30,MUTED,'rm')
    txt(40,150,title,47,INK,'lm',920)
    for x in range(40,970,24):
        for y in range(208,545,24):
            dot(x,y,1,'#223850')
    if i==0:
        txt(500,237,'ÖRNEK YAPIM   /   DERS 01',28,MUTED)
        for j,(a,b) in enumerate([('Süre','30–40 sn'),('Kadraj','9:16'),('Ses','Özgün')]):
            x = 45+j*310
            box(x,288,290,151,PANEL,MINT if j<=phase else EDGE)
            txt(x+145,330,a,29,MUTED)
            txt(x+145,391,b,42,GOLD)
        txt(500,502,'Kaynak  →  sürüm  →  görev dağılımı',34)
    elif i==1:
        rows([('Ders kaydı','Kesit ve doğrulama'),('Kitaptan okuma','Baskıyla karşılaştır'),('Özgün metin','Doğrudan Senaryo')])
    elif i==2:
        txt(45,243,'Ders zamanı',32,MUTED,'lm')
        txt(950,243,'01:12 – 01:48',34,GOLD,'rm')
        wave(54,357,890,90,EDGE)
        box(230,278,540,158,'#133c43',MINT,12)
        wave(245,357,510,74,MINT)
        x=235+530*min(1,t*1.23)
        line([(x,271),(x,445)],GOLD,5)
        txt(230,476,'00:00',30)
        txt(770,476,'00:36',30)
        txt(500,516,'Kesit zamanı',29,MUTED)
    elif i==3:
        rows([('Duyulan söz','Ses ve zaman kodu'),('Matbu alıntı','Eser, baskı, sayfa'),('Kararsız duyum','Senaryoya alma')])
    elif i==4:
        for j,(a,b) in enumerate([('A','Soru'),('B','Sahne'),('C','Merak')]):
            x=45+j*310
            box(x,223,289,165,PANEL,GOLD if j==phase and t<.8 else MINT if t>=.8 and j==1 else EDGE)
            txt(x+145,272,a,42,GOLD)
            txt(x+145,341,b,37)
        txt(500,442,'0–3 sn   ·   Bağımsız inceleme',33,MUTED)
        txt(500,507,'Örnek seçim   →   B',37,MINT if t>.7 else MUTED)
    elif i==5:
        txt(45,239,'Örnek film  /  36 saniye',33,MUTED,'lm')
        for j,(x,w,a,b) in enumerate([(50,196,'Giriş','0–8'),(250,420,'Anlatım','8–25'),(674,276,'Kapanış','25–36')]):
            box(x,296,w,95,[BLUE,MINT,GOLD][j])
            txt(x+w/2,343,a,33,BG)
            txt(x+w/2,433,b+' sn',28)
        wave(55,497,887,37,MUTED)
        x=50+900*t
        line([(x,275),(x,533)],INK,4)
    elif i==6:
        rows([('Yeni çekim','Kareler → Flow'),('Stok video','Arşiv ve lisans'),('Kendi klibin','Doğrudan kurgu')])
    elif i==7:
        plant(76,208,153,272,.12)
        plant(775,208,153,272,1)
        arrow(250,336,347)
        arrow(653,336,748)
        txt(500,296,'Aynı mekân',34)
        txt(500,349,'Aynı karakter',34)
        txt(500,408,'Süreklilik',34,MINT)
        txt(151,519,'İlk kare',30)
        txt(851,519,'Son kare',30)
    elif i==8:
        plant(66,210,180,320,min(1,t*1.3))
        for j,s in enumerate(['Çekimi kaydet','Klip kimliğini eşleştir','Baş, orta ve sonu izle']):
            node(310,215+111*j,635,s,MINT if j<=phase else EDGE,88,35)
    elif i==9:
        rows([('Arşiv taraması','Kaynak ve klip kimliği'),('Lisans kontrolü','İzin ve kullanım koşulu'),('Kadraj kontrolü','9:16 kırpma ve filigran')])
    elif i==10:
        plant(66,210,180,320,.8)
        box(78,391,156,74,BG,None,8)
        txt(156,412,'İki küçük',23)
        txt(156,443,'yaprak',25,GOLD if t>.36 else INK)
        for j,(name,blocks) in enumerate([('Klip',[.32,.23,.45]),('Yazı',[.19,.37,.44]),('Ses',[.65,.35])]):
            y=242+103*j
            txt(300,y+25,name,31,MUTED,'lm')
            x=404
            for size in blocks:
                box(x,y,535*size-6,53,[BLUE,GOLD,MINT][j],None,8)
                x+=535*size
        x=404+528*t
        line([(x,217),(x,527)],INK,4)
        dot(x,217,8,INK)
    elif i==11:
        for j,name in enumerate(['Konuşma','Müzik','Ortam']):
            y=264+110*j
            txt(48,y,name,32,INK,'lm')
            for k in range(0,668,7):
                speaking = 80<k<315 or 418<k<622
                h=[43 if speaking else 3,14 if speaking else 37,12][j]
                v=h*(.17+.8*abs(sin(k*.069+j)*cos(k*.65)))
                line([(280+k,y-v),(280+k,y+v)],[MINT,GOLD,BLUE][j],4)
        x=280+t*667
        line([(x,211),(x,530)],INK,4)
    elif i==12:
        for j,s in enumerate(['MP4 açılıyor mu?', 'Ses ve yazı eşleşiyor mu?', 'Boyut sınıra uyuyor mu?']):
            y=218+110*j
            node(45,y,650,s,MINT if j<=phase else EDGE,85,33)
            txt(833,y+42,'✓' if j<=phase else '···',52,MINT if j<=phase else MUTED)
    elif i==13:
        rows([('Sadece müzik','Görüntüyü koru'),('Yeni çekim','Komşu planları izle'),('Kaynak değişti','Tekrar doğrula')])
    box(28,567,944,200,PANEL)
    txt(54,608,file,30,MINT,'lm',892)
    txt(54,666,summary,35,INK,'lm',890)
    txt(54,724,rule,33,GOLD,'lm',890)
    return im


def render():
    OUT.mkdir(exist_ok=True)
    stills = [frame(i,.88) for i in range(len(CH))]
    samples = Image.new('RGB',(250,198*len(CH)))
    for i,img in enumerate(stills):
        samples.paste(img.resize((250,198)),(0,i*198))
    pal = samples.quantize(128)
    frames, durations = [], []
    cmd = ['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24',
           '-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-c:v','libx264',
           '-threads','2','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',
           '-movflags','+faststart',str(OUT/'akis.mp4')]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i in range(len(CH)):
            prev = None
            for j in range(FPS*SECS):
                t = min(1,j/(FPS*5))
                img = frame(i,t)
                proc.stdin.write(img.tobytes())
                if j%3==0:
                    f = img.resize((800,632),Image.Resampling.LANCZOS).quantize(palette=pal,dither=0)
                    raw = f.tobytes()
                    if raw == prev:
                        durations[-1] += 250
                    else:
                        frames.append(f)
                        durations.append(250)
                    prev=raw
        proc.stdin.close()
    if proc.returncode:
        raise RuntimeError('FFmpeg')
    frames[0].save(OUT/'akis.gif',save_all=True,append_images=frames[1:],loop=0,
                   duration=durations,disposal=1,optimize=False)
    page = (ROOT/'tools/player.html').read_text()
    (OUT/'akis.html').write_text(page.replace('/*CHAPTERS*/',json.dumps(CH,ensure_ascii=False))
                                 .replace('/*SECONDS*/',str(SECS)))


if __name__=='__main__':
    if '--preview' in sys.argv:
        grid=Image.new('RGB',(1200,7*316))
        for i in range(len(CH)):
            grid.paste(frame(i,.61).resize((400,316)),(400*(i%3),316*(i//3)))
        grid.crop((0,0,1200,1580)).save('/tmp/ob-detail.png')
    else:
        render()
