# cokobik.work sayfalarını üretir: python3 _kaynak/build.py (site klasöründen)
# Destek, gizlilik ve Meowtown ayrıntı metinleri _kaynak/*.html parçalarından gelir.
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '_kaynak'

def L(en, tr):
    return f'<span data-l="en">{en}</span><span data-l="tr">{tr}</span>'

SHOTS = [
    ('1-sokak', 'Street corner', 'Sokak köşesi'),
    ('2-bahce-esyalar', 'Backyard and items', 'Arka bahçe ve eşyalar'),
    ('3-kafe', 'Cat café', 'Kedi kafe'),
    ('4-sepet', 'A legendary cat', 'Efsanevi bir kedi'),
    ('5-cati', 'Rooftop', 'Çatı katı'),
    ('6-otel', 'Cat hotel', 'Kedi oteli'),
    ('7-album', 'Cat album', 'Kedi albümü'),
]

def head(title, desc, url, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://cokobik.work/img/og.png">
<meta property="og:url" content="https://cokobik.work{url}">
<meta name="theme-color" content="#0c1410">
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/bricolage-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script src="/lang.js"></script>{extra}
</head>
'''

def nav(current, over=False):
    items = [('/#oyunlar', 'Games', 'Oyunlar', 'games'), ('/support/', 'Support', 'Destek', 'support'), ('/privacy/', 'Privacy', 'Gizlilik', 'privacy')]
    links = ''.join(f'<a href="{h}"{" aria-current=page" if k == current else ""}>{L(e, t)}</a>' for h, e, t, k in items)
    return f'''<header class="top{' over' if over else ''}"><div class="wrap">
  <a class="logo" href="/"><img class="px" src="/img/logo.png" width="156" height="52" alt="Çokobik Games"></a>
  <nav>{links}<button class="lang" type="button" onclick="toggleLang()">{L('Türkçe', 'English')}</button></nav>
</div></header>
'''

FOOT = f'''<footer><div class="wrap">
  <img class="px" src="/img/ates.png" width="26" height="26" alt="">
  <span>© 2026 Çokobik Games</span>
  <a href="mailto:support@cokobik.work">support@cokobik.work</a>
  <a href="/support/">{L('Support', 'Destek')}</a>
  <a href="/privacy/">{L('Privacy', 'Gizlilik')}</a>
</div></footer>
<script src="/galeri.js" defer></script>
</body>
</html>
'''

def game_block(h):
    thumbs = ''.join(
        f'<button type="button" data-shot="{i}" aria-pressed="{"true" if n == 0 else "false"}" aria-label="{e}">'
        f'<img data-l="en" src="/img/shots/en-{i}.jpg" alt="" loading="lazy"><img data-l="tr" src="/img/shots/tr-{i}.jpg" alt="" loading="lazy"></button>'
        for n, (i, e, t) in enumerate(SHOTS))
    caps = ' '.join(f'data-en-{i}="{e}" data-tr-{i}="{t}"' for i, e, t in SHOTS)
    return f'''<section class="game" id="oyunlar"><div class="wrap game-grid">
  <figure class="phone" {caps}>
    <div class="screen"><img id="shot" src="/img/shots/en-1-sokak.jpg" width="440" height="956" alt="Meowtown: Street corner"></div>
    <figcaption id="shot-cap">{L('Street corner', 'Sokak köşesi')}</figcaption>
  </figure>
  <div class="game-info">
    <img class="icon" src="/img/meowtown-icon.png" width="96" height="96" alt="">
    <{h}>Meowtown: Cat Clicker</{h}>
    <p class="sub">{L('A cozy idle game with cats, for iPhone', 'iPhone için kedili, rahatlatıcı bir idle oyun')}</p>
    <p data-l="en">Pet street cats, earn purrs and build them a home, from a cold sidewalk to a five-star cat hotel. Seventeen cats to find, five places to move into, and nothing to buy: no ads, no account, no internet needed.</p>
    <p data-l="tr">Sokak kedilerini sev, mırlama topla ve onlara soğuk kaldırımdan beş yıldızlı kedi oteline uzanan bir yuva kur. Bulunacak on yedi kedi, taşınılacak beş mekân var; reklam yok, hesap yok, internet gerekmez.</p>
    <div class="btns">
      <span class="store" aria-disabled="true">{L('Coming soon to the App Store', "Yakında App Store'da")}</span>
      {'' if h == 'h1' else f'<a class="more" href="/meowtown/">{L("About the game", "Oyunu tanı")}</a>'}
    </div>
    <div class="thumbs" role="group" aria-label="Screenshots">{thumbs}</div>
  </div>
</div></section>
'''

def page_index():
    return head('Çokobik Games', 'Small, warm pixel-art games from Istanbul. Our first game, Meowtown, is coming soon to iPhone.', '/', '\n<script src="/sahne.js" defer></script>') + '<body class="home">\n' + nav('games', over=True) + f'''<section class="hero">
  <canvas id="sahne" aria-hidden="true"></canvas>
  <div class="wrap hero-text">
    <h1>{L('Small games, told by the fire', 'Ateş başında anlatılan küçük oyunlar')}</h1>
    <p data-l="en">Çokobik Games is a tiny studio in Istanbul making cozy pixel-art games, one pixel at a time. Our first game, Meowtown, is coming soon to iPhone.</p>
    <p data-l="tr">Çokobik Games, İstanbul'da piksel piksel rahatlatıcı oyunlar yapan küçük bir stüdyo. İlk oyunumuz Meowtown yakında iPhone'da.</p>
  </div>
</section>
<main>
{game_block('h2')}
<section class="studio"><div class="wrap narrow">
  <h2>{L('Say hello', 'Merhaba de')}</h2>
  <p data-l="en">Found a bug, have an idea, or just want to tell us about your cats? We read every message.</p>
  <p data-l="tr">Bir hata mı buldun, bir fikrin mi var, ya da sadece kedilerini mi anlatmak istiyorsun? Her mesajı okuyoruz.</p>
  <p><a class="mail" href="mailto:support@cokobik.work">support@cokobik.work</a></p>
</div></section>
</main>
''' + FOOT

def page_meowtown():
    inner = (SRC / 'meowtown.html').read_text()
    return head('Meowtown: Cat Clicker · Çokobik Games', 'Pet street cats, earn purrs and build them a home. A cozy idle game for iPhone.', '/meowtown/') + '<body>\n' + nav('games') + '<main>\n' + game_block('h1') + f'''<section class="details"><div class="wrap">
{inner}
</div></section>
</main>
''' + FOOT

def page_prose(name, key, title, desc):
    inner = (SRC / f'{name}.html').read_text()
    return head(title, desc, f'/{name}/') + '<body>\n' + nav(key) + f'<main class="wrap narrow prose">\n{inner}\n</main>\n' + FOOT

(ROOT / 'index.html').write_text(page_index())
(ROOT / 'meowtown/index.html').write_text(page_meowtown())
(ROOT / 'support/index.html').write_text(page_prose('support', 'support', 'Support · Çokobik Games', 'Help and contact for Çokobik Games and Meowtown.'))
(ROOT / 'privacy/index.html').write_text(page_prose('privacy', 'privacy', 'Privacy Policy · Çokobik Games', 'Çokobik Games collects no personal data.'))
print('ok')
