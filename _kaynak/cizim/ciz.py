# Çokobik Games logosu ve kamp sahnesinin parçaları. Çalıştır: python3 _kaynak/cizim/ciz.py (site klasöründen)
from PIL import Image, ImageDraw
import math, random
OUT = 'img/sahne/'
def C(h, a=255): h = h.lstrip('#'); return (int(h[:2],16), int(h[2:4],16), int(h[4:],16), a)
NIGHT = C('#160f2e')

# ---- alev: 8 karelik döngü, 5 renk ----
FL = [C('#c4262e'), C('#f0532d'), C('#ff8f2b'), C('#ffcf4a'), C('#fff6cf')]
def flame(w, h, n=8, seed=1, tongues=3):
    out = []
    for f in range(n):
        im = Image.new('RGBA', (w, h)); t = f/n*2*math.pi
        for y in range(h):
            k = 1-(y+.5)/h                      # 0 dip, 1 tepe
            for x in range(w):
                sway = math.sin(k*4.2-t+seed)*k*.16 + math.sin(k*8-2*t+seed*2)*k*.05
                u = (x+.5)/w*2-1-sway
                body = (1-k)**.62*(.45+.55*min(1, (k+.10)*3.4))
                lick = 1+.22*math.sin(u*tongues*3.1+2*t+seed)*k*2
                r = abs(u)/max(.001, body*.95*lick)
                heat = 1-r
                if heat <= 0: continue
                v = heat*(1.25-k*.9)
                im.putpixel((x, y), FL[0 if v<.12 else 1 if v<.32 else 2 if v<.52 else 3 if v<.78 else 4])
        d = ImageDraw.Draw(im)                   # kopan kıvılcımlar
        for s in range(2):
            p = ((f/n)+s*.5+seed*.13) % 1; sx = int(w*(.5+.28*math.sin(s*2.4+p*3))); sy = int(h*(.42-p*.42))
            if w > 14: d.point((sx, sy), FL[3 if p<.5 else 1])
        out.append(im)
    return out

# ---- logo ----
W, H, S = 20, 26, 7
def letter(ch):
    w = 9 if ch == 'I' else W
    m = Image.new('1', (w, H+(7 if ch == 'C' else 0))); d = ImageDraw.Draw(m)
    def R(x0, y0, x1, y1, v=1): d.rectangle((x0, y0, x1-1, y1-1), fill=v)
    def cut(x, y, dx, dy, n=3):
        for i in range(n):
            for j in range(n-i): m.putpixel((x+dx*j, y+dy*i), 0)
    if ch in 'CO':
        R(0,0,w,H); R(S,S-1,w-S,H-S+1,0)
        for a in ((0,0,1,1),(w-1,0,-1,1),(0,H-1,1,-1),(w-1,H-1,-1,-1)): cut(*a)
        for x,y in ((S,S-1),(w-S-1,S-1),(S,H-S),(w-S-1,H-S)): m.putpixel((x,y),1)
        if ch == 'C': R(w-S,S+3,w,H-S-3,0); R(8,H,14,H+4); R(6,H+3,14,H+6); m.putpixel((13,H+5),0)
    if ch == 'B':
        R(0,0,w-1,H); cut(w-2,0,-1,1); cut(w-1,H-1,-1,-1); R(w-1,14,w,H-3)
        R(S,S-2,w-S,10,0); R(S,15,w-S+0,H-S+2,0); R(w-1,11,w,14,0)
    if ch == 'K':
        R(0,0,S,H)
        for y in range(H):
            k = abs(y-12.5)//2*2; x = int(S-1+k*.55*1.0+ (0 if k>1 else 0)); R(max(S, x), y, min(w, x+S+2), y+1)
        R(S,10,S+3,16)
    if ch == 'I': R(0,0,w,H)
    return m
BAND = [(0,'#fff6cf'),(2,'#ffe07a'),(9,'#ffc53d'),(16,'#ff9f2e'),(22,'#f77a26')]
def fill(y):
    c = BAND[0][1]
    for a,b in BAND:
        if y >= a: c = b
    return C(c)
def logo(fr, games=True):
    word = 'COKOBIK'; ms = [letter(c) for c in word]; gap = 3
    tw = sum(m.width for m in ms)+gap*6; top = 21; ex = 5; w = tw+8; h = top+H+7+ex+5+(15 if games else 0)
    mask = Image.new('1', (w, h)); x = 4; pos = []
    for m in ms: mask.paste(1, (x, top), m); pos.append(x); x += m.width+gap
    side = Image.new('1', (w, h))
    for i in range(1, ex+1): side.paste(1, (0, i), mask)
    im = Image.new('RGBA', (w, h)); px = im.load(); a = mask.load(); b = side.load()
    solid = lambda X,Y: 0<=X<w and 0<=Y<h and (a[X,Y] or b[X,Y])
    for Y in range(h):
        for X in range(w):
            if a[X,Y]:
                c = fill(Y-top)
                nx = next((BA for BA in BAND if BA[0] == Y-top+1), None)
                if nx and nx[0] > 2 and X % 2 == 0: c = C(nx[1])          # tek sıra titrek geçiş
                if not (Y and a[X,Y-1]): c = C('#fffbe6')
                elif not (X and a[X-1,Y]): c = C('#fff0ae') if Y-top < 16 else C('#ffc56b')
                elif not a[X+1,Y] : c = C('#e8641f') if Y-top > 9 else C('#ffae35')
                px[X,Y] = c
            elif b[X,Y]:
                px[X,Y] = C('#b3282d') if (Y and a[X,Y-1]) or (Y>1 and a[X,Y-2]) or (Y>2 and a[X,Y-3]) else C('#7a1838')
            elif any(solid(X+i,Y+j) for i in (-2,-1,0,1,2) for j in (-2,-1,0,1,2) if abs(i)+abs(j) < 4): px[X,Y] = NIGHT
    # İ'nin noktası: alev
    fx = pos[5]+4-7; f = fr
    glow = Image.new('RGBA', (w, h))
    for yy in range(f.height):
        for xx in range(f.width):
            if f.getpixel((xx,yy))[3]:
                for i in (-1,0,1):
                    for j in (-1,0,1):
                        X,Y = fx+xx+i, yy+j+1
                        if 0<=X<w and 0<=Y<h: glow.putpixel((X,Y), NIGHT)
    im = Image.alpha_composite(im, glow); im.alpha_composite(f, (fx, 1))
    if games:
        G = {'G':['.####','##...','##...','##.##','##..#','##..#','.####'],'A':['.###.','##.##','##.##','##.##','#####','##.##','##.##'],
             'M':['##...##','###.###','#######','##.#.##','##...##','##...##','##...##'],'E':['#####','##...','##...','####.','##...','##...','#####'],'S':['.####','##...','##...','.###.','...##','...##','####.']}
        tot = sum(len(G[c][0]) for c in 'GAMES')+4*5; X0 = w-4-tot; Y0 = top+H+ex+6
        pts = []; X = X0
        for c in 'GAMES':
            for yy,row in enumerate(G[c]):
                for xx,ch in enumerate(row):
                    if ch == '#': pts.append((X+xx, Y0+yy))
            X += len(G[c][0])+5
        for (x_,y_) in pts:
            for i in (-1,0,1):
                for j in (-1,0,1,2): 
                    if im.getpixel((x_+i,y_+j))[3] == 0: im.putpixel((x_+i,y_+j), NIGHT)
        for p in pts: im.putpixel(p, C('#fff1d0'))
    return im
def sheet(frames, name):
    w,h = frames[0].size; s = Image.new('RGBA', (w*len(frames), h))
    for i,f in enumerate(frames): s.paste(f, (i*w,0))
    s.save(OUT+name, optimize=True); print(name, w, h, len(frames))
LF = flame(14, 21, 8, 1, 2); LOGOS = [logo(f) for f in LF]; sheet(LOGOS, 'logo.png')
LOGOS[0].save('img/logo.png', optimize=True)
LOGOS[0].resize((LOGOS[0].width*6, LOGOS[0].height*6), 0).save('img/logo-buyuk.png', optimize=True)

# ---- simge: meşale İ ----
def simge():
    im = Image.new('RGBA', (32,32), C('#2a1c5c')); d = ImageDraw.Draw(im)
    d.rectangle((0,22,31,31), fill=C('#1d1343'))
    for x,y in ((4,5),(27,8),(6,15),(25,3)): im.putpixel((x,y), C('#8f7bd6'))
    d.rectangle((9,14,22,30), fill=NIGHT)
    for y in range(16,26): d.line((11,y,20,y), fill=fill(int((y-16)*2.4)))
    d.line((11,16,20,16), fill=C('#fffbe6')); d.rectangle((11,26,20,28), fill=C('#b3282d'))
    f = flame(14,16,8,1,2)[1]
    for yy in range(16):
        for xx in range(14):
            if f.getpixel((xx,yy))[3]:
                for i in (-1,0,1):
                    for j in (-1,0): im.putpixel((9+xx+i, max(0,yy-0+j)), NIGHT)
    im.alpha_composite(f, (9,0)); return im
ic = simge(); ic.resize((64,64),0).save('img/favicon.png'); ic.resize((192,192),0).resize((180,180), Image.LANCZOS).convert('RGB').save('img/apple-touch-icon.png')

# ---- kamp ateşi ----
def camp():
    out = []
    for f in flame(34, 46, 8, 3, 3):
        im = Image.new('RGBA', (52, 58)); d = ImageDraw.Draw(im); im.alpha_composite(f, (9, 3))
        for (x0,y0,x1,y1,c,hl) in ((6,53,40,45,'#6e3b22','#b8693a'),(46,53,12,45,'#7d4526','#d6834a')):
            for o in range(-1,6): d.line((x0,y0-o+1,x1,y1-o+1), fill=C('#2a1423') if o in(-1,5) else C(hl) if o==4 else C(c))
            d.rectangle((x0-2,y0-3,x0+1,y0+1), fill=C('#e8b06a')); d.point((x0-1,y0-1), C('#a3673a'))
        for x in (2,9,17,26,34,41,47):
            d.rectangle((x-2,53,x+3,56), fill=C('#5b5474')); d.line((x-1,53,x+2,53), fill=C('#a08fae')); d.line((x-2,57,x+3,57), fill=C('#2a2142'))
        out.append(im)
    return out
sheet(camp(), 'ates.png')

# ---- yandan pembe araba (sola bakar) ----
def car():
    im = Image.new('RGBA', (88, 34)); d = ImageDraw.Draw(im)
    P,PD,PL,WH = C('#ef2f86'),C('#a91b68'),C('#ff7ab5'),C('#fff1f7'); O = NIGHT
    body = [(2,20),(5,16),(25,13),(37,4),(60,4),(71,12),(84,13),(86,16),(85,26),(2,26)]
    d.polygon(body, fill=P, outline=O); d.line(body+[body[0]], fill=O)
    d.rectangle((4,22,84,25), fill=PD); d.line((3,26,85,26), fill=O)
    d.line((7,16,25,14), fill=PL); d.line((26,13,37,5), fill=PL); d.line((38,5,59,5), fill=WH); d.line((38,6,59,6), fill=WH)
    d.line((9,18,82,18), fill=WH); d.line((9,19,82,19), fill=WH)
    d.polygon([(30,13),(38,8),(46,8),(46,13)], fill=C('#2b2a55')); d.polygon([(49,8),(59,8),(66,13),(49,13)], fill=C('#2b2a55'))
    d.line((33,12,38,9), fill=C('#ffb066')); d.line((34,12,39,9), fill=C('#ff8f2b')); d.line((51,9,57,9), fill=C('#6d6cb0'))
    d.line((47,14,47,24), fill=PD); d.line((51,16,54,16), fill=O)
    d.rectangle((4,17,7,19), fill=C('#fff6cf')); d.rectangle((82,16,84,18), fill=C('#ff4b3e'))
    d.rectangle((74,9,85,10), fill=P); d.rectangle((74,8,86,8), fill=O); d.line((78,11,78,12), fill=O)
    for cx in (19,69):
        d.ellipse((cx-8,17,cx+8,33), fill=O); d.ellipse((cx-6,19,cx+6,31), fill=C('#2f2a48')); d.ellipse((cx-3,22,cx+3,28), fill=C('#d9d3ea')); d.rectangle((cx-1,24,cx+1,26), fill=C('#6d6690'))
    return im
car().save(OUT+'araba.png')

# ---- çamlar ----
def pine(w, h, seed, pal):
    r = random.Random(seed); im = Image.new('RGBA', (w,h)); d = ImageDraw.Draw(im); cx = w//2
    d.rectangle((cx-2,h-9,cx+2,h-1), fill=C(pal[3])); tiers = max(4, h//17); y = 0
    for t in range(tiers):
        th = (h-7)/tiers; y0 = int(t*th*.96); y1 = int((t+1)*th+3); wmax = (w/2-1)*((t+1.1)/(tiers+.1))
        for y in range(y0, min(h-5,y1)):
            k = (y-y0)/(y1-y0); hw = int(wmax*(.22*(t>0)+k*(1-.22*(t>0))))//2*2
            j = r.choice((0,0,1,2)) if k>.55 else 0
            for x in range(-hw-j, hw+j+1):
                if not 0 <= cx+x < w: continue
                c = pal[1]
                if x > hw*.35: c = pal[2]
                if k > .78 and (x*3+y*5+seed)%4 < 2: c = pal[0] if x < hw*.35 else pal[1]
                if k < .16 and t: c = pal[4]
                im.putpixel((cx+x,y), C(c))
    return im
for i,(w,h) in enumerate(((58,128),(46,98),(36,72),(28,52))): pine(w,h,i+3,('#2f7a62','#1d5650','#3f8f63','#4a2636','#10333c') if i<2 else ('#23605a','#184649','#2c7059','#3a2038','#0e2b37')).save(OUT+f'cam{i}.png')

# ---- uzak manzara: ay, sıradağlar, orman, göl (720x230) ----
def bg():
    w,h = 720,230; hz = 176; im = Image.new('RGBA',(w,h)); px = im.load(); r = random.Random(7)
    BAY = ((0,8,2,10),(12,4,14,6),(3,11,1,9),(15,7,13,5))
    sky = ['#1a1440','#21184c','#2b1d58','#3a2464','#51296b','#6f316d','#93406a','#b95564']; st = [0,34,66,94,112,126,138,150]
    mx,my,mr = 236,74,17
    for y in range(hz):
        i = max(k for k in range(8) if y >= st[k])
        for x in range(w):
            c = sky[i]; B = BAY[y%4][x%4]/16
            if i<7:
                q = (y-st[i])/(st[i+1]-st[i])
                if q > .62 and (q-.62)/.38*.95 > B: c = sky[i+1]
            D = math.hypot(x-mx,y-my)
            if D < mr+22 and (1-(D-mr)/22)*.8 > B: c = sky[min(7,i+1)]
            px[x,y] = C(c)
            if D <= mr: px[x,y] = C('#fff1d0' if math.hypot(x-mx+4,y-my+4) < mr-1 else '#f0c9a8')
    for x,y,q in ((-6,-5,3),(5,3,4),(-3,8,2),(8,-7,2)):
        for a in range(-q,q+1):
            for b in range(-q,q+1):
                if a*a+b*b <= q*q: px[mx+x+a,my+y+b] = C('#ecd0b0')
    def ridge(base, peaks, dark, lite, snow, sl):
        for P in sorted(peaks, key=lambda P: -P[1]):          # yüksek dağ arkada, alçak önde
            for x in range(w):
                ht = P[1]-abs(x-P[0])*P[2]
                if ht < -base: continue
                ht = int(ht + 2.2*math.sin(x*.9+P[0])*(x%5>1) + 2*math.sin(x*.31)); top = min(hz, hz-base-ht)
                for y in range(max(0,top),hz):
                    left = x < P[0]+int(3*math.sin(y*.5+P[0]))+(y%3); c = lite if left else dark
                    if snow and y < hz-base-P[1]*.66+3*math.sin(x*1.3)+2*math.sin(x*.5): c = snow if left else sl
                    px[x,y] = C(c)
    ridge(6,[(40,58,.62),(130,40,.55),(205,34,.5),(330,74,.70),(420,50,.6),(505,84,.72),(600,54,.6),(690,70,.66)],'#4a2a6e','#6a3a80','#f0c4bd','#b98aae')
    ridge(4,[(0,34,.5),(85,28,.42),(180,40,.5),(265,26,.4),(385,34,.45),(470,24,.4),(560,40,.5),(655,30,.42),(719,36,.5)],'#33205c','#42286c',None,None)
    for x in range(0,w,5):                                    # karşı kıyıda orman
        ht = r.randint(9,19); cx = x+r.randint(-1,1)
        for y in range(ht):
            hw = int((y%6)*.55+y*.16)
            for q in range(-hw,hw+1):
                if 0<=cx+q<w: px[cx+q,hz-ht+y] = C('#1d1745' if q>0 else '#251c50')
    d = ImageDraw.Draw(im); d.rectangle((0,hz-3,w,hz), fill=C('#1d1745'))
    for y in range(hz,h):
        k = y-hz; d.line((0,y,w,y), fill=C(['#4a2a6a','#372460','#2a1e55','#21194b'][min(3,k//9)]))
        hw = 5+k*.32; 
        for x in range(mx-int(hw)-3,mx+int(hw)+4):            # ayın gölgesi
            if (y*7+x//5)%4 < 2 and y%2: px[x,y] = C('#f0c9a8' if abs(x-mx) < hw*.6 else '#b98aae')
    for _ in range(200):
        x,y = r.randrange(w), r.randrange(hz+2,h); d.line((x,y,x+r.randint(2,7),y), fill=C(r.choice(('#6a3d7c','#53327a','#87507e'))))
    im.convert('RGB').quantize(64).save(OUT+'manzara.png', optimize=True)
bg()
# ---- kediler (Meowtown'dan) ----
K='/Volumes/Storage/Claude/cokobik-games/oyunlar/meowtown/public/assets/'
for c,a in (('sarman','sit'),('sarman','meow'),('sarman','walk'),('altin','walk'),('siyah','sleep'),('siyam','lick'),('siyam','meow'),('altin','idle'),('altin','meow'),('beyaz','lay'),('beyaz','meow')):
    Image.open(K+f'cats/{c}/{a}.png').save(OUT+f'{c}-{a}.png', optimize=True)

# ---- sayfa dokuları ----
r = random.Random(4)
def tile(w,h,base,f,name): im = Image.new('RGB',(w,h),C(base)[:3]); f(im,ImageDraw.Draw(im)); im.save(OUT+name,optimize=True)
def brick(im,d):
    for row in range(4):
        o = 8 if row%2 else 0; y = row*8; d.line((0,y,31,y), fill=C('#22154a')[:3])
        for x in (o,o+16): d.line((x%32,y,x%32,y+7), fill=C('#22154a')[:3])
    d.rectangle((2,2,9,3), fill=C('#33215f')[:3]); d.rectangle((18,17,23,18), fill=C('#33215f')[:3])
tile(32,32,'#2b1b55',brick,'tugla.png')
def asphalt(im,d):
    for _ in range(70): im.putpixel((r.randrange(48),r.randrange(48)), C(r.choice(('#2b2e42','#383c54','#363a51')))[:3])
tile(48,48,'#31344a',asphalt,'asfalt.png')
def kerb(im,d):
    d.rectangle((0,0,11,5), fill=C('#ffcf4a')[:3]); d.rectangle((12,0,23,5), fill=C('#22243a')[:3]); d.rectangle((0,0,11,1), fill=C('#fff0ae')[:3]); d.rectangle((12,0,23,1), fill=C('#3a3d58')[:3]); d.rectangle((0,6,23,7), fill=C('#1b1c2e')[:3])
tile(24,8,'#000000',kerb,'bordur.png')
def edge(c, name, lite=None):
    im = Image.new('RGBA',(64,8)); hs = [3]
    for x in range(63): hs.append(max(1,min(7,hs[-1]+r.choice((-1,0,0,1)))))
    for x in range(56,64): hs[x] = (hs[x]+3)//2
    for x in range(64):
        for y in range(hs[x]+1): im.putpixel((x,y), C(c))
    im.save(OUT+name,optimize=True)
edge('#12303a','kenar-cim.png'); edge('#160f2e','kenar-gece.png')
