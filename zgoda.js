/* Zgoda na Google Analytics 4 (JDStudio.pl).
   Przed zgodą nie ładujemy niczego od Google. Wybór w localStorage, ponawiany po 6 miesiącach.
   Stopka: element z atrybutem data-cc-settings otwiera okienko ponownie. */
(function () {
  'use strict';
  var GA_ID = 'G-XZL7FM6B0V';
  var KEY = 'jd-zgoda-cookies';
  var MAX_AGE = 1000 * 60 * 60 * 24 * 182; // ok. 6 miesięcy
  var lang = (document.documentElement.lang || 'pl').slice(0, 2);
  var T = {
    pl: {
      title: 'Statystyki i pliki cookies',
      text: 'Za Twoją zgodą korzystam z Google Analytics, żeby sprawdzać, jak odwiedzający korzystają ze strony. To tylko zbiorcze statystyki, bez reklam. Bez zgody strona działa tak samo.',
      short: 'Zgoda na cookies Google Analytics? Tylko zbiorcze statystyki, bez reklam.',
      more: 'Polityka prywatności', href: '/polityka-prywatnosci',
      yes: 'Akceptuję', no: 'Odrzucam',
      now: { granted: 'Obecnie: zgoda udzielona.', denied: 'Obecnie: zgoda odrzucona.' },
      saved: { granted: 'Zapisano: zgoda na statystyki.', denied: 'Zapisano: bez statystyk.' }
    },
    en: {
      title: 'Statistics and cookies',
      text: 'With your consent I use Google Analytics to see how visitors use this website. Only aggregated statistics, no advertising. Without consent the website works exactly the same.',
      short: 'Allow Google Analytics cookies? Only aggregated statistics, no advertising.',
      more: 'Privacy policy', href: '/en/privacy',
      yes: 'Accept', no: 'Reject',
      now: { granted: 'Current choice: accepted.', denied: 'Current choice: rejected.' },
      saved: { granted: 'Saved: statistics allowed.', denied: 'Saved: no statistics.' }
    },
    es: {
      title: 'Estadísticas y cookies',
      text: 'Con tu consentimiento uso Google Analytics para ver cómo se utiliza la página. Solo estadísticas agregadas, sin publicidad. Sin consentimiento la página funciona igual.',
      short: '¿Aceptas cookies de Google Analytics? Solo estadísticas, sin publicidad.',
      more: 'Política de privacidad', href: '/es/privacidad',
      yes: 'Acepto', no: 'Rechazo',
      now: { granted: 'Elección actual: aceptado.', denied: 'Elección actual: rechazado.' },
      saved: { granted: 'Guardado: estadísticas permitidas.', denied: 'Guardado: sin estadísticas.' }
    }
  };
  var t = T[lang] || T.pl;

  function read() {
    try {
      var d = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (d && (d.v === 'granted' || d.v === 'denied') && Date.now() - d.t < MAX_AGE) return d.v;
    } catch (e) {}
    return null;
  }
  function save(v) {
    try { localStorage.setItem(KEY, JSON.stringify({ v: v, t: Date.now() })); } catch (e) {}
  }

  var loaded = false;
  function gtag() { window.dataLayer.push(arguments); }
  function startGA() {
    window['ga-disable-' + GA_ID] = false;
    if (loaded) { gtag('consent', 'update', { analytics_storage: 'granted' }); return; }
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = gtag;
    gtag('consent', 'default', {
      analytics_storage: 'granted',
      ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'
    });
    gtag('set', { allow_google_signals: false, allow_ad_personalization_signals: false });
    gtag('js', new Date());
    gtag('config', GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }
  function stopGA() {
    window['ga-disable-' + GA_ID] = true;
    if (loaded) gtag('consent', 'update', { analytics_storage: 'denied' });
    // usuń cookies _ga i _ga_* dla tej domeny i domen nadrzędnych
    var parts = location.hostname.split('.'), domains = [''];
    for (var i = 0; i < parts.length - 1; i++) {
      var d = parts.slice(i).join('.');
      domains.push('; domain=' + d, '; domain=.' + d);
    }
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name === '_ga' || name.indexOf('_ga_') === 0) {
        domains.forEach(function (dm) {
          document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + dm;
        });
      }
    });
  }

  var css =
    '.cc-box{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:60;max-width:440px;margin:0;' +
    'background:#111112;color:#F5F1E8;border:1px solid #333338;border-radius:18px;padding:16px 18px;' +
    'font:15px/1.55 Manrope,system-ui,-apple-system,"Segoe UI",sans-serif;box-shadow:0 24px 60px -18px rgba(0,0,0,.9);' +
    'animation:cc-in .3s ease-out both}' +
    '.cc-box[hidden]{display:none}' +
    '.cc-box h2{margin:0 0 6px;font:700 16px/1.3 Manrope,system-ui,sans-serif;letter-spacing:0;color:#F5F1E8}' +
    '.cc-box p{margin:0 0 12px;color:#D6D2CA;font-size:14px}' +
    '.cc-box a{display:inline;margin:0;padding:0;border:0;border-radius:0;background:none;color:#8FBCFF;text-decoration:underline;text-underline-offset:2px}' +
    '.cc-st{display:block;margin-top:4px;color:#BDBAB2}' +
    '.cc-row{display:flex;gap:10px}' +
    '.cc-row button{flex:1 1 0;min-height:44px;padding:10px 14px;border-radius:999px;border:1px solid #5A5F69;background:#1C1D21;' +
    'color:#F5F1E8;font:700 15px Manrope,system-ui,sans-serif;cursor:pointer;transition:background .2s,border-color .2s}' +
    '.cc-row button:hover{background:#26282D;border-color:#B9C3D1}' +
    '.cc-box :focus-visible{outline:2px solid #8FBCFF;outline-offset:2px}' +
    'html.cc-on .ai-btn,html.cc-on .fab,html.cc-on .cmenu{translate:0 calc(-1 * var(--cc-h,0px))}' +
    'html.cc-on body{padding-bottom:var(--cc-h,0px)}' +
    '.cc-s{display:none}' +
    '.cc-msg{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '@keyframes cc-in{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}' +
    '@media (min-width:700px){.cc-box{left:20px;right:auto;bottom:calc(20px + env(safe-area-inset-bottom,0px))}html.cc-on .ai-btn,html.cc-on .fab,html.cc-on .cmenu{translate:none}html.cc-on body{padding-bottom:0}}' +
    // telefon (także poziomo): niski pasek przy dolnej krawędzi, krótki tekst, nagłówek tylko dla czytników
    '@media (max-width:699px),(max-height:500px){.cc-box{left:0;right:0;bottom:0;max-width:none;border-width:1px 0 0;border-radius:16px 16px 0 0;' +
    'padding:9px max(16px,env(safe-area-inset-right,0px)) calc(9px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));box-shadow:0 -12px 30px -14px rgba(0,0,0,.9)}' +
    '.cc-box h2{position:absolute;width:1px;height:1px;margin:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '.cc-box p{font-size:13px;line-height:1.4;margin-bottom:8px}.cc-l{display:none}.cc-s{display:inline}.cc-st{margin-top:2px}' +
    '.cc-row button{padding:8px 12px}' +
    'html.cc-on .ai-btn,html.cc-on .fab,html.cc-on .cmenu{translate:0 calc(-1 * var(--cc-h,0px))}html.cc-on body{padding-bottom:var(--cc-h,0px)}}' +
    '@media (prefers-reduced-motion:reduce){.cc-box{animation:none}.cc-row button{transition:none}}';

  var box, status, live, opener, ro;
  function build() {
    var st = document.createElement('style');
    st.textContent = css;
    document.head.appendChild(st);
    box = document.createElement('div');
    box.className = 'cc-box';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'false');
    box.setAttribute('aria-labelledby', 'cc-title');
    box.setAttribute('aria-describedby', 'cc-text');
    box.hidden = true;
    box.innerHTML =
      '<h2 id="cc-title"></h2><p id="cc-text"><span class="cc-l"></span><span class="cc-s"></span> <a></a><span class="cc-st"></span></p>' +
      '<div class="cc-row"><button type="button" data-v="granted"></button><button type="button" data-v="denied"></button></div>';
    box.querySelector('h2').textContent = t.title;
    box.querySelector('.cc-l').textContent = t.text;
    box.querySelector('.cc-s').textContent = t.short;
    var a = box.querySelector('a'); a.textContent = t.more; a.href = t.href;
    status = box.querySelector('.cc-st');
    var b = box.querySelectorAll('button');
    b[0].textContent = t.yes; b[1].textContent = t.no;
    box.addEventListener('click', function (e) {
      var v = e.target.getAttribute && e.target.getAttribute('data-v');
      if (v) choose(v);
    });
    box.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && read()) { e.preventDefault(); close(); }
    });
    live = document.createElement('div');
    live.className = 'cc-msg';
    live.setAttribute('role', 'status');
    document.body.insertBefore(box, document.body.firstChild);
    document.body.appendChild(live);
    if (window.ResizeObserver) ro = new ResizeObserver(setH);
  }
  function setH() {
    if (box && !box.hidden) document.documentElement.style.setProperty('--cc-h', (box.offsetHeight + 12) + 'px');
  }
  function open(focus) {
    if (!box) build();
    var cur = read();
    status.textContent = cur ? t.now[cur] : '';
    status.hidden = !cur;
    box.hidden = false;
    document.documentElement.classList.add('cc-on');
    setH();
    if (ro) ro.observe(box);
    if (focus) box.querySelector('button').focus();
  }
  function close() {
    box.hidden = true;
    document.documentElement.classList.remove('cc-on');
    if (ro) ro.unobserve(box);
    if (opener && document.contains(opener)) opener.focus();
    opener = null;
  }
  function choose(v) {
    save(v);
    if (v === 'granted') startGA(); else stopGA();
    live.textContent = t.saved[v];
    close();
  }

  function init() {
    var cur = read();
    if (cur === 'granted') startGA();
    else if (cur === 'denied') stopGA();
    else open(false);
    document.addEventListener('click', function (e) {
      var el = e.target.closest && e.target.closest('[data-cc-settings]');
      if (!el) return;
      e.preventDefault();
      opener = el;
      open(true);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === ' ' && e.target.closest && e.target.closest('a[data-cc-settings]')) {
        e.preventDefault(); opener = e.target; open(true);
      }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
