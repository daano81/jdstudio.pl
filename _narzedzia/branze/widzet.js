/* Sekcja "Twoja branża" + kalkulator (jdstudio.pl). Dane: dane.js */
(function(){
  var root=document.getElementById('branze'); if(!root||!window.JD_BRANZE) return;
  var lang=(document.documentElement.lang||'pl').slice(0,2), D=JD_BRANZE[lang]||JD_BRANZE.pl, P=JD_BRANZE.pl, C=D.calc;
  var list=D.list.map(function(b,i){var pb=P.list[i];return {id:pb.id,name:b.name,calc:pb.calc,items:b.items.map(function(it,j){var p=pb.items[j];
    return lang==='pl'?{tag:p[0],t:p[1],now:p[2],aft:p[3],h:p[4],soon:!!p[5],link:p[6]}:{tag:p[0],t:it[0],now:it[1],aft:it[2],h:p[4],soon:!!p[5]}})}});
  var cur=-1, sel={}, fmt=function(n,d){return n.toLocaleString(lang==='en'?'en-GB':lang==='es'?'es-ES':'pl-PL',{maximumFractionDigits:d||0})};
  var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  var pills=root.querySelector('.bz-pills'), rows=root.querySelector('.bz-rows'), sumH=root.querySelector('.bz-sum b'), ask=root.querySelector('.bz-ask'), hint=root.querySelector('.bz-hint');
  /* 2026-12-19: na start widać tylko przyciski branż; treść (karty + podsumowanie + kalkulator) rozwija się po kliknięciu.
     Ponowne kliknięcie aktywnej branży zwija treść. */
  var body=root.querySelector('.bz-body'), inner=root.querySelector('.bz-inner'), pickHint=root.querySelector('.bz-pick');
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  list.forEach(function(b,i){var x=document.createElement('button');x.type='button';x.className='bz-pill';x.textContent=b.name;x.setAttribute('aria-expanded','false');x.setAttribute('aria-controls','bz-body');
    x.addEventListener('click',function(){if(cur===i&&body.classList.contains('open'))toggle(false);else{pick(i);toggle(true)}});pills.appendChild(x)});
  function toggle(o){var was=body.classList.contains('open');body.classList.toggle('open',o);body.classList.remove('done');pickHint.hidden=true;pills.classList.remove('nudge');
    if(o){inner.removeAttribute('inert');if(was&&!rm){inner.classList.remove('swap');void inner.offsetWidth;inner.classList.add('swap')}
      if(rm||was)body.classList.add('done');
      setTimeout(function(){body.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'})},was?0:60)}
    else{inner.setAttribute('inert','');cur=-1;var r=pills.getBoundingClientRect();if(r.top<0)pills.scrollIntoView({behavior:rm?'auto':'smooth',block:'center'})}
    [].forEach.call(pills.children,function(p,k){p.setAttribute('aria-expanded',o&&k===cur?'true':'false')})}
  body.addEventListener('transitionend',function(e){if(e.target===body&&body.classList.contains('open'))body.classList.add('done')});
  /* link "Kalkulator" z menu, gdy żadna branża nie jest wybrana: prowadzi do przycisków branż z podpowiedzią */
  function needPick(){pickHint.textContent=D.pick;pickHint.hidden=false;pills.classList.remove('nudge');void pills.offsetWidth;pills.classList.add('nudge');
    root.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'})}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href="#kalkulator"]');if(a&&!body.classList.contains('open')){e.preventDefault();needPick()}});
  if(location.hash==='#kalkulator')setTimeout(needPick,300);
  function pick(i){cur=i;sel={};
    var b=list[i];/* link do przykładu leży obok przycisku karty (nie w nim), więc jego kliknięcie nie zaznacza karty */
    rows.innerHTML=b.items.map(function(it,k){return (it.link?'<div class="bz-cell">':'')+'<button type="button" class="bz-row" aria-pressed="false" data-k="'+k+'">'+
      '<span class="bz-head"><span class="bz-tag bz-'+it.tag+'">'+esc(D.tags[it.tag])+'</span><strong>'+esc(it.t)+(it.soon?' <span class="bz-tag bz-soon">'+esc(D.soon)+'</span>':'')+'</strong><span class="bz-h">−'+fmt(it.h,1)+' '+esc(D.perWeek)+'</span><span class="bz-check" aria-hidden="true"></span></span>'+
      '<span class="bz-cmp"><span class="bz-now"><em>'+esc(D.now)+'</em>'+esc(it.now)+'</span><span class="bz-aft"><em>'+esc(D.after)+'</em>'+esc(it.aft)+'</span></span></button>'+(it.link?'<a class="bz-more" href="'+esc(it.link)+'" aria-label="Zobacz przykład: '+esc(it.t)+'">Zobacz przykład</a></div>':'')}).join('');
    /* na start zaznaczone 3 pierwsze dostępne rozwiązania (bez „wkrótce”), żeby od razu było widać przykładowy zysk */
    var n=0;[].forEach.call(rows.querySelectorAll('.bz-row'),function(r){var k=+r.dataset.k;if(!b.items[k].soon&&n<3){n++;sel[k]=true;r.setAttribute('aria-pressed','true')}
      r.addEventListener('click',function(){sel[k]=!sel[k];r.setAttribute('aria-pressed',sel[k]?'true':'false');sum()})});
    sum();setCalc(b.calc);}
  function sum(){var b=list[cur],h=0,hs=0,ss=root.querySelector('.bz-sumsoon');b.items.forEach(function(it,k){if(sel[k]){h+=it.h;if(it.soon)hs+=it.h}});ss.hidden=!hs;ss.textContent=D.sumSoon.replace('{h}',fmt(hs,1));sumH.textContent='~'+fmt(h,1)+' '+C.h;hint.hidden=true}
  /* kalkulator */
  var F=['msgs','book','paper','noshow','visit','rate'], inp={};
  F.forEach(function(f){inp[f]=root.querySelector('[name="bz-'+f+'"]');inp[f].addEventListener('input',calc)});
  function setCalc(v){F.forEach(function(f,i){inp[f].value=v[i]});calc()}
  var out=function(n){return root.querySelector('[data-o="'+n+'"]')}, last={h:0,z:0};
  function calc(){var g=function(f){var x=parseFloat(inp[f].value);return isFinite(x)&&x>0?x:0};
    F.slice(0,4).forEach(function(f){var o=root.querySelector('[data-v="'+f+'"]');if(o)o.textContent=fmt(g(f))+(f==='paper'?' '+C.h:'')});
    var mH=g('msgs')*6*3/60, bH=g('book')*4/60, pH=g('paper'), now=mH+bH+pH, aft=mH*.35+bH*.3+pH*.5, sw=now-aft, sm=sw*4.33;
    var tv=sm*g('rate'), nr=g('noshow')*.4*g('visit'), tot=tv+nr;
    out('time').textContent=fmt(sm)+' '+C.h; out('tval').textContent=fmt(Math.round(tv/10)*10)+' '+C.zl;
    out('noshow').textContent=fmt(Math.round(nr/10)*10)+' '+C.zl; out('total').textContent=fmt(Math.round(tot/10)*10)+' '+C.perMonth;
    out('year').textContent=fmt(Math.round(tot*12/100)*100)+' '+C.zl;
    out('nowH').textContent=fmt(now,1)+' '+D.perWeek; out('aftH').textContent=fmt(aft,1)+' '+D.perWeek;
    root.querySelector('.bz-bar.now i').style.width=now>0?'100%':'0';root.querySelector('.bz-bar.aft i').style.width=now>0?(aft/now*100)+'%':'0';
    /* zwrot kosztu asystenta: tylko wiadomości i umawianie (bez przypomnień i papierologii) */
    var net=(mH*.65+bH*.7)*4.33*g('rate')-79, pb=out('payback'); if(net>0){var d=Math.ceil(990/(net/30));pb.textContent=d<7?C.paybackFast:C.payback.replace('{d}',fmt(d));pb.hidden=false}else pb.hidden=true;
    last={h:Math.round(sm),z:Math.round(tot/10)*10}}
  /* przejście do formularza z gotowym opisem */
  function toForm(withItems){var b=list[cur],picked=b.items.filter(function(it,k){return sel[k]}).map(function(it){return '- '+it.t+(it.soon?' ('+D.soon.toLowerCase()+')':'')});
    if(withItems&&!picked.length){hint.hidden=false;return}
    var t=document.getElementById('t'),m=document.getElementById('m');
    if(t)[].forEach.call(t.options,function(o){if(o.text===D.form.topic)t.value=o.value});
    if(m){var txt=D.form.lead.replace('{b}',b.name.toLowerCase())+(picked.length?'\n'+picked.join('\n'):'')+'\n'+D.form.calc.replace('{h}',fmt(last.h)).replace('{z}',fmt(last.z));
      if(!m.value||m.dataset.bz)m.value=txt,m.dataset.bz='1'}
    var k=document.getElementById('kontakt');if(k)k.scrollIntoView({behavior:'smooth'});var n=document.getElementById('n');if(n)setTimeout(function(){n.focus({preventScroll:true})},600)}
  ask.addEventListener('click',function(){toForm(true)});root.querySelector('.bz-cta').addEventListener('click',function(){toForm(false)});
  calc();
})();
