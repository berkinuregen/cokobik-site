// Meowtown ekran görüntüsü seçici: küçük resme basınca telefondaki görüntü değişir; dil değişince görüntü de değişir.
(() => {
  const phone = document.querySelector('.phone');
  if (!phone) return;
  const img = document.getElementById('shot');
  const cap = document.getElementById('shot-cap');
  const btns = [...document.querySelectorAll('[data-shot]')];
  let cur = btns[0].dataset.shot;
  const lang = () => (document.documentElement.lang === 'tr' ? 'tr' : 'en');
  function show(id) {
    cur = id;
    const l = lang();
    img.src = `/img/shots/${l}-${id}.jpg`;
    const name = phone.getAttribute(`data-${l}-${id}`);
    img.alt = 'Meowtown: ' + name;
    cap.textContent = name;
    btns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.shot === id)));
  }
  btns.forEach((b) => b.addEventListener('click', () => show(b.dataset.shot)));
  new MutationObserver(() => show(cur)).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  show(cur);
})();
