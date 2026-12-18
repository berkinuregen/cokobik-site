// Ana sayfadaki piksel gece sahnesi: orman, yıldızlar, kamp ateşi ve kıvılcımlar.
// Sahne, ekran genişliğine göre tam sayı ölçekle (2x/3x/4x) baştan çizilir; pikseller hep keskin kalır.
(() => {
  const cv = document.getElementById('sahne');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const H = 150;
  const camp = new Image(); camp.src = '/img/kamp.png';
  const fire = new Image(); fire.src = '/img/ates-kare.png';
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W = 0, s = 1, stars = [], trees = [], sparks = [], fx = 0;

  const rnd = (seed) => () => ((seed = (seed * 16807) % 2147483647) / 2147483647);

  function layout() {
    const w = cv.parentElement.clientWidth;
    s = w >= 1100 ? 4 : w >= 640 ? 3 : 2;
    W = Math.ceil(w / s);
    cv.width = W; cv.height = H;
    cv.style.width = W * s + 'px'; cv.style.height = H * s + 'px';
    fx = w >= 900 ? Math.round(W * 0.7) : Math.round(W / 2);
    const r = rnd(7);
    stars = Array.from({ length: Math.round(W / 5) }, () => ({ x: Math.floor(r() * W), y: Math.floor(r() * 70), b: r() }));
    trees = [];
    for (let x = -8; x < W + 8; x += 9 + Math.floor(r() * 14)) {
      const near = Math.abs(x - fx) < 60;
      if (near && r() < 0.85) continue;
      trees.push({ x, h: 24 + Math.floor(r() * 30), far: r() < 0.4 });
    }
    trees.sort((a, b) => b.far - a.far);
  }

  function pine(x, base, h, dark, lit) {
    // basit çam: üst üste daralan katlar; ateşe bakan kenar ışık alır
    const litSide = x < fx ? 1 : -1;
    for (let y = 0; y < h; y++) {
      const t = y / h;
      const half = Math.max(1, Math.round((1 - ((y % 9) / 9) * 0.35) * t * h * 0.28));
      ctx.fillStyle = dark;
      ctx.fillRect(x - half, base - h + y, half * 2 + 1, 1);
      if (lit && y > 3) {
        ctx.fillStyle = lit;
        ctx.fillRect(litSide > 0 ? x + half : x - half, base - h + y, 1, 1);
      }
    }
    ctx.fillStyle = '#211710';
    ctx.fillRect(x, base - 3, 1, 3);
  }

  function draw(t) {
    // gökyüzü: dört bant
    const bands = ['#0c1410', '#0f1a13', '#122017', '#16271b'];
    bands.forEach((c, i) => { ctx.fillStyle = c; ctx.fillRect(0, i * 22, W, 22); });
    ctx.fillStyle = bands[3]; ctx.fillRect(0, 88, W, H - 88);
    // yıldızlar (birkaçı yavaşça göz kırpar)
    for (const st of stars) {
      const on = still || st.b < 0.85 || Math.sin(t / 900 + st.x) > -0.3;
      if (!on) continue;
      ctx.fillStyle = st.b > 0.92 ? '#fdcf52' : st.b > 0.5 ? '#b9a68a' : '#5e5a48';
      ctx.fillRect(st.x, st.y, 1, 1);
    }
    const ground = H - 22;
    // uzak tepeler
    ctx.fillStyle = '#0b2412';
    for (let x = 0; x < W; x++) {
      const y = ground - 14 - Math.round(6 * Math.sin(x / 23) + 4 * Math.sin(x / 9 + 1));
      ctx.fillRect(x, y, 1, ground - y);
    }
    for (const tr of trees) pine(tr.x, ground + 1, tr.far ? Math.round(tr.h * 0.75) : tr.h, tr.far ? '#06200d' : '#03320b', tr.far ? null : '#0f7f1e');
    // zemin: çim kenarı + toprak
    ctx.fillStyle = '#106b22'; ctx.fillRect(0, ground, W, 1);
    ctx.fillStyle = '#0a3a16'; ctx.fillRect(0, ground + 1, W, 2);
    ctx.fillStyle = '#2e1c11'; ctx.fillRect(0, ground + 3, W, H - ground - 3);
    // ateşin toprağa vurduğu ışık (titreyen, dithered)
    const glow = 34 + (still ? 0 : Math.round(2 * Math.sin(t / 140)));
    for (let y = ground; y < H; y++) {
      for (let x = fx - glow; x < fx + glow; x++) {
        const dx = (x - fx) / glow, dy = (y - ground - 2) / 10;
        const d = dx * dx + dy * dy;
        if (d < 0.35 || (d < 1 && (x + y) % 2 === 0)) {
          ctx.fillStyle = d < 0.35 ? '#6e4628' : '#4a2c1c';
          ctx.fillRect(x, y, 1, 1);
        }
      }
    }
    // kamp (kütükler + kediler), sonra alev
    const cx = fx - 80, cy = ground + 3 - 42;
    if (camp.complete) ctx.drawImage(camp, cx, cy);
    const f = still ? 0 : Math.floor(t / 130) % 3;
    if (fire.complete) ctx.drawImage(fire, f * 16, 0, 16, 18, fx - 8, cy + 42 - 9 - 16, 16, 18);
    // kıvılcımlar
    if (!still) {
      if (Math.random() < 0.08) sparks.push({ x: fx - 3 + Math.random() * 6, y: cy + 20, v: 0.25 + Math.random() * 0.3, l: 0 });
      sparks = sparks.filter((p) => p.l < 90);
      for (const p of sparks) {
        p.l++; p.y -= p.v; p.x += Math.sin((p.l + p.y) / 9) * 0.25;
        ctx.fillStyle = p.l < 40 ? '#fdcf52' : p.l < 70 ? '#f2933a' : '#a8322a';
        ctx.fillRect(Math.round(p.x), Math.round(p.y), 1, 1);
      }
    }
  }

  let last = 0;
  function loop(t) {
    if (t - last > 33) { draw(t); last = t; }
    requestAnimationFrame(loop);
  }
  layout();
  addEventListener('resize', () => { layout(); draw(performance.now()); });
  Promise.all([camp.decode(), fire.decode()]).catch(() => {}).then(() => {
    if (still) draw(0); else requestAnimationFrame(loop);
  });
})();
