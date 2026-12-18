// Generuje podglad.jpg (PL), podglad-en.jpg, podglad-es.jpg z podglad.html. Uruchom z katalogu repo: node _narzedzia/podglad/zrob.js
// Wymaga playwright-core (np. /tmp/pw/node_modules) i Pythona (serwer lokalny). Potem: zmniejsz do JPG <150 KB (robi to ten skrypt przez Pythona/Pillow).
const {spawn,execFileSync}=require('child_process');
const pw=process.env.PW||'/tmp/pw/node_modules/playwright-core';
const {chromium}=require(pw);
(async()=>{
 const srv=spawn('python3',['-m','http.server','8799'],{stdio:'ignore'});await new Promise(r=>setTimeout(r,800));
 const exe=process.env.CHROME||process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell';
 const b=await chromium.launch({executablePath:exe});
 try{for(const [lang,out] of [['pl','podglad.jpg'],['en','podglad-en.jpg'],['es','podglad-es.jpg']]){
  const p=await b.newPage({viewport:{width:1200,height:630}});
  await p.goto('http://localhost:8799/_narzedzia/podglad/podglad.html?lang='+lang,{waitUntil:'networkidle'});
  await p.evaluate(()=>document.fonts.ready);
  const over=await p.evaluate(()=>{const b=document.querySelector('.box').getBoundingClientRect();return b.bottom>630||[...document.querySelectorAll('h1 span')].some(s=>s.scrollWidth>660)});
  if(over)console.log('UWAGA: tekst wychodzi poza obszar',lang);
  await p.screenshot({path:'/tmp/podglad-'+lang+'.png'});await p.close();
  execFileSync('python3',['-c',`from PIL import Image;import os
im=Image.open('/tmp/podglad-${lang}.png').convert('RGB')
for q in range(88,50,-4):
  im.save('${out}','JPEG',quality=q,optimize=True,progressive=True)
  if os.path.getsize('${out}')<150000: break
print('${out}',q,os.path.getsize('${out}'))`],{stdio:'inherit'});
 }}finally{await b.close();srv.kill()}
})();
