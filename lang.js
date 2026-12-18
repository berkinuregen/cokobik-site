(function () {
  var saved = localStorage.getItem('lang');
  var lang = saved || ((navigator.language || 'en').toLowerCase().indexOf('tr') === 0 ? 'tr' : 'en');
  document.documentElement.lang = lang;
  window.toggleLang = function () {
    lang = lang === 'tr' ? 'en' : 'tr';
    document.documentElement.lang = lang; localStorage.setItem('lang', lang);
  };
})();
