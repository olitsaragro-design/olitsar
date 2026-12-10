/* Облік контактів у GA4: кліки на телефон, Telegram, Viber, WhatsApp на всіх сторінках.
   Посилання, які вже мають власний onclick з gtag (липка мобільна панель .mbar), не дублюємо.
   Події: click_call, click_telegram, click_viber, click_whatsapp; параметри place (блок сторінки) і page. */
(function () {
  function kind(href) {
    if (/^tel:/i.test(href)) return 'click_call';
    if (/^https?:\/\/(t\.me|telegram\.me)\//i.test(href) || /^tg:/i.test(href)) return 'click_telegram';
    if (/^viber:/i.test(href)) return 'click_viber';
    if (/^https?:\/\/(wa\.me|api\.whatsapp\.com)\//i.test(href)) return 'click_whatsapp';
    return null;
  }
  function place(a) {
    if (a.closest('nav,header')) return 'nav';
    if (a.closest('footer')) return 'footer';
    const s = a.closest('section[id],div[id]');
    return s ? s.id : 'page';
  }
  document.addEventListener('click', function (e) {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    const ev = kind(a.getAttribute('href') || '');
    if (!ev) return;
    const own = a.getAttribute('onclick');
    if (own && own.indexOf('gtag') !== -1) return;
    try { gtag('event', ev, { place: place(a), page: location.pathname }); } catch (_) {}
  }, true);
})();
