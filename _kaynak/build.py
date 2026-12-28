# cokobik.work sayfalarını üretir: python3 _kaynak/build.py (site klasöründen)
# Destek, gizlilik ve Meowtown ayrıntı metinleri _kaynak/*.html parçalarından gelir.
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '_kaynak'

def v(name):
    # içerik değişince adres de değişsin (Cloudflare/tarayıcı önbelleği eski dosyayı vermesin)
    return '/' + name + '?v=' + hashlib.sha1((ROOT / name).read_bytes()).hexdigest()[:8]

def L(en, tr):
    return f'<span data-l="en">{en}</span><span data-l="tr">{tr}</span>'

PP_SHOTS = [
    ('1-feribot', 'Onto the ferry', 'Feribota binerken'),
    ('2-meydan', 'Beach square', 'Sahil meydanı'),
    ('3-kar', 'Snow delivery', 'Karda teslimat'),
    ('4-neon', 'Neon city at night', 'Gece neon şehir'),
    ('5-mukemmel', 'A perfect park', 'Mükemmel park'),
    ('6-garaj', 'Your garage', 'Garajın'),
    ('7-serbest', 'Free Ride', 'Serbest Sürüş'),
    ('8-mahalle', 'Neighborhood jobs', 'Mahallede iş'),
    ('9-otobus', 'Driving a bus', 'Otobüs sürerken'),
]

SHOTS = [
    ('1-sokak', 'Street corner', 'Sokak köşesi'),
    ('2-bahce-esyalar', 'Backyard and items', 'Arka bahçe ve eşyalar'),
    ('3-kafe', 'Cat café', 'Kedi kafe'),
    ('4-sepet', 'A legendary cat', 'Efsanevi bir kedi'),
    ('5-cati', 'Rooftop', 'Çatı katı'),
    ('6-otel', 'Cat hotel', 'Kedi oteli'),
    ('7-album', 'Cat album', 'Kedi albümü'),
]

def head(title, desc, url, extra='', og='/img/og-2.png'):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://cokobik.work{og}">
<meta property="og:url" content="https://cokobik.work{url}">
<meta name="theme-color" content="#1a1440">
<link rel="icon" type="image/png" href="{v('img/favicon.png')}">
<link rel="apple-touch-icon" href="{v('img/apple-touch-icon.png')}">
<link rel="preload" href="/fonts/bricolage-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{v('style.css')}">
<script src="{v('lang.js')}"></script>{extra}
</head>
'''

def nav(current, over=False):
    items = [('/#oyunlar', 'Games', 'Oyunlar', 'games'), ('/support/', 'Support', 'Destek', 'support'), ('/privacy/', 'Privacy', 'Gizlilik', 'privacy')]
    links = ''.join(f'<a href="{h}"{" aria-current=page" if k == current else ""}>{L(e, t)}</a>' for h, e, t, k in items)
    return f'''<header class="top{' over' if over else ''}"><div class="wrap">
  <a class="logo" href="/"><img class="px" src="{v('img/logo.png')}" width="155" height="79" alt="Çokobik Games"></a>
  <nav>{links}<button class="lang" type="button" onclick="toggleLang()">{L('Türkçe', 'English')}</button></nav>
</div></header>
'''

FOOT = f'''<footer><div class="wrap">
  <span>© 2026 Çokobik Games</span>
  <a href="mailto:support@cokobik.work">support@cokobik.work</a>
  <a href="/support/">{L('Support', 'Destek')}</a>
  <a href="/privacy/">{L('Privacy', 'Gizlilik')}</a>
</div></footer>
<script src="{v('galeri.js')}" defer></script>
</body>
</html>
'''

GAMES = {
    'meowtown': dict(
        name='Meowtown', title='Meowtown: Cat Clicker', icon='/img/meowtown-icon.png', dir='/img/shots/', shots=SHOTS,
        sub=('A cozy idle game with cats, for iPhone', 'iPhone için kedili, rahatlatıcı bir idle oyun'),
        text=('Pet street cats, earn purrs and build them a home, from a cold sidewalk to a five-star cat hotel. Seventeen cats to find, five places to move into. No ads, no account, no internet needed.',
              'Sokak kedilerini sev, mırlama topla ve onlara soğuk kaldırımdan beş yıldızlı kedi oteline uzanan bir yuva kur. Bulunacak on yedi kedi, taşınılacak beş mekân var. Reklam yok, hesap yok, internet gerekmez.')),
    'pixelparking': dict(
        name='Pixel Parking', title='Pixel Parking', icon='/img/pp/icon.png', dir='/img/pp/shots/', shots=PP_SHOTS,
        sub=('A pixel-art parking game, for iPhone', 'iPhone için piksel park oyunu'),
        text=('Squeeze into tight spots, back into garages and drive onto a ferry without a scratch. 500 short levels in sixteen areas, from a sunny beach to a moon base, and 32 cars to collect. No ads, no account, no internet needed.',
              'Dar yerlere sığ, garaja geri geri gir, feribota tek çizik almadan bin. Güneşli sahilden ay üssüne on altı bölgede 500 kısa bölüm ve toplanacak 32 araba var. Reklam yok, hesap yok, internet gerekmez.')),
}

def game_block(key, more, first=True):
    g = GAMES[key]; SHOTS = g['shots']; d = g['dir']; i0, e0, t0 = SHOTS[0]; h = 'h2' if more else 'h1'
    thumbs = ''.join(
        f'<button type="button" data-shot="{i}" aria-pressed="{"true" if n == 0 else "false"}" aria-label="{e}">'
        f'<img data-l="en" src="{d}en-{i}.jpg" alt="" loading="lazy"><img data-l="tr" src="{d}tr-{i}.jpg" alt="" loading="lazy"></button>'
        for n, (i, e, t) in enumerate(SHOTS))
    caps = ' '.join(f'data-en-{i}="{e}" data-tr-{i}="{t}"' for i, e, t in SHOTS)
    return f'''<section class="game {key}" id="{"oyunlar" if first else key}"><div class="wrap game-grid">
  <div class="game-info">
    <img class="icon" src="{g["icon"]}" width="88" height="88" alt="">
    <{h}>{g["title"]}</{h}>
    <p class="sub">{L(*g['sub'])}</p>
    <p data-l="en">{g['text'][0]}</p>
    <p data-l="tr">{g['text'][1]}</p>
    <div class="btns">
      <span class="store" aria-disabled="true">{L('Coming soon to the App Store', "Yakında App Store'da")}</span>
      {f'<a class="btn" href="/{key}/">{L("About the game", "Oyunu tanı")}</a>' if more else ''}
    </div>
    <div class="thumbs" role="group" aria-label="Screenshots">{thumbs}</div>
  </div>
  <div class="bay"><i class="ustu" aria-hidden="true"></i><figure class="phone" data-name="{g["name"]}" data-dir="{d}" {caps}>
    <div class="screen"><img class="shot" src="{d}en-{i0}.jpg" width="440" height="956" alt="{g["name"]}: {e0}"></div>
    <figcaption>{L(e0, t0)}</figcaption>
  </figure></div>
</div></section>
'''

VENUES = [('Street corner', 'Sokak köşesi'), ('Backyard', 'Arka bahçe'), ('Cat café', 'Kedi kafe'), ('Rooftop', 'Çatı katı'), ('Cat hotel', 'Kedi oteli')]

def journey():
    caps = ''.join(f'<li>{L(e, t)}</li>' for e, t in VENUES)
    return f'''<section class="journey meowtown"><div class="wrap">
  <h2>{L('From the sidewalk to a cat hotel', 'Kaldırımdan kedi oteline')}</h2>
  <p data-l="en">Your cats start on a cold street corner. Every move brings a new place, new items and new cats to meet.</p>
  <p data-l="tr">Kedilerin soğuk bir sokak köşesinde başlıyor. Her taşınmada yeni bir mekân, yeni eşyalar ve tanışılacak yeni kediler geliyor.</p>
</div>
<div class="strip"><figure>
  <img class="px" src="/img/mekanlar.png" width="1120" height="384" alt="">
  <ol>{caps}</ol>
</figure></div>
</section>
'''

AREAS = [('sehir', 'City', 'Şehir'), ('sahil', 'Beach', 'Sahil'), ('koy', 'Village', 'Köy'), ('sonbahar', 'Autumn', 'Sonbahar'), ('liman', 'Harbour', 'Liman'),
         ('dag', 'Mountain', 'Dağ'), ('santiye', 'Building site', 'Şantiye'), ('col', 'Desert', 'Çöl'), ('havaalani', 'Airport', 'Havaalanı'), ('neon', 'Neon city', 'Neon şehir'),
         ('orman', 'Deep forest', 'Derin orman'), ('lunapark', 'Funfair', 'Lunapark'), ('kale', 'Castle', 'Kale'), ('volkan', 'Volcano', 'Volkan'), ('seker', 'Candy land', 'Şeker diyarı'), ('ay', 'Moon base', 'Ay üssü')]

def areas():
    figs = ''.join(f'<figure><img src="/img/pp/bolge/{i}.jpg" width="440" height="330" loading="lazy" alt=""><figcaption>{L(e, t)}</figcaption></figure>' for i, e, t in AREAS)
    return f'''<section class="journey pixelparking"><div class="wrap">
  <h2>{L('Sixteen areas to park in', 'Park edilecek on altı bölge')}</h2>
  <p data-l="en">Every ten levels take you somewhere new, with its own roads, scenery and weather. Night, rain and snow change how a place feels.</p>
  <p data-l="tr">Her on bölümde yeni bir yere gidiyorsun. Her bölgenin yolları, manzarası ve havası farklı; gece, yağmur ve kar da işin içinde.</p>
  <div class="areas">{figs}</div>
</div></section>
'''

R_NAMES = {'yaygin': ('Common', 'Yaygın'), 'nadir': ('Rare', 'Nadir'), 'epik': ('Epic', 'Epik'), 'efsane': ('Legendary', 'Efsane')}
PP_CARS = [('sport', 'Sport', 'Spor', 'epik'), ('melocar', 'Melocar', 'Melocar', 'efsane'), ('sedan', 'Sedan', 'Sedan', 'yaygin'), ('hatchback', 'Hatchback', 'Hatchback', 'yaygin'),
           ('coupe', 'Coupe', 'Coupe', 'yaygin'), ('wagon', 'Wagon', 'Station', 'yaygin'), ('van', 'Van', 'Van', 'yaygin'), ('suv', 'SUV', 'SUV', 'yaygin'), ('pickup', 'Pickup', 'Pikap', 'yaygin'),
           ('minivan', 'Minivan', 'Minivan', 'yaygin'), ('taxi', 'Taxi', 'Taksi', 'nadir'), ('police', 'Police', 'Polis', 'nadir'), ('luxury', 'Luxury', 'Lüks', 'nadir'),
           ('muscle', 'Muscle', 'Muscle', 'epik'), ('supercar', 'Supercar', 'Süper Araba', 'epik'),
           ('mini', 'Mini', 'Mini', 'yaygin'), ('boxtruck', 'Box Truck', 'Kamyonet', 'yaygin'), ('retro', 'Retro Pickup', 'Retro Pikap', 'yaygin'), ('bigpickup', 'Big Pickup', 'Büyük Pikap', 'yaygin'),
           ('jeep', 'Off-Roader', 'Cip', 'nadir'), ('camper', 'Camper', 'Karavan', 'nadir'), ('dump', 'Dump Truck', 'Damperli', 'nadir'), ('farm', 'Farm Truck', 'Çiftlik Kamyoneti', 'nadir'), ('classic', 'Classic', 'Klasik', 'nadir'),
           ('schoolbus', 'School Bus', 'Okul Servisi', 'nadir'), ('ambulance', 'Ambulance', 'Ambulans', 'nadir'), ('rally', 'Rally', 'Ralli', 'epik'), ('exotic', 'Exotic', 'Egzotik', 'epik'), ('track', 'Track Car', 'Pist Arabası', 'epik'),
           ('icecream', 'Ice Cream Van', 'Dondurmacı', 'epik'), ('firetruck', 'Fire Truck', 'İtfaiye', 'epik'), ('goldmelo', 'Golden Melocar', 'Altın Melocar', 'efsane')]

def cars():
    return '<div class="cats cars">' + ''.join(f'<figure class="cat r-{r}"><img class="px" loading="lazy" src="/img/pp/araba/{i}.png" alt=""><figcaption><b>{L(e, t)}</b><small>{L(*R_NAMES[r])}</small></figcaption></figure>' for i, e, t, r in PP_CARS) + '</div>'

STUDIO = f'''<section class="studio"><div class="wrap studio-row">
  <i class="kamp" aria-hidden="true"></i>
  <div>
    <p data-l="en"><b>Çokobik Games</b> is a small studio making cozy pixel-art games. Found a bug, have an idea, or want to tell us about your cats? Write to <a href="mailto:support@cokobik.work">support@cokobik.work</a>.</p>
    <p data-l="tr"><b>Çokobik Games</b>, rahatlatıcı piksel oyunlar yapan küçük bir stüdyo. Bir hata mı buldun, bir fikrin mi var, ya da kedilerini mi anlatmak istiyorsun? <a href="mailto:support@cokobik.work">support@cokobik.work</a> adresine yaz.</p>
  </div>
</div></section>
'''

SAHNE_V = hashlib.sha1(b''.join(f.read_bytes() for f in sorted((ROOT / 'img/sahne').glob('*.png')))).hexdigest()[:8]

HERO = f'''<section class="sahne"><h1 class="gizli">Çokobik Games</h1>
  <div class="kare"><canvas id="sahne" data-v="{SAHNE_V}" role="img" aria-label="Cats and a pink car around a campfire by a lake"></canvas>
  <button class="oynat" id="oynat" type="button" hidden><i aria-hidden="true"></i><span class="ac">{L('Play animation', 'Canlandır')}</span><span class="kapa gizli">{L('Pause animation', 'Animasyonu durdur')}</span></button></div>
  <div class="giris"><div class="wrap">
    <p>{L('Small pixel games to warm up with', 'İçini ısıtan küçük piksel oyunlar')}</p>
    <div class="btns"><a class="btn" href="/meowtown/">Meowtown</a><a class="btn pembe" href="/pixelparking/">Pixel Parking</a></div>
  </div></div>
</section>
'''

def page_index():
    return head('Çokobik Games', 'Small, cozy pixel-art games. Meowtown and Pixel Parking are coming soon to iPhone.', '/', f'\n<script src="{v("sahne.js")}" defer></script>') + '<body class="ana">\n' + nav('games') + '<main>\n' + HERO + '<div class="ikili">\n' + game_block('meowtown', True) + game_block('pixelparking', True, False) + '</div>\n' + STUDIO + '</main>\n' + FOOT

def page_meowtown():
    inner = (SRC / 'meowtown.html').read_text()
    return head('Meowtown: Cat Clicker · Çokobik Games', 'Pet street cats, earn purrs and build them a home. A cozy idle game for iPhone.', '/meowtown/') + '<body>\n' + nav('games') + '<main>\n' + game_block('meowtown', False) + journey() + f'''<section class="details meowtown"><div class="wrap">
{inner}
</div></section>
</main>
''' + FOOT

def page_pixelparking():
    inner = (SRC / 'pixelparking.html').read_text().replace('<!--ARABALAR-->', cars())
    return head('Pixel Parking · Çokobik Games', 'Squeeze into tight spots without a scratch. A pixel-art parking game with 500 levels for iPhone.', '/pixelparking/', og='/img/pp/og.png') + '<body>\n' + nav('games') + '<main>\n' + game_block('pixelparking', False) + (SRC / 'pixelparking-siradaki.html').read_text() + (SRC / 'pixelparking-yenilikler.html').read_text() + areas() + f'''<section class="details pixelparking"><div class="wrap">
{inner}
</div></section>
</main>
''' + FOOT

def page_prose(name, key, title, desc):
    inner = (SRC / f'{name}.html').read_text()
    return head(title, desc, f'/{name}/') + '<body>\n' + nav(key) + '<div class="ufuk"></div>\n' + f'<main class="wrap narrow prose">\n{inner}\n</main>\n' + FOOT

(ROOT / 'index.html').write_text(page_index())
(ROOT / 'meowtown/index.html').write_text(page_meowtown())
(ROOT / 'pixelparking/index.html').write_text(page_pixelparking())
(ROOT / 'support/index.html').write_text(page_prose('support', 'support', 'Support · Çokobik Games', 'Help and contact for Çokobik Games, Meowtown and Pixel Parking.'))
(ROOT / 'privacy/index.html').write_text(page_prose('privacy', 'privacy', 'Privacy Policy · Çokobik Games', 'Çokobik Games collects no personal data.'))
print('ok')
