#!/usr/bin/env python3
"""Wstawia sekcję "Twoja branża" + kalkulator do index.html, en/index.html, es/index.html
(zastępuje <section id="dla-kogo"> albo poprzednią wersję między znacznikami). Uruchom z folderu jdstudio."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(os.path.dirname(H))
dane = open(os.path.join(H, "dane.js"), encoding="utf-8").read()
widzet = open(os.path.join(H, "widzet.js"), encoding="utf-8").read()
CSS = open(os.path.join(H, "styl.css"), encoding="utf-8").read()
def txt(lang, key):
    m = re.search(r"\n" + lang + r": \{(.*?)\n\}", dane, re.S).group(1)
    v = re.search(r"\b" + key + r': ("(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\')', m).group(1)
    return v[1:-1]
def blok(lang):
    g = lambda k: txt(lang, k)
    cb = re.search(r"\n  calc: \{(.*?)\n  \}", re.search(r"\n" + lang + r": \{(.*?)\n\}", dane, re.S).group(1), re.S).group(1)
    c = lambda k: (lambda v: v[1:-1])(re.search(r"\b" + k + r': ("(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\')', cb).group(1))
    sl = lambda n, mx, st=1: f'<label class="bz-sl"><span>{c(n)}<output data-v="{n}"></output></span><input type="range" name="bz-{n}" min="0" max="{mx}" step="{st}"></label>'
    nm = lambda n, mx, st: f'<label class="bz-num"><span>{c(n)}</span><span class="bz-in"><input type="number" inputmode="numeric" name="bz-{n}" min="0" max="{mx}" step="{st}"><i>zł</i></span></label>'
    return f"""<!-- branze:start (generuje _narzedzia/branze/wstaw.py) -->
<style>{CSS}</style>
<section id="branze"><div class="wrap">
  <p class="bz-kicker">{g('kicker')}</p>
  <h2>{g('h2')}</h2>
  <p class="sub">{g('sub')}</p>
  <div class="bz-pills" role="group" aria-label="{g('kicker')}"></div>
  <p class="bz-pick" role="status" hidden></p>
  <div class="bz-body" id="bz-body"><div class="bz-inner" inert>
  <div class="bz-rows" aria-live="polite"></div>
  <div class="bz-bottom"><p class="bz-sum">{g('sumA')} <b>~0 h</b> {g('sumB')}<small class="bz-sumsoon" hidden></small></p><p class="bz-hint" hidden>{g('none')}</p><button type="button" class="btn bz-ask">{g('ask')}</button></div>
  <div class="bz-calc" id="kalkulator">
    <div class="bz-in-col">
      <h3>{c('h3')}</h3><p class="bz-csub">{c('sub')}</p>
      {sl('msgs', 80)}{sl('book', 150)}{sl('paper', 25)}{sl('noshow', 40)}
      <div class="bz-nums">{nm('visit', 100000, 10)}{nm('rate', 1000, 5)}</div>
    </div>
    <div class="bz-out" aria-live="polite">
      <p class="bz-total"><span data-o="total"></span><small>{c('rYear')}: <b data-o="year"></b></small></p>
      <p class="bz-calcsoon">{c('calcSoon')}</p>
      <div class="bz-kpi"><p><b data-o="time"></b>{c('rTime')}</p><p><b data-o="tval"></b>{c('rTimeVal')}</p><p><b data-o="noshow"></b>{c('rNoshow')}</p></div>
      <div class="bz-bars"><p>{c('barNow')} <span data-o="nowH"></span></p><div class="bz-bar now"><i></i></div><p>{c('barAfter')} <span data-o="aftH"></span></p><div class="bz-bar aft"><i></i></div></div>
      <p class="bz-pay" data-o="payback" hidden></p>
      <button type="button" class="btn bz-cta">{c('cta')}</button>
      <p class="bz-note">{c('note')}</p>
    </div>
  </div>
  </div></div>
</div></section>
<script>{dane}
{widzet}</script>
<!-- branze:end -->"""
for lang, path in [("pl", "index.html"), ("en", "en/index.html"), ("es", "es/index.html")]:
    p = os.path.join(SITE, path); s = open(p, encoding="utf-8").read()
    new = blok(lang)
    if "<!-- branze:start" in s:
        s = re.sub(r"<!-- branze:start.*?<!-- branze:end -->", lambda m: new, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r'<section id="dla-kogo".*?</section>', lambda m: new, s, count=1, flags=re.S)
        if n != 1: sys.exit(f"{path}: nie znalazłem sekcji dla-kogo")
    open(p, "w", encoding="utf-8").write(s); print("ok", path)
