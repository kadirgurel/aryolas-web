#!/usr/bin/env python3
"""yayin/ klasörünü yayından önce denetler. Hata varsa yükleme durur, canlı site olduğu gibi kalır."""
import json, re, sys
from pathlib import Path
Y=Path(__file__).parent/'yayin'; H=[]; basliklar={}
for f in sorted(Y.rglob('*.html')):
    h=f.read_text('utf-8'); ad=str(f.relative_to(Y))
    adres=re.findall(r'(?:href|src)="(/[^"]*)"',h)+[x.split()[0] for s in re.findall(r'srcset="([^"]+)"',h) for x in s.split(', ')]
    for u in adres:
        u=u.split('?')[0]; t=Y/u.lstrip('/'); t=t/'index.html' if u.endswith('/') else t
        if not t.exists(): H.append(f'{ad}: kırık bağlantı {u}')
    for j in re.findall(r'ld\+json">(.*?)</script>',h,re.S):
        try: json.loads(j)
        except ValueError as e: H.append(f'{ad}: yapılandırılmış veri bozuk ({e})')
    if h.count('<h1')!=1: H.append(f'{ad}: tek bir ana başlık olmalı')
    if '[[' in h or '{M}' in h: H.append(f'{ad}: işlenmemiş metin kalmış')
    b=re.search('<title>(.*?)</title>',h)[1]
    if b in basliklar: H.append(f'{ad}: başlık {basliklar[b]} ile aynı')
    basliklar[b]=ad
    for w in ('%100 doğal','%100 katkısız','hakiki','bağışıklığı destekler'):
        if w in h.lower(): H.append(f'{ad}: etiketleme kuralına aykırı ifade "{w}"')
for g in ('index.html','.htaccess','sitemap.xml','robots.txt'):
    if not (Y/g).exists(): H.append(f'{g} üretilmemiş')
print('\n'.join(H) if H else f'Denetim tamam: {len(basliklar)} sayfa.'); sys.exit(bool(H))
