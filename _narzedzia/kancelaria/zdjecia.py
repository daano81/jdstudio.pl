#!/usr/bin/env python3
"""Obrazy do /przyklad-kancelaria z dwóch zdjęć gabinetu: gabinet.jpg (poziome) i gabinet-pion.jpg (telefon).
Użycie: zdjecia.py folder_z_tymi_plikami   Zapisuje img/kancelaria-* i zdjecia.json.
Podmiana zdjęcia: nowy plik o tej samej nazwie, w razie potrzeby inne kadry w kadry.json (piksele x0,y0,x1,y1), potem buduj.py."""
import sys,os,io,glob,json,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
T=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(T))
def zgas(im):
    """ten sam kadr przed zapaleniem światła: jasne, ciepłe miejsca przygaszone, całość chłodniejsza"""
    a=np.asarray(im,np.float32)/255;l=a@np.array([.3,.59,.11],np.float32)
    b=np.asarray(Image.fromarray((l*255).astype('uint8')).filter(ImageFilter.GaussianBlur(im.width/28)),np.float32)/255
    m=np.maximum(b,l*.8);a=l[...,None]*.5+a*.5
    a=a*(.09/(.10+m*1.25))[...,None]*np.array([.92,1,1.12],np.float32)*2.5
    return Image.fromarray((np.clip(a,0,.5)*255).astype('uint8'))
def rozmyj(im,pola):
    """nieczytelne napisy na papierach: wielokąty z pliku rozmyj w kadry.json (piksele oryginału), miękki brzeg"""
    m=Image.new('L',im.size);d=ImageDraw.Draw(m)
    for w in pola:d.polygon([tuple(p) for p in w],fill=255)
    return Image.composite(im.filter(ImageFilter.GaussianBlur(9)),im,m.filter(ImageFilter.GaussianBlur(6)))
def wyrownaj(im,cel):
    """zbliża średnią jasność do celu, bez przepalania"""
    a=np.asarray(im,np.float32)/255;l=float((a@np.array([.3,.59,.11],np.float32)).mean()*255);g=np.log(cel/255)/np.log(l/255);g=1+(g-1)*.8
    return Image.fromarray((np.clip(a**g,0,1)*255).astype('uint8'))
def lustro(im):
    n=Image.new('RGB',(im.width*2,im.height));n.paste(im);n.paste(im.transpose(Image.FLIP_LEFT_RIGHT),(im.width,0));return n
if __name__=='__main__':
    for f in glob.glob(R+'/img/kancelaria-*'):os.remove(f)
    W={}
    for n,p in json.load(open(T+'/kadry.json')).items():
        f=f'{sys.argv[1]}/{p["plik"]}'
        if p.get('opcja') and not os.path.exists(f):print(n,'brak pliku, pozycja bez zdjęcia');continue
        im=Image.open(f).convert('RGB')
        if p.get('rozmyj'):im=rozmyj(im,p['rozmyj'])
        if 'kadr' in p:im=im.crop(p['kadr'])
        if p.get('lustro'):im=lustro(im)
        if p.get('zgas'):im=zgas(im)
        if p.get('jasnosc'):im=wyrownaj(im,p['jasnosc'])
        w,h=im.size;W[n]=dict(w=p['szer'][-1],h=round(p['szer'][-1]*h/w),webp=[]);kb=[]
        for x in p['szer']:
            o=im.resize((x,round(x*h/w)),Image.LANCZOS)
            if x>w:o=o.filter(ImageFilter.UnsharpMask(1.6,55,2))
            b=io.BytesIO();o.save(b,'WEBP',quality=p['jakosc'],method=6);b=b.getvalue()
            s=f'/img/kancelaria-{n}-{x}.{hashlib.md5(b).hexdigest()[:8]}.webp';open(R+s,'wb').write(b);W[n]['webp'].append([s,x]);kb.append(len(b)//1024)
        print(n,(w,h),'->',W[n]['w'],W[n]['h'],kb,'KB')
    json.dump(W,open(T+'/zdjecia.json','w'),indent=1)
