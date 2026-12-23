// Ekran görüntüsü seçici: küçük resme basınca o oyunun telefonundaki görüntü değişir; dil değişince görüntü de değişir.
document.querySelectorAll('.game').forEach((game) => {
  const phone = game.querySelector('.phone');
  if (!phone) return;
  const img = phone.querySelector('.shot');
  const cap = phone.querySelector('figcaption');
  const btns = [...game.querySelectorAll('[data-shot]')];
  let cur = btns[0].dataset.shot;
  const lang = () => (document.documentElement.lang === 'tr' ? 'tr' : 'en');
  function show(id) {
    cur = id;
    const l = lang();
    img.src = `${phone.dataset.dir}${l}-${id}.jpg`;
    const name = phone.getAttribute(`data-${l}-${id}`);
    img.alt = `${phone.dataset.name}: ${name}`;
    cap.textContent = name;
    btns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.shot === id)));
  }
  btns.forEach((b) => b.addEventListener('click', () => show(b.dataset.shot)));
  new MutationObserver(() => show(cur)).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  show(cur);
});
