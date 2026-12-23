// Ana sayfadaki kamp sahnesi. Parçalar: _kaynak/cizim/ciz.py. Kediye, ateşe ve arabaya basılabilir.
// Üç hâl: 'tam' (her şey), 'sakin' (hareketi azalt açıkken: yalnız yerinde kıpırtı), 'dur' (donuk).
(() => {
  const cv = document.getElementById('sahne'); if (!cv) return;
  const g = cv.getContext('2d'), D = '/img/sahne/', calm = matchMedia('(prefers-reduced-motion: reduce)').matches, btn = document.getElementById('oynat');
  const keep = (v) => { try { if (v) localStorage.setItem('kamp', v); return localStorage.getItem('kamp'); } catch { return null; } };
  let mode = { oyna: 'tam', dur: 'dur' }[keep()] || (calm ? 'sakin' : 'tam');
  const names = ['logo', 'manzara', 'ates', 'araba', 'cam0', 'cam1', 'cam2', 'cam3', 'sarman-sit', 'sarman-walk', 'altin-walk', 'sarman-meow', 'siyah-sleep', 'siyam-lick', 'siyam-meow', 'altin-idle', 'altin-meow', 'beyaz-lay', 'beyaz-meow'];
  const I = {}, BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
  let S = 3, W = 0, H = 0, gy = 0, cx = 0, t = 0, grounds = [], stars = [], bits = [], flare = 0, lights = 0, beam = null, cats = [], hits = [], seen = true, n = 0, car = 1, star = null, nextStar = 60, nextMeow = 70, walker = null;
  const rnd = (a, b) => a + Math.random() * (b - a);
  const hill = (x) => gy + Math.round(3 * Math.sin((x - cx) / 38) + 2 * Math.sin((x - cx) / 13));
  const frac = (n) => { const v = Math.sin(n) * 43758.5453; return v - Math.floor(v); };
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));

  function ground(size) {
    const c = mk(W, H - gy + 8), x2 = c.getContext('2d'), im = x2.createImageData(c.width, c.height);
    const pal = ['#12303a', '#1a4744', '#2f6845', '#6f8a42', '#c79a45'].map(hex), top = gy - 8;
    for (let x = 0; x < W; x++) {
      const h = hill(x) - ((x * 7) % 11 < 2 ? 2 : (x * 5) % 7 < 2 ? 1 : 0);
      for (let y = h; y < H; y++) {
        const d = Math.hypot(x - cx, (y - gy - 24) * 2.1) / size;
        let v = Math.max(0, 4.4 - d * 4.4) * (y > H - 10 ? (H - y) / 10 : 1);
        if (y < h + 2) v += .8;
        const b = BAY[(y & 3) * 4 + (x & 3)] / 16; let k = Math.floor(v); if (v - k > .55 && (v - k - .55) / .45 > b) k++;
        if ((x * 13 + y * 31) % 97 === 0) k++;
        if (y >= H - 2) k = 0;
        const p = pal[Math.min(4, k)], o = ((y - top) * W + x) * 4;
        im.data[o] = p[0]; im.data[o + 1] = p[1]; im.data[o + 2] = p[2]; im.data[o + 3] = 255;
      }
    }
    x2.putImageData(im, 0, 0); return c;
  }
  function makeBeam() {
    const c = mk(70, 40), x2 = c.getContext('2d'); x2.fillStyle = '#ffe9a0';
    for (let x = 0; x < 70; x++) for (let y = 0; y < 40; y++) { const k = (70 - x) / 70; if (Math.abs(y - 18 - k * 6) < 2 + k * 13 && (1 - k) * .75 > BAY[(y & 3) * 4 + (x & 3)] / 16) x2.fillRect(x, y, 1, 1); }
    return c;
  }
  function size() {
    const vw = cv.parentElement.clientWidth, vh = innerHeight;
    S = Math.max(vw < 700 ? 2 : vw < 1700 ? 3 : 4, Math.ceil(vw / 700));
    W = Math.ceil(vw / S); H = Math.round(Math.min(Math.max(vh * .88 / S, 226), vw < 700 ? 320 : 280)); gy = H - 56; cx = Math.round(W * (W < 260 ? .46 : .5));
    cv.width = W; cv.height = H; cv.style.width = W * S + 'px'; cv.style.height = H * S + 'px';
    grounds = [ground(118), ground(124), ground(112)]; beam = beam || makeBeam();
    stars = Array.from({ length: Math.round(W * H / 900) }, (_, i) => [Math.floor(frac(i * 12.9898 + 4.1) * W), Math.floor(frac(i * 78.233 + 1.7) * Math.max(40, gy - 112)), i % 5]);
    const wide = W > 330;
    cats = [
      { n: 'sarman', a: 'sit', x: cx - 44, y: gy + 34 }, { n: 'siyam', a: 'lick', x: cx + 40, y: gy + 40, f: 1 },
      { n: 'beyaz', a: 'lay', x: cx - 80, y: gy + 45 }, { n: 'siyah', a: 'sleep', x: 0, y: 0, roof: 1, f: 1 },
    ];
    if (wide) cats.push({ n: 'altin', a: 'idle', x: cx - 118, y: gy + 26 });
    cats.forEach((c, i) => { c.o = i * 3; c.home = c.x; });
    walker = cats.find((c) => c.n === (wide ? 'altin' : 'sarman')); walker.next = 260;
    walker.spots = wide ? [walker.home, Math.max(24, walker.home - 46), Math.max(24, walker.home - 78)] : [walker.home];
  }
  const px = (x, y, c, w = 1, h = 1) => { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), w, h); };
  function sprite(im, f, w, x, y, flip) {
    g.save(); if (flip) { g.translate(x + w, y); g.scale(-1, 1); } else g.translate(x, y);
    g.drawImage(im, f * w, 0, w, im.height, 0, 0, w, im.height); g.restore();
  }
  // çam: gövde sabit, tepeye doğru 1-2 piksel sallanır
  function tree(i, x, base) {
    const im = I['cam' + i], w = im.width, h = im.height, x0 = Math.round(x - w / 2), y0 = Math.round(base - h), s = mode === 'sakin' ? 0 : Math.sin(t / 13 + x / 40) + .5 * Math.sin(t / 5.3 + x), q = Math.ceil(h / 6);
    for (let k = 0; k < 6; k++) { const hh = Math.min(q, h - k * q); if (hh > 0) g.drawImage(im, 0, k * q, w, hh, x0 + Math.round(s * Math.max(0, 1 - k / 4) * (i < 2 ? 1.2 : .8)), y0 + k * q, w, hh); }
  }
  function draw() {
    const off = Math.max(-(720 - W), Math.min(0, Math.round(W * (W < 260 ? .16 : .2)) - 236)), my = gy - 206;
    px(0, 0, '#1a1440', W, H); g.drawImage(I.manzara, off, my);
    for (const [x, y, k] of stars) { if (Math.hypot(x - off - 236, y - my - 74) < 21) continue; const on = (t + k * 9) % 40; if (on > 4) px(x, y, k === 0 ? '#fff1d0' : k < 3 ? '#8f7bd6' : '#5b4aa0'); if (k === 0 && on > 30) { px(x - 1, y, '#8f7bd6', 3, 1); px(x, y - 1, '#8f7bd6', 1, 3); px(x, y, '#ffffff'); } }
    // suyun kıpırtısı
    for (let i = 0; i < W / 9; i++) { const y = gy - 28 + (i * 11) % 26, x = (i * 37 + (t >> 2) * (i % 2 ? 1 : -1) + 9999) % W; px(x, y, i % 3 ? '#6a3d7c' : '#b98aae', 3 + i % 3, 1); }
    // ateşin göle yansıması
    for (let i = 0; i < 14; i++) { const k = (t * 5 + i * 7) % 11, w = 3 + (k + i) % 6; if (k > 2) px(cx - w / 2 + (i % 2 ? 1 : -1) * (12 + (i * 5) % 17) + Math.round(2 * Math.sin(i * 2.1 + t / 3)), gy - 17 + i * 1.2, i % 3 ? '#c4583a' : '#ffb04a', w, 1); }
    if (star) for (let i = 0; i < 9; i++) px(star.x + i * 3, star.y - i * 1.4, i < 2 ? '#ffffff' : i < 5 ? '#fff1d0' : '#8f7bd6', i < 5 ? 3 : 2, 1);
    const m = W > 330 ? 1 : .42, e = W / 2;
    tree(3, cx - e + 96 * m, gy + 3); tree(3, cx + e - 104 * m, gy + 2); tree(2, cx - e + 66 * m, gy + 5); tree(2, cx + e - 62 * m, gy + 5);
    g.drawImage(grounds[mode === 'sakin' ? 0 : [0, 1, 0, 2, 1, 2][(t >> 1) % 6]], 0, gy - 8);
    tree(1, cx - e + 38 * m, gy + 12); tree(1, cx + e - 30 * m, gy + 11); tree(0, cx - e + 4, gy + 24); if (W > 330) tree(0, cx + e - 2, gy + 25);
    hits = [];
    // araba
    const park = cx + (W > 330 ? 74 : 44), left = (1 - car) ** 2 * (W - park + 14), carX = Math.round(park + left), carY = gy - 12 + (lights > 26 && t % 2 || car < .8 && (n >> 1) % 3 === 0 ? -1 : 0);
    g.globalAlpha = .45; px(carX + 4, carY + 32, '#0b1026', 82, 3); g.globalAlpha = 1;
    if (lights > 0 || car < 1) { g.globalAlpha = .75; g.drawImage(beam, carX - 66, carY); g.globalAlpha = 1; }
    g.drawImage(I.araba, carX, carY);
    for (const w of [19, 69]) for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + .5 - left / 6; px(carX + w - .5 + 4.6 * Math.cos(a), carY + 24.5 + 4.6 * Math.sin(a), '#8d86b3'); }
    hits.push({ x: carX, y: carY + 6, w: 88, h: 28, go: () => { lights = 34; } });
    const roof = cats.find((c) => c.roof); roof.x = carX + 49; roof.y = carY + 5;
    const drawCat = (c) => {
      let a = c.a, f = Math.floor((t + c.o) / 3), flip = c.f;
      if (c.to != null) { a = 'walk'; f = t; flip = c.to < c.x; }
      else if (c.m > 0) { a = c.n === 'siyah' ? 'sleep' : 'meow'; f = Math.floor((24 - c.m) / 3); }
      const im = I[c.n + '-' + a], n = im.width / 50; if (c.roof && !c.m) f = 3 + Math.floor(t / 7) % 4;
      const x = Math.round(c.x - 26), y = c.y - 32;
      if (!c.roof) { g.globalAlpha = .4; px(x + 10, c.y - 1, '#0b1026', 32, 2); g.globalAlpha = 1; }
      sprite(im, f % n, 50, x, y, flip);
      hits.push({ x: x + 8, y: y + 2, w: 36, h: 32, go: () => { c.m = 24; for (let i = 0; i < 3; i++) bits.push({ k: 'h', x: c.x - 14 + i * 11, y: y + 2 - i % 2 * 7, vx: rnd(-.25, .25), vy: rnd(-.9, -.5), l: 26 }); } });
    };
    drawCat(roof); cats.filter((c) => !c.roof && c.y < gy + 30).forEach(drawCat);
    // ateş
    const big = flare > 0 ? 1 : 0; g.drawImage(I.ates, (t % 8) * 52, 0, 52, 58, cx - 26, gy - 26 - big * 3, 52, 58);
    if (big) g.drawImage(I.ates, ((t + 3) % 8) * 52, 0, 52, 44, cx - 26, gy - 36, 52, 52);
    hits.push({ x: cx - 22, y: gy - 28, w: 44, h: 58, go: () => { flare = 12; for (let i = 0; i < 26; i++) bits.push({ k: 'e', x: cx + rnd(-10, 10), y: gy + rnd(-20, 6), vx: rnd(-1.2, 1.2), vy: rnd(-3, -1), l: rnd(18, 40) }); } });
    cats.filter((c) => !c.roof && c.y >= gy + 30).sort((a, b) => a.y - b.y).forEach(drawCat);
    for (const b of bits) {
      if (b.k === 'h') { const x = Math.round(b.x), y = Math.round(b.y); px(x, y, '#ff6b81', 2, 2); px(x + 3, y, '#ff6b81', 2, 2); px(x, y + 1, '#ff6b81', 5, 2); px(x + 1, y + 3, '#d9365f', 3, 1); px(x + 2, y + 4, '#d9365f'); px(x, y, '#ffd0d8'); }
      else if (b.k === 's') { g.globalAlpha = Math.min(.34, b.l / 90); const r = b.l > 40 ? 3 : b.l > 20 ? 5 : 6; px(b.x - r / 2, b.y - r / 2 + 1, '#a08fae', r, r - 2); px(b.x - r / 2 + 1, b.y - r / 2, '#a08fae', r - 2, r); g.globalAlpha = 1; }
      else if (b.k === 'd') { g.globalAlpha = .6; px(b.x, b.y, '#6f8a42', b.l > 7 ? 3 : 2, 2); g.globalAlpha = 1; }
      else if (b.k === 'z') { const x = Math.round(b.x), y = Math.round(b.y), c = b.l > 8 ? '#fff1d0' : '#8f7bd6'; px(x, y, c, 4, 1); px(x + 2, y + 1, c); px(x + 1, y + 2, c); px(x, y + 3, c, 4, 1); }
      else if (b.k === 'f') { if ((t + b.o) % 14 < 8) px(b.x, b.y, '#e6ff8a'); }
      else px(b.x, b.y, b.l > 16 ? '#ffcf4a' : b.l > 7 ? '#ff8f2b' : '#c4262e');
    }
    // logo
    const lw = I.logo.width / 8, lh = I.logo.height; g.drawImage(I.logo, (t % 8) * lw, 0, lw, lh, Math.round((W - lw) / 2), Math.max(W < 260 ? 34 : 14, Math.round((H - 206) * .5)), lw, lh);
  }
  // akıcı hareket: araba, yürüyen kedi, kayan yıldız (45 ms'de bir)
  function move() {
    if (car < 1) { car = Math.min(1, car + 1 / 84); if (car < .7 && n % 4 === 0) bits.push({ k: 'd', x: cx + (W > 330 ? 74 : 44) + (1 - car) ** 2 * (W - cx - 60) + 84, y: gy + 18, vx: rnd(.4, 1.4), vy: rnd(-.5, -.1), l: 12 }); if (car === 1) lights = 9; }
    const c = walker;
    if (c.to != null) { const d = c.to - c.x; if (Math.abs(d) <= 1.2) { c.x = c.to; c.f = c.to === c.home ? 0 : c.f; c.to = null; c.next = 180 + Math.floor(Math.random() * 160); } else { c.f = d < 0 ? 1 : 0; c.x += Math.sign(d) * 1.2; } }
    else if (c.spots.length > 1 && !c.m && --c.next < 0) { const o = c.spots.filter((s) => s !== c.x); c.to = o[Math.floor(Math.random() * o.length)]; }
    if (star) { star.x -= 7; star.y += 3.2; if (--star.l < 0) star = null; }
  }
  function arrive() { car = 0; walker.x = -30; walker.to = walker.home; walker.m = 0; bits = []; }
  function step() {
    t++; if (flare) flare--; if (lights) lights--; cats.forEach((c) => { if (c.m) c.m--; });
    const full = mode === 'tam';
    if (full) {
      if (--nextStar < 0) { nextStar = 90 + Math.floor(Math.random() * 90); star = { x: rnd(W * .45, W * .95), y: rnd(6, 30), l: 15 }; }
      if (--nextMeow < 0) { nextMeow = 60 + Math.floor(Math.random() * 60); const c = cats.filter((c) => !c.roof && c.to == null)[Math.floor(Math.random() * 3)]; if (c && !c.m) c.m = 24; }
      if (t % 7 === 0) bits.push({ k: 's', x: cx + rnd(-4, 4), y: gy - 26, vx: rnd(.05, .35), vy: rnd(-1, -.7), l: 58 });
    }
    if (t % 26 === 0) { const r = cats.find((c) => c.roof); if (car === 1 && !r.m) bits.push({ k: 'z', x: r.x - 12, y: r.y - 24, vx: -.22, vy: -.5, l: 26 }); }
    if (full && t % 5 === 0) bits.push({ k: 'e', x: cx + rnd(-7, 7), y: gy - 20, vx: rnd(-.3, .3), vy: rnd(-1.3, -.7), l: rnd(16, 36) });
    if (full && t % 24 === 0) bits.push({ k: 'f', x: rnd(0, W), y: gy + rnd(-16, 40), vx: rnd(-.3, .3), vy: rnd(-.12, .12), l: 70, o: t % 14 });
    bits = bits.filter((b) => { b.x += b.vx + (b.k === 'e' ? Math.sin((t + b.l) / 4) * .3 : 0); b.y += b.vy; return --b.l > 0; });
  }
  const at = (e) => { const r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / S, y = (e.clientY - r.top) / S; return [...hits].reverse().find((h) => x >= h.x && x < h.x + h.w && y >= h.y && y < h.y + h.h); };
  Promise.all(names.map((n) => new Promise((ok, no) => { const im = I[n] = new Image(); im.onload = ok; im.onerror = no; im.src = D + n + '.png' + (cv.dataset.v ? '?v=' + cv.dataset.v : ''); }))).then(() => {
    size(); draw(); cv.dataset.hazir = '1';
    let last = innerWidth; addEventListener('resize', () => { if (innerWidth !== last) { last = innerWidth; car = 1; size(); draw(); } });
    cv.addEventListener('pointermove', (e) => { cv.style.cursor = at(e) ? 'pointer' : ''; });
    cv.addEventListener('click', (e) => { const h = at(e); if (h && mode !== 'dur') h.go(); });
    const show = () => { btn.classList.toggle('oynuyor', mode === 'tam'); btn.hidden = false; };
    btn.addEventListener('click', () => { const was = mode; mode = mode === 'tam' ? 'dur' : 'tam'; keep(mode === 'tam' ? 'oyna' : 'dur'); if (was === 'sakin') arrive(); show(); });
    show(); if (mode === 'tam') { arrive(); draw(); }
    new IntersectionObserver((e) => { seen = e[0].isIntersecting; }).observe(cv);
    setInterval(() => { if (!seen || document.hidden || mode === 'dur') return; n++; if (mode === 'tam') { move(); if (n % 2) step(); draw(); } else if (n % 4 === 0) { step(); draw(); } }, 45);
  });
})();
