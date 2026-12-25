#!/usr/bin/env python3
"""strona.html (szablon) + zdjecia.json (robi go zdjecia.py) -> /przyklad-kancelaria.html
Znaczniki: @@SRC:zdjęcie@@, @@SET:zdjęcie@@, @@IMG:zdjęcie:sizes:alt:par:lazy@@ (par = paralaksa), @@FOT:zdjęcie@@ (blat z przedmiotami przy sprawie; puste, gdy zdjęcia nie ma)"""
import os,re,json
T=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(T))
Z=json.load(open(T+'/zdjecia.json'));s=open(T+'/strona.html',encoding='utf-8').read()
zb=lambda n:', '.join(f'{p} {x}w' for p,x in Z[n]['webp']);sr=lambda n:Z[n]["webp"][-1 if len(Z[n]["webp"])<3 else 1][0]
def img(m):
    n,r=m[1].split(':',1);sz,alt,par,lz=re.match(r'(.*?(?:vw|px)):(.*):(par|):(lazy|)$',r).groups();z=Z[n]
    return f'<picture{" data-par" if par else ""}><img src="{sr(n)}" srcset="{zb(n)}" sizes="{sz}" width="{z["w"]}" height="{z["h"]}" alt="{alt}"{" loading=lazy" if lz else ""} decoding="async"></picture>'
s=re.sub('@@SRC:(.*?)@@',lambda m:sr(m[1]),s);s=re.sub('@@SET:(.*?)@@',lambda m:zb(m[1]),s);s=re.sub('@@IMG:(.*?)@@',img,s)
def fot(m):
    n=m[1]
    if n not in Z:return ''
    z=Z[n];return f'<span class="fot"><picture><source media="(max-width:860px)" srcset="{zb(n+"-tel")}" sizes="52vw"><img src="{sr(n)}" srcset="{zb(n)}" sizes="42vw" width="{z["w"]}" height="{z["h"]}" alt="" loading="lazy" decoding="async"></picture></span>'
s=re.sub('@@FOT:(.*?)@@',fot,s)
assert '@@' not in s
open(R+'/przyklad-kancelaria.html','w',encoding='utf-8').write(s)
