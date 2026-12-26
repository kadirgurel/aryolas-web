#!/usr/bin/env python3
"""python3 olustur.py -> yayin/ (sunucuya yüklenecek klasör).  --onizleme -> onizleme/ (tek sayfalık önizleme)"""
import json, re, sys, shutil, html
from pathlib import Path
from urllib.parse import quote
K=Path(__file__).parent; sys.path.insert(0,str(K/'kaynak')); sys.dont_write_bytecode=True
from icerik import SAYFALAR, SORULAR
A=json.loads((K/'ayarlar.json').read_text('utf-8')); M=A['marka']; D=A['alan_adi'].rstrip('/')
ON='--onizleme' in sys.argv; CIK=K/('onizleme' if ON else 'yayin'); R='img/' if ON else '/img/'
AY='Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split(); e=html.escape
def tarih(s): y,m,d=s.split('-'); return f'{int(d)} {AY[int(m)-1]} {y}'
def L(s): return f'#{s or "ana-sayfa"}' if ON else (f'/{s}/' if s else '/')
def bag(t): return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]',lambda m:f'<a href="{L(m[1])}">{m[2]}</a>',t).replace('{M}',M)
SEM=(K/'kaynak/marka.svg').read_text('utf-8'); SM=dict(re.findall(r'(?s)<symbol id="m-([\w-]+)"(.*?</symbol>)',SEM)); BAS=SEM[:SEM.index('<symbol')]
def sembol(h): return BAS+''.join(f'<symbol id="m-{k}"{v}' for k,v in SM.items() if f'#m-{k}"' in h)+'</svg>'
VB={k:re.search(r'viewBox="([^"]+)"',v)[1] for k,v in SM.items()}
def S_(k): return f'<svg class="yz" viewBox="{VB[k]}" aria-hidden="true"><use href="#m-{k}"/></svg>'
def img(ad,alt,w,h,g,sizes='100vw',once=False):
    return f'<img src="{R}{ad}-{g[-1]}.webp" srcset="{", ".join(f"{R}{ad}-{x}.webp {x}w" for x in g)}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"'+(' fetchpriority="high">' if once else ' loading="lazy" decoding="async">')
WA=f'https://wa.me/{A["whatsapp"]}'; TEL='tel:+90'+re.sub(r'\D','',A['telefon'])[1:]
SOL=[('naturel-sizma-zeytinyagi','Zeytinyağı'),('zeytinyagli-sabun','Sabun'),('edremit-zeytinyagi','Edremit')]
SAG=[('dogal-zeytinyagi','Doğal zeytinyağı'),('rehber','Rehber'),('iletisim','İletişim')]
def ust(akt):
    n=lambda l:''.join(f'<a href="{L(s)}"'+(' aria-current="page"' if s==akt else '')+f'>{t}</a>' for s,t in l)
    return f'''<a class="atla" href="#icerik">İçeriğe geç</a><header class="ust"><div class="ic"><nav class="g" aria-label="Ürünler">{n(SOL)}</nav><a class="logo" href="{L('')}" aria-label="{M}, ana sayfa">{S_('isaret')}{S_('yatay-yazi')}</a><nav class="g" aria-label="Bilgi">{n(SAG)}</nav><details class="mn"><summary>Menü<i></i></summary><nav aria-label="Menü">{n(SOL+SAG)}</nav></details></div></header>'''
REH=[s for s,p in SAYFALAR.items() if p.get('rehber')]
def alt():
    li=lambda l:''.join(f'<li><a href="{L(s)}">{t}</a></li>' for s,t in l)
    ek=f' Gıda işletme kayıt no: {A["isletme_kayit_no"]}.' if A['isletme_kayit_no'] else ''
    return f'''<footer class="alt"><div class="ic"><div class="marka">{S_('isaret')}{S_('yatay-yazi')}<img src="{R}slogan.svg" width="906" height="54" alt="{e(A['slogan'])}" loading="lazy"><div class="sus">{S_('dal-sol')}{S_('dal-sag')}</div></div>
<div class="kol"><div><h2>Ürünler</h2><ul>{li([('naturel-sizma-zeytinyagi','Natürel sızma zeytinyağı'),('zeytinyagli-sabun','Zeytinyağlı sabun')])}</ul></div><div><h2>Zeytinyağı</h2><ul>{li([('dogal-zeytinyagi','Doğal zeytinyağı nasıl seçilir?'),('edremit-zeytinyagi','Edremit zeytinyağı'),('rehber','Bütün rehber yazıları')])}</ul></div><div><h2>Saklama</h2><ul><li>Serin ve güneş ışığı almayan yerde muhafaza edin.</li><li><a href="{L('zeytinyagi-nasil-saklanir')}">Ayrıntılı anlatım</a></li></ul></div><div><h2>İletişim</h2><ul><li><a href="{TEL}">{A['telefon']}</a></li><li><a href="mailto:{A['eposta']}">{A['eposta']}</a></li><li>{A['adres']}</li></ul></div></div>
<p class="son">© {A['guncelleme'][:4]} {A['unvan'] or M}.{ek}</p></div></footer><div class="tel-cubuk"><a href="{TEL}">Ara</a><a href="{WA}">WhatsApp</a></div>'''
YAG=[u for u in A['urunler'] if u.get('grup')=='yag']; DIG=[u for u in A['urunler'] if u.get('grup')!='yag']
def adi(u): return f"{u['olcu']} {u['kisa'].lower()}" if u.get('grup')=='yag' else u['kisa'].lower().replace('i̇','i')+(f" ({u['olcu']})" if u['olcu'] else '')
FY=all(u['fiyat'] for u in A['urunler']); SON=('kargo bilgisi alabilir miyim?' if FY else 'fiyat ve kargo bilgisi alabilir miyim?')
def mesaj(sec):
    p=[f'{n} adet {adi(u)}' for u in A['urunler'] if (n:=sec.get(u['id'],0))]
    return 'Merhaba, '+(', '.join(p)+' için ' if p else '')+SON
def siparis(ilk='y1',b='Siparişinizi hazırlayın',h='h2'):
    sat=lambda u,t:f'<div class="sat"><div><b>{t}</b>'+(f'<small>{u["fiyat"]} TL</small>' if u['fiyat'] else '')+f'</div><div class="adet" role="group" aria-label="{adi(u)}, adet"><button type="button" data-u="{u["id"]}" data-d="-1" aria-label="Azalt">−</button><output data-n="{u["id"]}">{int(u["id"]==ilk)}</output><button type="button" data-u="{u["id"]}" data-d="1" aria-label="Artır">+</button></div></div>'
    m=mesaj({ilk:1})
    return f'''<section class="b sip"><div class="ic"><div class="kutu"><div class="sol"><{h}>{b}</{h}><p class="lead">Boyları ve adetleri seçin, mesajınız hazır olsun. {"Kargo" if FY else "Fiyat ve kargo"} bilgisini WhatsApp'tan yanıtlayalım.</p><p>Telefonla sormak isterseniz:</p><a class="tel" href="{TEL}">{A['telefon']}</a></div>
<div class="kur"><h3>Erken hasat zeytinyağı</h3><div class="satlar">{''.join(sat(u,u['olcu']) for u in YAG)}</div><h3>Numune ve sabun</h3><div class="satlar">{''.join(sat(u,f"{u['kisa']}, {u['olcu']}") for u in DIG)}</div><div class="msj"><p data-msj aria-live="polite">{m}</p><a class="btn" data-wa href="{WA}?text={quote(m)}">WhatsApp'tan gönder</a></div></div></div></div></section>'''
def boysec():
    return '<fieldset class="boysec"><legend>Boy</legend><div>'+''.join(f'<label><input type="radio" name="boy" id="boy-{u["id"]}" value="{e(mesaj({u["id"]:1}))}"{" checked" if u["id"]=="y1" else ""}><span>{u["olcu"]}</span></label>' for u in YAG)+'</div></fieldset>'
def sss(ix,sinif=''): return f'<section class="b {sinif}"><div class="ic sss"><h2>Sık sorulanlar</h2><div>'+''.join(f'<details{" open" if n==0 else ""}><summary>{SORULAR[i][0]}</summary><p>{SORULAR[i][1]}</p></details>' for n,i in enumerate(ix))+'</div></div></section>'
def liste(l=None): return '<ul class="liste">'+''.join(f'<li><a href="{L(s)}"><h3>{SAYFALAR[s]["baslik"]}</h3><p class="so">{SAYFALAR[s].get("ozet") or ""}</p></a></li>' for s in (l or REH))+'</ul>'
def kir(yol): return '<nav class="kr" aria-label="Sayfa yolu">'+''.join(f'<a href="{L(s)}">{t}</a>' if i==0 else f'<span>{t}</span>' if i==len(yol)-1 else f'<span><a href="{L(s)}">{t}</a></span>' for i,(s,t) in enumerate(yol))+'</nav>'
def tepe(yol,h,lead,tar=''): return f'<section class="tepe"><img class="cz" src="{R}cizim.svg" width="560" height="603" alt=""><div class="ic">{kir(yol)}<h1>{h}</h1><p class="lead">{lead}</p>{tar}</div></section>'
ANLA=f'''<ol><li>{S_('kase')}<div><h3>Taze meyve kokusu</h3><p>Avucunuzda ısıttığınız yağdan taze zeytin ve çimen kokusu gelir.</p></div></li><li>{S_('burun')}<div><h3>Boğazda hafif yakıcılık</h3><p>Yutkunurken duyulan hafif yakıcılık tazeliğin işaretidir.</p></div></li><li>{S_('damla')}<div><h3>Su gibi akışkanlık</h3><p>Damakta ağır ve yağlı bir tabaka bırakmaz.</p></div></li></ol>'''

S={}
ORG={"@type":"Organization","@id":D+"/#marka","name":M,"legalName":A['unvan'] or M,"slogan":A['slogan'],"url":D+"/","logo":D+"/img/logo.png","telephone":'+90 '+A['telefon'].lstrip('0'),"email":A['eposta'],"address":{"@type":"PostalAddress","addressLocality":"Edremit","addressRegion":"Balıkesir","addressCountry":"TR"}}
if A['sosyal']: ORG['sameAs']=A['sosyal']
def kld(yol): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"item":D+(f'/{s}/' if s else '/')} for i,(s,t) in enumerate(yol)]}
def uld(ids,sayfa,g):
    out=[]
    for u in A['urunler']:
        if u['id'] in ids and u['fiyat']: out.append({"@type":"Product","name":f"{M} {u['ad']}"+(f" {u['olcu']}" if u['olcu'] else ''),"brand":{"@type":"Brand","name":M},"image":f"{D}/img/{g}-1200.webp","offers":{"@type":"Offer","price":u['fiyat'].replace('.','').replace(',','.'),"priceCurrency":"TRY","availability":"https://schema.org/InStock","url":f"{D}/{sayfa}/"}})
    return out
AS=('','Ana sayfa'); YARIM='(max-width:860px) 100vw, 50vw'; UCTE='(max-width:760px) 100vw, 33vw'
def vit(l): 
    V={'yag':('naturel-sizma-zeytinyagi','urun-yag','Aryolas erken hasat natürel sızma zeytinyağı şişesi','Erken hasat zeytinyağı',f'{YAG[0]["olcu"]} ile {YAG[-1]["olcu"]} arası beş boy','Natürel sızma. Kahvaltıda, salatada ve soğuk mezede çiğ; bütün sıcak yemeklerde pişirerek.'),
       'numune':('naturel-sizma-zeytinyagi','urun-numune','Aryolas 100 ml tadım numunesi, ön ve arka etiketiyle','Tadım numunesi','100 ml','Büyük boya geçmeden önce kokusuna ve tadına bakmak isteyenler için.'),
       'sabun':('zeytinyagli-sabun','urun-sabun','Aryolas doğal zeytinyağlı sabun, 200 gram','Zeytinyağlı sabun','200 g','Zeytinyağlı kalıp sabun. Banyoda ve lavaboda kullanılır.')}
    return '<div class="vit">'+''.join(f'<a href="{L(V[k][0])}"><div class="f cerc">{img(V[k][1],V[k][2],1200,1400,(600,1200),UCTE)}</div><div><h3>{V[k][3]}<span>{V[k][4]}</span></h3><p>{V[k][5]}</p></div></a>' for k in l)+'</div>'

S['']=dict(title=f'{M} | Edremit Erken Hasat Doğal Zeytinyağı',desc=f'{M}, Edremit Körfezi\'nden erken hasat, natürel sızma doğal zeytinyağı ve zeytinyağlı sabun. Ürünleri inceleyin, WhatsApp\'tan sipariş verin.',ld=[ORG,{"@type":"WebSite","@id":D+"/#site","url":D+"/","name":M,"inLanguage":"tr","publisher":{"@id":D+"/#marka"}}],body=f'''
<section class="giris"><div class="m"><div><h1>Edremit'in erken hasat doğal zeytinyağı</h1><img class="slo" src="{R}slogan.svg" width="906" height="54" alt="{e(A['slogan'])}"><div class="btns"><a class="btn" href="{L('naturel-sizma-zeytinyagi')}">Zeytinyağını incele</a><a class="ince-l" href="{L('edremit-zeytinyagi')}">Edremit yağını tanıyın</a></div></div></div>
<picture><source media="(max-width:820px)" srcset="{R}giris-mobil-1100.webp" width="1100" height="1250">{img('giris',f'{M} natürel sızma zeytinyağı şişesi, mantar tıpalı cam sürahide zeytinyağı ve zeytin dalı',2400,1350,(1400,2400),once=True)}</picture>
<div class="uc-i"><ul><li>{S_('yaprak')}Doğal</li><li>{S_('dalcik')}Erken hasat</li><li>{S_('damla')}Natürel sızma</li></ul></div></section>
<section class="b korfez"><div class="ic"><h2>Kaz Dağları'nın eteğinde, denizin karşısında.</h2><div><p class="lead">Dağ, zeytinlikleri sert rüzgârdan korur. Körfez'den gelen nemli esinti ağaçları kurak yazda ayakta tutar. Burada yetişen zeytinin yağı, su gibi akışkan yapısıyla tanınır.</p><p><a class="ince-l" href="{L('edremit-zeytinyagi')}">Edremit zeytinyağı neden farklı?</a></p></div></div><div class="gr" role="img" aria-label="Kaz Dağları ve Edremit Körfezi'ni anlatan çizgisel gravür"></div></section>
<section class="b urunler"><div class="ic"><div class="bas"><h2>Ürünlerimiz</h2></div>{vit(['yag','numune','sabun'])}</div></section>
<section class="anla"><div class="f">{img('detay','Aryolas etiketinin altın yaldızlı logosuna yakın çekim',1500,1200,(750,1500),YARIM)}</div><div class="y"><h2>Kaliteli zeytinyağı nasıl anlaşılır?</h2>{ANLA}<a class="ince-l" href="{L('kaliteli-zeytinyagi-nasil-anlasilir')}">Bütün işaretler ve işe yaramayan testler</a></div></section>
<section class="b kagit"><div class="ic"><h2>Sofranın her yerinde</h2><div class="sofra"><div><h3>Kahvaltıda</h3><p class="so">Ekmeğin, peynirin ve domatesin üzerine çiğ olarak. Erken hasadın kokusu en çok burada duyulur.</p></div><div><h3>Salata ve soğuk mezede</h3><p class="so">Hafif acılığı limonu ve otları dengeler. Servisten hemen önce gezdirin.</p></div><div><h3>Sıcak yemekte</h3><p class="so">Zeytinyağlılarda, fırında ve tavada kullanılır. Ocaktan alınca bir kaşık çiğ yağ ekleyin.</p></div></div></div></section>
{siparis()}
<section class="b kagit"><div class="ic"><h2>Zeytinyağı rehberi</h2>{liste(REH[:6])}<p style="margin-top:34px"><a class="ince-l" href="{L('rehber')}">Bütün yazılar</a></p></div></section>{sss(range(5))}''')

yol=[AS,('naturel-sizma-zeytinyagi','Zeytinyağı')]
S['naturel-sizma-zeytinyagi']=dict(title=f'Erken Hasat Zeytinyağı 500 ml, 1, 2, 5, 10 Litre | {M}',desc=f'{M} erken hasat natürel sızma zeytinyağı. 500 ml, 1, 2, 5 ve 10 litre. Edremit, Balıkesir kökenli. 100 ml tadım numunesiyle deneyin.',ld=[kld(yol),ORG]+uld([u['id'] for u in YAG]+['numune'],'naturel-sizma-zeytinyagi','urun-yag'),body=f'''
<section class="urun"><div class="f">{img('urun-yag',f'{M} erken hasat natürel sızma zeytinyağı şişesi',1200,1400,(600,1200),YARIM,once=True)}</div><div class="y">{kir(yol)}<h1>Erken hasat natürel sızma zeytinyağı</h1><p class="lead">Zeytinin yalnızca mekanik olarak işlenmesiyle elde edilen üstün kalitede zeytinyağı.</p>
<dl class="oz"><div><dt>Sınıfı</dt><dd>Natürel sızma</dd></div><div><dt>Hasat</dt><dd>Erken hasat</dd></div><div><dt>Kökeni</dt><dd>Edremit, Balıkesir</dd></div><div><dt>Saklama</dt><dd>Serin, güneş ışığı almayan yerde</dd></div></dl>
{boysec()}<div class="btns"><a class="btn" data-boylink href="{WA}?text={quote(mesaj({'y1':1}))}">WhatsApp'tan sipariş ver</a><a class="ince-l" href="{TEL}">{A['telefon']}</a></div></div></section>
<section class="b kagit"><div class="ic"><h2>Hangi boy size uygun?</h2><dl class="boylar">{''.join(f'<div><dt>{u["olcu"]}</dt><dd>{u["kime"]}</dd></div>' for u in YAG)}</dl><p class="so" style="margin-top:28px;max-width:62ch">Ölçü basit: açtığınız yağı iki üç ayda bitireceğiniz boyu seçin. Büyük boyu nasıl böleceğinizi <a href="{L('zeytinyagi-nasil-saklanir')}">saklama yazısında</a> anlattık.</p></div></section>
<section class="anla"><div class="f" style="order:2">{img('urun-numune','Aryolas 100 ml tadım numunesinin ön ve arka etiketi',1200,1400,(600,1200),YARIM)}</div><div class="y" style="padding-left:var(--g);justify-self:end;width:100%"><h2>Önce tadın</h2><p class="lead" style="margin-top:20px">100 ml tadım numunesiyle yağı kendi mutfağınızda deneyin. Üç şeye dikkat edin.</p>{ANLA}</div></section>{sss([0,3,4,1],'kagit')}{siparis()}''')

yol=[AS,('zeytinyagli-sabun','Sabun')]
S['zeytinyagli-sabun']=dict(title=f'Doğal Zeytinyağlı Sabun 200 g | {M}',desc=f'{M} doğal zeytinyağlı sabun, 200 gramlık kalıp. Kullanım ve saklama önerileri, sipariş için WhatsApp ve telefon bilgisi.',ld=[kld(yol),ORG]+uld(('sabun',),'zeytinyagli-sabun','urun-sabun'),body=f'''
<section class="urun"><div class="f">{img('urun-sabun',f'{M} doğal zeytinyağlı sabun, 200 gram, bantlı ve bantsız kalıp',1200,1400,(600,1200),YARIM,once=True)}</div><div class="y">{kir(yol)}<h1>Doğal zeytinyağlı sabun</h1><p class="lead">200 gramlık zeytinyağlı kalıp sabun. Banyoda ve lavaboda günlük kullanım için.</p>
<dl class="oz"><div><dt>Ağırlık</dt><dd>200 g</dd></div><div><dt>Biçimi</dt><dd>Kalıp sabun</dd></div><div><dt>Kullanım</dt><dd>Islak elde köpürtün, bol suyla durulayın</dd></div></dl>
<div class="btns"><a class="btn" href="{WA}?text={quote(mesaj({'sabun':1}))}">Sabun için fiyat sor</a><a class="ince-l" href="{TEL}">{A['telefon']}</a></div></div></section>
<section class="b kagit"><div class="ic"><h2>Kalıp sabun nasıl uzun dayanır?</h2><div class="sofra"><div><h3>Süzülen sabunluk</h3><p class="so">Altında su birikmeyen bir sabunluk kullanın. Suda bekleyen her kalıp yumuşar.</p></div><div><h3>Kuru bekletin</h3><p class="so">Kullanımlar arasında hava almasını sağlayın. Duş suyunun değmediği bir yere koyun.</p></div><div><h3>Yedeği dolapta</h3><p class="so">Açılmamış kalıpları kuru ve gölgeli bir dolapta saklayın.</p></div></div></div></section>{siparis('sabun')}''')

yol=[AS,('rehber','Rehber')]
S['rehber']=dict(title=f'Zeytinyağı Rehberi: Seçme, Saklama, Pişirme | {M}',desc='Zeytinyağı seçerken, saklarken ve pişirirken en çok sorulan soruların kısa ve kaynaklı cevapları: asit oranı, erken hasat, riviera farkı, kızartma.',ld=[kld(yol)],body=tepe(yol,'Zeytinyağı rehberi','Seçerken, saklarken ve pişirirken en çok sorulan sorular. Her yazı kısa cevapla başlar.')+f'<section class="b kagit"><div class="ic"><p class="lead">İlk kez okuyorsanız <a href="{L("dogal-zeytinyagi")}">doğal zeytinyağı nasıl seçilir</a> yazısıyla başlayın.</p>{liste()}</div></section>{siparis()}')

for s,p in SAYFALAR.items():
    yol=[AS]+([('rehber','Rehber')] if p.get('rehber') else [])+[(s,p.get('menu') or p['baslik'])]
    dg=[x for x in ['dogal-zeytinyagi','edremit-zeytinyagi']+REH if x!=s][:6]
    yan='<aside class="yan"><h2>Okumaya devam edin</h2><ul>'+''.join(f'<li><a href="{L(x)}">{SAYFALAR[x]["baslik"]}</a></li>' for x in dg)+'</ul></aside>'
    gorsel=f'<div style="background:#141d16">{img("dal","Üzerinden zeytinyağı damlayan zeytin dalı",2400,1150,(1200,2400))}</div>' if s=='edremit-zeytinyagi' else ''
    S[s]=dict(title=p['title'].replace('{M}',M),desc=p['desc'],tur='article',ld=[{"@type":"Article","headline":p['baslik'],"description":p['desc'],"inLanguage":"tr","datePublished":A['guncelleme'],"dateModified":A['guncelleme'],"author":{"@id":D+"/#marka"},"publisher":{"@id":D+"/#marka"},"image":D+"/img/paylasim.jpg","mainEntityOfPage":f"{D}/{s}/"},kld(yol),ORG],
      body=tepe(yol,p['baslik'],p['lead'],f'<p class="tar">Güncelleme: <time datetime="{A["guncelleme"]}">{tarih(A["guncelleme"])}</time></p>')+gorsel+f'<section class="b kagit"><div class="ic yazi"><article class="metin">{bag(p["govde"])}</article>{yan}</div></section>'+(sss(p['sorular']) if p.get('sorular') else '')+siparis())

yol=[AS,('iletisim','İletişim')]
S['iletisim']=dict(title=f'İletişim ve Sipariş | {M} Zeytinyağı, Edremit',desc=f'{M} Zeytinyağları iletişim: {A["telefon"]}, {A["eposta"]}. Edremit, Balıkesir. Sipariş, toptan alım ve sorularınız için yazın.',ld=[kld(yol),ORG],body=tepe(yol,'Bize ulaşın','Sipariş, toptan alım veya yağla ilgili bir soru. Telefon, WhatsApp ve e-posta açık.')+f'<section class="b kagit"><div class="ic"><dl class="ilet"><div><dt>Telefon ve WhatsApp</dt><dd><a href="{TEL}">{A["telefon"]}</a></dd></div><div><dt>E-posta</dt><dd><a href="mailto:{A["eposta"]}">{A["eposta"]}</a></dd></div><div><dt>Adres</dt><dd>{A["adres"]}</dd></div></dl></div></section>{siparis()}')

UJ=json.dumps([[u['id'],adi(u)] for u in A['urunler']],ensure_ascii=False)
JS='''{const U='''+UJ+''',q=(s,r)=>[...(r||document).querySelectorAll(s)];
document.addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(b){const k=b.closest('.kur'),o=q('[data-n="'+b.dataset.u+'"]',k)[0];o.textContent=Math.min(99,Math.max(0,+o.textContent+ +b.dataset.d));
const p=U.map(([i,a])=>[+q('[data-n="'+i+'"]',k)[0].textContent,a]).filter(x=>x[0]).map(x=>x[0]+' adet '+x[1]),m='Merhaba, '+(p.length?p.join(', ')+' için ':'')+'''+repr(SON)+''';q('[data-msj]',k)[0].textContent=m;const w=q('[data-wa]',k)[0];w.href=w.href.split('?')[0]+'?text='+encodeURIComponent(m)}
const d=document.querySelector('.mn[open]');if(d&&(!e.target.closest('.mn')||e.target.closest('.mn a')))d.open=false});document.addEventListener('change',e=>{if(e.target.name==='boy')q('[data-boylink]').forEach(a=>a.href=a.href.split('?')[0]+'?text='+encodeURIComponent(e.target.value))});
ROTA}'''
def sayfa(slug,s):
    url=D+(f'/{slug}/' if slug else '/'); ld=json.dumps({"@context":"https://schema.org","@graph":s['ld']},ensure_ascii=False).replace('</','<\\/'); g=ust(slug)+f'<main id="icerik">{s["body"]}</main>'+alt()
    return f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(s['title'])}</title><meta name="description" content="{e(s['desc'])}">
<meta name="robots" content="{'index,follow,max-image-preview:large,max-snippet:-1' if A['yayinda'] and slug!='404' else 'noindex'}"><link rel="canonical" href="{url}">
{f'<meta name="google-site-verification" content="{A["google_dogrulama"]}">' if A['google_dogrulama'] else ''}
<meta property="og:type" content="{s.get('tur','website')}"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="{M}"><meta property="og:title" content="{e(s['title'])}"><meta property="og:description" content="{e(s['desc'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{D}/img/paylasim.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1a291b"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/logo.png">
<link rel="preload" href="/font/cormorant-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/font/roboto-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/stil.css"><script type="application/ld+json">{ld}</script></head>
<body>{sembol(g)}{g}<script src="/site.js" defer></script></body></html>'''

for v in S.values(): v['body']=re.sub(r"(?<=[\wçğıöşüÇĞİÖŞÜ°C])'(?=[a-zçğıöşü])(?![^<]*>)",'’',v['body'])
if CIK.exists(): shutil.rmtree(CIK)
CIK.mkdir(); shutil.copytree(K/'kaynak/img',CIK/'img'); shutil.copytree(K/'kaynak/font',CIK/'font'); css=(K/'kaynak/stil.css').read_text('utf-8')
if ON:
    par=''.join(f'<div class="sf" id="{k or "ana-sayfa"}"{"" if not k else " hidden"}>{v["body"]}</div>' for k,v in S.items()); g=ust('')+f'<main id="icerik">{par}</main>'+alt()
    rota='''const git=()=>{const h=decodeURIComponent(location.hash.slice(1))||'ana-sayfa',s=document.getElementById(h);if(!s||!s.classList.contains('sf'))return;q('.sf').forEach(x=>x.hidden=x!==s);q('header.ust nav a').forEach(a=>a.getAttribute('href')==='#'+h?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));scrollTo(0,0)};addEventListener('hashchange',git);git();'''
    (CIK/'index.html').write_text(f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><title>Aryolas zeytinyağı sitesi</title><meta name="claude:search" content="Edremit kökenli bir zeytinyağı markasının tanıtım sitesi: ana sayfa, erken hasat zeytinyağı ve sabun ürün sayfaları, WhatsApp sipariş mesajı hazırlama, Edremit zeytinyağı ve zeytinyağı rehberi yazıları, iletişim. Koyu yeşil ve altın renkli, stüdyo ürün görselli. Olive oil brand website, kurumsal web sitesi.">
<meta name="viewport" content="width=device-width,initial-scale=1"><style>{css.replace('FONT/','font/').replace('IMG/','img/')}
.sf[hidden]{{display:none}}</style></head><body>{sembol(g)}{g}<script>{JS.replace('ROTA',rota)}</script></body></html>''','utf-8')
else:
    S['404']=dict(title=f'Sayfa bulunamadı | {M}',desc='Aradığınız sayfa yok.',ld=[],body=tepe([AS],'Bu sayfa yok.','Adres değişmiş olabilir. <a href="/">Ana sayfaya</a> dönün veya <a href="/rehber/">rehbere</a> göz atın.'))
    (CIK/'stil.css').write_text(css.replace('FONT/','/font/').replace('IMG/','/img/'),'utf-8'); (CIK/'site.js').write_text(JS.replace('ROTA',''),'utf-8')
    # Dosya değişince adresi de değişir: ziyaretçinin tarayıcısı eski kopyayı göstermez.
    import hashlib
    def surumle(m): f=CIK/m[1]; return f'/{m[1]}?v={hashlib.sha256(f.read_bytes()).hexdigest()[:8]}'
    def sayfa_s(k,v): return re.sub(r'(?<=["\s])/((?:img/[\w.-]+|stil\.css|site\.js))(?=["\s])',surumle,sayfa(k,v))
    for k,v in S.items(): f=CIK/('404.html' if k=='404' else (f'{k}/index.html' if k else 'index.html')); f.parent.mkdir(exist_ok=True); f.write_text(sayfa_s(k,v),'utf-8')
    shutil.copy(K/'kaynak/favicon.svg',CIK/'favicon.svg')
    (CIK/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n')
    (CIK/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{D}/{k+"/" if k else ""}</loc><lastmod>{A["guncelleme"]}</lastmod></url>\n' for k in S if k!='404')+'</urlset>\n')
if not ON:
    alan=re.escape(re.sub(r'^https?://','',D))
    (CIK/'.htaccess').write_text(f'''# Linux hosting (cPanel, DirectAdmin). HTTPS zorlamasini panelden acin.
ErrorDocument 404 /404.html
DirectoryIndex index.html

<IfModule mod_rewrite.c>
RewriteEngine On
RewriteCond %{{HTTPS}} =on
RewriteCond %{{HTTP_HOST}} ^www\\.{alan}$ [NC]
RewriteRule ^(.*)$ {D}/$1 [R=301,L]
</IfModule>

<IfModule mod_mime.c>
AddType image/webp .webp
AddType image/svg+xml .svg
AddType font/woff2 .woff2
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType font/woff2 "access plus 1 year"
ExpiresByType image/webp "access plus 1 month"
ExpiresByType image/svg+xml "access plus 1 month"
ExpiresByType text/css "access plus 1 day"
ExpiresByType application/javascript "access plus 1 day"
ExpiresByType text/html "access plus 0 seconds"
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml
</IfModule>

<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
Header set X-Frame-Options "SAMEORIGIN"
</IfModule>
''','utf-8')
    (CIK/'web.config').write_text('''<?xml version="1.0" encoding="UTF-8"?>
<configuration>
  <system.webServer>
    <defaultDocument><files><clear /><add value="index.html" /></files></defaultDocument>
    <staticContent>
      <remove fileExtension=".webp" /><mimeMap fileExtension=".webp" mimeType="image/webp" />
      <remove fileExtension=".woff2" /><mimeMap fileExtension=".woff2" mimeType="font/woff2" />
      <remove fileExtension=".svg" /><mimeMap fileExtension=".svg" mimeType="image/svg+xml" />
    </staticContent>
    <httpErrors errorMode="Custom"><remove statusCode="404" /><error statusCode="404" path="404.html" responseMode="File" /></httpErrors>
  </system.webServer>
</configuration>
''','utf-8')
print(f'{CIK.name}/ hazır: {len([k for k in S if k!="404"])} sayfa.')
if not ON:
    eks=[f'{adi(u)} fiyatı' for u in A['urunler'] if not u['fiyat']]+(['gıda işletme kayıt numarası'] if not A['isletme_kayit_no'] else [])
    if eks: print('Henüz girilmeyen bilgiler:',', '.join(eks))
