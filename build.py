"""Pirio statik site üreticisi. Python 3.10+ / standart kütüphane."""
from pathlib import Path
from html import escape
import json,re
root=Path(__file__).resolve().parent/'public'
icons={'go':'M4 12h16m-7-7 7 7-7 7','up':'M5 19 19 5M6 5h13v13','play':'M7 4v16l13-8Z','next':'m8 5 7 7-7 7','find':'M20 20l-5-5M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0','menu':'M3 7h18M3 17h18','down':'m5 9 7 7 7-7','close':'M5 5l14 14M5 19 19 5','stack':'m2 7 10-5 10 5-10 5ZM2 12l10 5 10-5M2 17l10 5 10-5','pin':'M12 22S4 14 4 9a8 8 0 1 1 16 0c0 5-8 13-8 13ZM15 9a3 3 0 1 1-6 0 3 3 0 1 1 6 0','draw':'m3 21 2-6L17 3l4 4L9 19ZM14 6l4 4M5 15l4 4','water':'M12 2Q4 12 4 15a8 7 0 0 0 16 0Q20 11 12 2ZM8 15q0 3 3 3','hill':'M1 19 9 4l5 9 3-5 6 11ZM6 10l3 2 3-2','copy':'M8 8h13v13H8ZM4 16H3V3h13v2'}
def ic(k):return f'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="{icons[k]}"/></svg>'
def link(slug,t,cl='btn',arrow='go'):
 return f'<a class="{cl}" href="{slug}.html">{t} {ic(arrow) if arrow else ""}</a>'
def film(key='pirio',label='Tanıtım filmini izle'):
 return f'<a class="play" data-film="{key}" href="assets/{key}.mp4"><span>{ic("play")}</span>{label}</a>'
def intro(k,title,text=''):return f'<p class="eyebrow">{k}</p><h2>{title}</h2>'+ (f'<p class="desc">{text}</p>' if text else '')
def picture(name,alt='',fast=False):
 return f'<img src="assets/{name}.webp" alt="{alt}" '+('fetchpriority="high"' if fast else 'loading="lazy"')+'>'
# Başlık, kategori, görsel, simge, ürün tanımı, durum, iş akışı, ilgili rehber
products={
'cad-gis':('Pirio CAD-GIS','Masaüstü yazılımı','engine','draw','Bir hattı çizin. Konumunu, katmanını ve kimliğini aynı projede koruyun. Pirio CAD-GIS, hassas çizimle mekânsal analizi buluşturmak için geliştirdiğimiz bağımsız masaüstü yazılımı.','Windows ve Linux · Geliştirme sürümü',[
('Çizgiyi sayılarla tarif edin','Bir köşeye göre ilerleyin, uzunluk ve açı girin veya iki çizginin kesişimini yakalayın. İmlecin yanında değer girebilir, komut satırından çizim ve mesafe işlemlerini yürütebilirsiniz.'),
('Aynı nesneye geri dönün','Önizleme 12’de birden fazla kenarı tek bir açık çoklu çizgi olarak kaydetmeyi deniyoruz. Proje yeniden açıldığında köşeler, katman ve nesne kimliği birlikte kontrol ediliyor.'),
('Aktarımdan önce sınırı görün','Desteklenmeyen bir geometriyi atlamak, teslim edilen dosyada eksik bir hat bırakabilir. Önizleme 12, açık çoklu çizgi bulunan projede DXF yazımını durdurup kullanıcıyı uyarır.')],'veri-aktarimi'),
'platform':('Pirio Platform','Saha ve ofis','valve','pin','Fotoğraf hangi vanaya aitti? Ekip en son hangi direği kontrol etti? Pirio Platform, saha gözlemlerini haritadaki doğru kayda bağlayarak ofise taşır.','Web ve mobil iş akışı · Geliştirme aşamasında',[
('Ekibe hazır bir harita verin','QGIS projesinde çalışılacak bölgeyi seçin. Durum, tarih ve fotoğraf alanlarını formda hazırlayın. Sahadaki herkes aynı seçeneklerle kayıt girsin.'),
('Bağlantı kesilince ölçüye devam edin','Çevrimdışı kullanıma hazırladığınız projeyi yola çıkmadan indirin. Arazide mevcut nesneyi seçin, konumunu kontrol edin, notunu ve fotoğrafını ekleyin.'),
('Ofiste doğrudan kaydı açın','İnternet erişimi geri geldiğinde değişiklikleri eşitleyin. Ofiste nesne koduyla arama yaparak konumu ve ekleri birlikte inceleyin. Farklı klasörlerde fotoğraf aramaya gerek kalmasın.')],'saha-ofis'),
'cad-agli':('Pirio CAD Ağlı','Çizim ve arazi','draft','hill','NCZ arşivinizi QGIS’te düzenlenebilir katmanlara taşıyın. Aynı proje içinde çizim yapın, kotlardan yüzey üretin ve paftanızı hazırlayın.','QGIS 3.44 · Test sürümü',[
('Arşivi bir kez dönüştürün','NCZ dosyanızı GeoPackage’a aktarın. Kaynak tabaka adına göre ayrılan nokta, çizgi ve poligonları bulun. Bir sonraki çalışmada hazır GeoPackage’ı açın.'),
('Çizimi haritanın üzerinde bitirin','Yol kenarına paralel bir hat oluşturun. Çizgiyi kavşakta bölün, fazla kısmı kısaltın ve devam eden parçaları birleştirin. Ölçüleri düzenlenebilir katmanda tutun.'),
('Kottan paftaya geçin','Nokta kotlarını kontrol edip üçgen yüzey üretin. Güzergâhın boy profilini inceleyin. Pafta kapsamını ve ölçeği seçerek QGIS baskı düzenini oluşturun.')],'arazi-modeli'),
'geosuite':('Pirio GeoSuite','QGIS modülleri','parcel','stack','Bir gün parsel, ertesi gün yol, sonra altyapı. Ekibin kullandığı QGIS araçlarını tek pakette topluyor ve projeye göre seçilebilir hâle getiriyoruz.','Windows · QGIS · Entegrasyon aşamasında',[
('İşinize göre başlayın','Sadece ölçü ve çizim yapan bir ekibin, tüm dönüşüm komutlarını her gün görmesine gerek yok. Modülleri ihtiyaca göre açıp kapatabileceğiniz bir düzen kuruyoruz.'),
('Haritadaki nesneden katmana ulaşın','Bir hat seçtiğinizde hangi katmanda bulunduğunu aramak zaman alır. Layer Manager’daki tıklayarak seçim yaklaşımını ortak araçlara taşıyoruz.'),
('Projeler arasında aynı düzeni kullanın','Bir ekipten diğerine geçerken katman, koordinat sistemi ve seçim ayarlarını yeniden öğrenme ihtiyacını azaltmak için ortak bir çalışma düzeni geliştiriyoruz.')],'eklentiler'),
'aqua':('Pirio Aqua','Su altyapısı','dam','water','Yeni bir yerleşimi şebekeye bağladığınızda mevcut abonelerin basıncı ne olur? Pirio Aqua ile hat seçeneklerini, boru çaplarını ve maliyetleri yatırım öncesinde karşılaştırın.','QGIS · Test sürümü',[
('Dağınık arşivden başlayın','Eski paftayı kontrol noktalarıyla haritaya yerleştirin. Metraj cetvelinden okunan boru ve donatı bilgilerini kaynak belgeyle karşılaştırın.'),
('Birden fazla güzergâhı sınayın','Ölçülmüş çizgiden veya kotlu noktalardan hat oluşturun. Basınç ve hız sonuçlarını kontrol edin. Profilde seçtiğiniz kesimin borusunu ve maliyetini inceleyin.'),
('Kararı imalatla karşılaştırın','Tercih edilen seçeneğin metrajını ve tahmini maliyetini raporlayın. Planlanan ve gerçekleşen imalatı yönetim panelinde birlikte izleyin.')],'vadi')}
guides={'arazi-modeli':('Kotlu noktadan arazi modeline','Ölçü ve modelleme','gnss','cad-agli','Bir yol güzergâhı için toplanan noktalardan boy profili hazırlayın.',[
('Önce kotu doğrulayın','NCZ verisinden bilinen üç noktayı seçin. Ölçü föyündeki kotları QGIS öznitelik tablosuyla karşılaştırın. Z değerinin sıfır mı, eksik mi olduğunu ayırın.'),
('Model sınırını çizin','Ölçülen alanın dışına taşan üçgenler yüzeyi yanıltabilir. Sınırı ölçüm kapsamına göre belirleyin. Dere ve şev gibi keskin değişimlerin iki yanında yeterli nokta arayın.'),
('Kesiti kontrol edin','Hattı yüzey üzerinde izleyin. Boy profili üzerindeki ani kırıklarda kaynak noktaya dönün. Arazide karşılığı olmayan bir sıçrama, birim ya da kot hatasına işaret edebilir.')]),
'veri-aktarimi':('CAD arşivinden CBS katmanlarına','Veri dönüşümü','archive','cad-gis','Çizimi aktardıktan sonra konumu, geometrileri ve yazıları ayrı ayrı kontrol edin.',[
('Dosyayı tanıyın','DXF, DGN ve NCZ arşivlerini ayırın. Kaynak koordinat sistemi, çizim birimi ve bilinen bir kontrol noktasını kaydedin. Orijinal dosyanın bir kopyasıyla çalışın.'),
('Uygun aracı seçin','DXF için CAD-GIS, NCZ için CAD Ağlı, DGN için DGN Converter sayfasındaki açıklamaları inceleyin. Kaynak tabaka adlarıyla yeni geometrilerin ilişkisini koruyun.'),
('Sonucu doğrulayın','Nokta, çizgi, poligon ve yazı sayılarını ayrı karşılaştırın. Birkaç uzunluğu ve bilinen koordinatı kontrol edin. DGN hücrelerinin çözümlenemeyen bileşenlerini dönüşüm raporunda arayın.')]),
'saha-ofis':('Vana kontrolünden ofis kaydına','Mobil veri toplama','field','platform','Bir bakım ekibinin tek bir vanayı güncellediği örnek üzerinden saha ve ofis arasında kayıt takibi.',[
('Kimliği sabitleyin','Vanaya tekil bir kod verin. Ofiste kod, durum, tarih ve açıklama alanlarını tanımlayın. Örnek bir kayıtla formu birlikte deneyin.'),
('Doğru nesneyi güncelleyin','Sahada mevcut vananın kodunu kontrol edin. Aynı noktaya ikinci bir vana eklemek yerine var olan kaydı açın. Gözlem tarihini ve durumu girin.'),
('Değişikliği inceleyin','Eşitlemeden sonra ofiste aynı kodu arayın. Yeni durumun geldiğini ve nesne sayısının değişmediğini doğrulayın. Aynı kodla iki kayıt varsa kaynağı kontrol edin.')])}
titles={'index':'Ana sayfa','urunler':'Ürünler','cozumler':'Çözümler','kaynaklar':'Kaynaklar','kurumsal':'Kurumsal','iletisim':'İletişim','eklentiler':'QGIS eklentileri','vadi':'Boru çapı ve basınç',**{k:v[0] for k,v in {**products,**guides}.items()}}
nav=['urunler','cozumler','kaynaklar','kurumsal']
def links(keys):return ''.join(link(k,titles[k],'plain',None) for k in keys)
def logo():return '<a class="logo" href="index.html" aria-label="Pirio ana sayfa">'+picture('pirio-wide','Pirio by GeoKod Geospatial',True)+'</a>'
def geo():return '<a class="geo" href="https://geokodlama.com/"><img src="assets/geokod.jpg" loading="lazy" alt="GeoKod"></a>'
def head(section):
 menu=''
 for n in nav:
  on=' aria-current="page"' if n==section else ''
  menu+=f'<a href="{n}.html"{on}>{titles[n]}</a>'
  if n=='urunler':menu+=f'<button id="expand" aria-label="Ürün menüsü" aria-expanded="false" aria-controls="sub">{ic("down")}</button><div id="sub" hidden>{links([*products,"eklentiler"])}</div>'
 return f'''<a class="skip" href="#main">İçeriğe geç</a><header><div class="wrap top">{logo()}<nav aria-label="Ana menü" id="nav">{menu}</nav>
 <div class="right"><button class="search" aria-label="Sitede ara">{ic("find")}</button>{link("iletisim","İletişime geç","btn navy","up")}<button id="toggle" aria-controls="nav" aria-expanded="false" aria-label="Menü">{ic("menu")}</button></div></div></header>'''
def footer(nocta):
 return ('' if nocta else f'''<aside class="cta"><div class="wrap">{intro('GEOKOD GEOSPATIAL','Projenizi konuşalım.')}{link('iletisim','İletişime geç','btn','up')}</div></aside>''')+f'''<footer class="wrap"><div class="columns"><div>{logo()}<p>Harita mühendisliği, konumsal veri yönetimi ve altyapı yazılımları.</p></div><div><b>Ürünler</b>{links([*products,"eklentiler"])}</div><div><b>Keşfet</b>{links(nav+["iletisim"])}</div><div><b>GeoKod Geospatial</b><a href="mailto:info@pirio.app">info@pirio.app</a>{geo()}</div></div><div class="end">© 2026 GeoKod Geospatial <a href="#top">Başa dön ↑</a></div></footer>
 <dialog id="viewer" aria-label="Tanıtım filmi"><button class="close" aria-label="Kapat">{ic("close")}</button><video playsinline controls></video></dialog>
 <dialog id="finder" aria-label="Site araması"><button class="close" aria-label="Kapat">{ic("close")}</button><label for="query">Pirio’da ara</label><input id="query" type="search" placeholder="Örneğin NCZ, profil, boru…" maxlength="100"><div id="results" aria-live="polite"></div></dialog>'''
index=[]
def page(key,desc,body,section=None):
 name=titles.get(key,'Sayfa bulunamadı')
 title=name+' | Pirio' if key!='index' else 'Pirio | Harita mühendisliği ve mekânsal veri yazılımları'
 url='https://pirio.app/'+('' if key=='index' else key)
 meta=f'<link rel="canonical" href="{url}">' if key!='404' else '<meta name="robots" content="noindex"><base href="/">'
 if key!='404':index.append([key,name,desc,' '.join(re.sub('<[^>]+>',' ',body).split())])
 (root/(key+'.html')).write_text(f'''<!doctype html>
<html lang="tr" id="top"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{escape(desc)}">{meta}
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://pirio.app/assets/preview.jpg">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="assets/pirio-symbol.webp"><link rel="stylesheet" href="style.css">
<link rel="preload" href="assets/Manrope_700Bold.ttf" as="font" crossorigin><script defer src="search.js"></script><script defer src="app.js"></script></head>
<body>{head(section or key)}<main id="main">{body}</main>{footer(key in ['iletisim','404'])}</body></html>''',encoding='utf8')
def hero(key,title,desc,img,action='',parent=None):
 crumb=link('index','Ana sayfa','plain',None)+' / '+ (link(parent,titles[parent],'plain',None)+' / ' if parent else '')+titles[key]
 return f'<section class="inner"><div class="wrap"><div><div class="crumb">{crumb}</div><h1>{title}</h1><p>{desc}</p>{action}</div><figure>{picture(img,"",True)}</figure></div></section>'
def cards(keys):
 s=''
 for k in keys:
  if k in products:t,tag,img,sym,d=products[k][:5]
  elif k in guides:t,tag,img,sym,d=guides[k][:5]
  elif k=='vadi':t,tag,img,d='Boru çapı ve basınç','Su şebekesi','dam','B_Vadi örneğinde üç boru çapını karşılaştırın.'
  else:t,tag,img,d='QGIS eklentileri','Araç kataloğu','river','Veri dönüşümü, yazı, metraj ve katman araçlarını inceleyin.'
  s+=f'<a class="card" href="{k}.html"><figure>{picture(img)}</figure><small>{tag}</small><h3>{t}{ic("up")}</h3><p>{d}</p></a>'
 return f'<div class="cards">{s}</div>'
def steps(rows):
 return '<ol class="steps">'+''.join(f'<li><small>0{i}</small><div><h3>{a}</h3><p>{b}</p></div></li>' for i,(a,b) in enumerate(rows,1))+'</ol>'
def block(body,cl=''):return f'<section class="wrap space reveal {cl}">{body}</section>'
def mapdemo():
 return '<section class="mapdemo">'+block('<div>'+intro('Etkileşimli harita','Aynı yere üç farklı bakış.','Harita katmanlarını açıp kapatın. Dere yatağını, çalışma sınırlarını ve ölçü noktalarını ayrı ayrı inceleyin.')+'''
 <div class="layers" role="group" aria-label="Örnek katmanlar"><button aria-pressed="true">Dere yatağı</button><button aria-pressed="true">Çalışma alanları</button><button aria-pressed="false">Ölçü noktaları</button></div>
 <p class="caption">Temsili harita · Örnek çizimlerdir. Kadastro verisi içermez.</p></div>
 <figure class="map">'''+picture('river','Tarım alanları arasından geçen akarsu')+'''
 <svg viewBox="0 0 600 399" aria-hidden="true"><g><path d="M204 410C207 307 112 324 130 206S258 89 306 136S407 277 489 194Q550 108 442 64Q392 46 369 -5"/></g>
 <g><path d="M245 154 277 165 318 193 274 249 254 242 223 256Z M284 272 355 293 312 353 296 326 268 333Z M334 64 377 73 421 120 349 116 327 101Z M435 276 480 281 517 287 493 372 423 328Z"/></g>
 <g>'''+''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x,y in [(245,154),(318,193),(274,249),(223,256),(284,272),(355,293),(312,353),(268,333),(334,64),(421,120),(349,116),(435,276),(517,287),(493,372),(423,328)])+'''</g></svg></figure>''','split')+'</section>'

slides=[
('city','Pirio ekosistemi','Mekânsal veriden','akıllı çözümler.','Harita mühendisliği, altyapı tasarımı ve saha operasyonları için GeoKod tarafından geliştirilen yazılımları keşfedin.','urunler','Ürünleri keşfet'),
('terrain','Arazi modelleme','Ölçüden','arazi modeline.','Kotlu ölçülerinizi QGIS’e taşıyın. Pirio CAD Ağlı ile yüzeyi oluşturun, güzergâh boyunca değişen yüksekliği inceleyin.','cad-agli','CAD Ağlı’yı incele'),
('dam','Su altyapısı','Bir su hattı,','birçok seçenek.','Pirio Aqua ile güzergâhları, boru çaplarını ve maliyetleri aynı proje üzerinden karşılaştırın.','aqua','Aqua’yı incele'),
('field','Saha ve ofis','Sahadan ofise','aynı harita.','Pirio Platform ile QGIS projenizi sahaya taşıyın. Ölçü ve gözlemleri doğrudan haritadaki kayda ekleyin.','platform','Platform’u incele')]
stories=''
for i,(img,name,a,b,d,k,btn) in enumerate(slides):
 stories+=f'''<article class="scene {'active' if not i else ''}" aria-hidden="{'true' if i else 'false'}" {'' if i==0 else 'inert'}>
 {picture(img,'',not i)}<div class="wrap"><p class="eyebrow">{'Harita ve mühendislik yazılımları' if not i else name}</p><{'h1' if not i else 'h2'}>{a}<br><em>{b}</em></{'h1' if not i else 'h2'}><p class="lead">{d}</p>
 <div class="actions">{link(k,btn)}{link('cad-gis','Pirio CAD-GIS','heroLink','up') if not i else link('kaynaklar','Filmler ve rehberler','heroLink','up')}</div></div></article>'''
tabs=''.join(f'<button aria-pressed="{str(i==0).lower()}"><span>0{i+1}</span>{v[1]}</button>' for i,v in enumerate(slides))
show=f'''<section class="show" aria-label="Pirio tanıtımı">{stories}<div class="wrap deck"><div class="tabs">{tabs}</div><div class="arrows"><button aria-label="Önceki sahne">{ic('go')}</button><button aria-label="Sonraki sahne">{ic('go')}</button></div></div></section>'''
productRows=''.join(f'<a href="{k}.html">{ic(v[3])}<b>{v[0]}</b><span>{v[1]}</span>{ic("up")}</a>' for k,v in products.items())
brandFilm='<section class="brandfilm">'+block('<div>'+intro('Pirio · 30 saniye','Ölçüden çizime, <em>sahadan ofise.</em>','Bir yolun eksenini çizen mühendis, araziyi ölçen ekip ve yatırım seçeneklerini değerlendiren yönetici. Pirio ailesi, aynı projenin farklı sorularına yanıt verir.')+link('kaynaklar','Tüm filmler','text')+'</div><div class="player"><video id="overview" preload="none" playsinline controls poster="assets/city.webp" src="assets/pirio.mp4" aria-label="Pirio ürün ailesi"></video><button class="audioSwitch" hidden>Sesi aç</button></div>','split')+'</section>'
home=show+brandFilm+block('<div>'+intro('Ürün ailesi','Bir projede<br><em>beş uzmanlık.</em>','Masaüstünde çizim yapın, QGIS araçlarınızı seçin veya saha ekibiniz için bir proje hazırlayın.')+link('urunler','Ürünleri karşılaştır','text')+'</div><div class="rows">'+productRows+'</div>','split')
home+=mapdemo()
home+='<section class="feature">'+picture('terrain')+'<div class="wrap">'+intro('Uygulama rehberi','Noktalar ne zaman<br>araziye dönüşür?','Ölçülerinizi birleştirmeden önce kotu, yüzey sınırını ve profil üzerindeki kırılmaları kontrol edin.')+link('arazi-modeli','Rehberi aç')+'</div></section>'
home+=block(intro('Çözümler','Sahada karşılaşılan sorunlar.')+cards(['veri-aktarimi','vadi','saha-ofis']))
page('index',slides[0][4],home)
def heading(a,b,c):return '<div class="wrap title"><p class="eyebrow">'+a+'</p><h1>'+b+'</h1><p>'+c+'</p></div>'
options=['Tümü','Masaüstü','QGIS','Saha']
table=''.join(f'<a href="{k}.html"><b>{p[0]}</b><span>{p[1]}</span><span>{p[5]}</span>{ic("up")}</a>' for k,p in products.items())
page('urunler','Pirio yazılımlarını kullanım alanı, platform ve geliştirme aşamasına göre karşılaştırın.',heading('Ürünler','İşinize uygun <em>Pirio.</em>','Çalıştığınız ortama göre ürünleri filtreleyin veya aşağıdaki tabloda geliştirme durumlarını karşılaştırın.')+block('<div class="filters">'+''.join(f'<button aria-pressed="{str(i==0).lower()}">{n}</button>' for i,n in enumerate(options))+'</div>'+cards([*products,'eklentiler']),'flush catalog')+block(intro('Karşılaştırma','Çalışma ortamları')+'<div class="matrix">'+table+'</div>','flush'))
page('cozumler','Veri aktarımı, arazi modeli, su şebekesi ve saha kayıtları için uygulamalı Pirio rehberleri.',heading('Çözümler','İşe <em>nereden</em> başlayacaksınız?','Elinizdeki veriden ulaşmak istediğiniz sonuca kadar her adımda hangi aracı kullanacağınızı görün.')+block(cards(['veri-aktarimi','arazi-modeli','vadi','saha-ofis']),'flush pairs'))
questions={
'cad-gis':('QGIS kurmam gerekiyor mu?','Pirio CAD-GIS bağımsız bir masaüstü uygulaması olarak geliştiriliyor. Çizimlerinizi doğrudan QGIS içinde düzenlemek istiyorsanız CAD Ağlı’yı inceleyin.'),
'cad-agli':('Her NCZ dosyasından arazi üretebilir miyim?','Yüzey üretimi için kot bilgisi taşıyan, alana dağılmış ölçülere ihtiyaç var. Yalnızca iki boyutlu çizgiler varsa ayrıca yükseklik verisi gerekir.'),
'geosuite':('Bütün modüller kullanıma açık mı?','Modüllerin ortak pakete taşınması sürüyor. Mevcut tekil eklentiler ve planlanan ortak işlevler farklı aşamalarda. Kullanmak istediğiniz komutu bize iletebilirsiniz.'),
'aqua':('Bir ön kontrol uygulama onayı sayılır mı?','Hayır. Örnek sonuçlar girilen ölçü, tüketim ve işletme varsayımlarına bağlıdır. Uygulama öncesinde sorumlu mühendis proje koşullarını doğrulamalıdır.'),
'platform':('','')}
def faq(rows):return ''.join('<details><summary>'+a+'</summary><p>'+b+'</p></details>' for a,b in rows)
focus={
'cad-gis':('Bir çizgi hangi soruları yanıtlayabilir?','Bugün bir hattın uzunluğunu ölçebiliyorsunuz. Sıradaki hedefimiz, aynı hat üzerinden etkilenen parselleri bulup kontrol sonucunu paftaya taşıyabilmeniz.','Ürün yol haritası',[
('Mekânsal analiz','Çizilen güzergâhın hangi parsellerden geçtiğini ve bir kesimin hangi kayda bağlı olduğunu proje içinde sorgulayabilmek.'),
('Yapay zekâ destekli komutlar','Kullanıcının tarif ettiği işi denetlenebilir komutlara dönüştürmek. İlk hedef, sınırlı komut kümesiyle çalışan bir prototip.'),
('Kodsuz otomasyon','Sık tekrarlanan kontrolleri, pafta hazırlığını ve raporlamayı kaydedilebilir işlem adımlarına bağlamak.'),
('Kurumsal veri','PostGIS ile ortak veri yönetimini ve saha ile ofis arasındaki proje akışını geliştirmek.')]),
'platform':('Bir kayıt, üç farklı saha işi.','Form değişir, konumla kayıt arasındaki ilişki korunur. İşe en yakın örneği seçin.','Kullanım örnekleri',[
('Altyapı bakım ekibi','Vana kodunu seçin, bakım durumunu işaretleyin ve müdahale sonrasının fotoğrafını ekleyin. Ofiste aynı kodla kontrol edin.'),
('Belediye envanteri','Parktaki her donatıyı türü ve durumuyla kaydedin. Eşitlemeden sonra onarım bekleyen kayıtları haritada süzün.'),
('Harita bürosu','Eksik ölçüleri ofiste işaretleyin. Ekip sahada bu noktalara dönüp ölçüsünü veya erişim engelini kayda eklesin.')]),
'cad-agli':('Ölçü dosyası geldikten sonra.','Çizim, yüzey ve pafta için hangi veriyi kullanacağınızı işin başında belirleyin.','Dosya ve çıktı',[
('NCZ → GeoPackage','Kaynak tabakaları aktardıktan sonra bilinen koordinatları ve kotları doğrulayın. Eksik Z değerleri aktarım sırasında kendiliğinden oluşmaz.'),
('Kotlu noktalar → Boy profili','Noktaların araziyi temsil ettiği sınır içinde yüzey üretin. Elinizde hazır yükseklik modeli varsa bu modeli de kullanabilirsiniz.'),
('Proje → Pafta','Tek bir konumu veya çevrilen alanı seçin. Kapsama giren paftaları ayrı ayrı düzenleyebilmek için baskı düzenlerini kullanın.')]),
'aqua':('En kısa hat en uygun hat mı?','Bir güzergâh daha az kazı gerektirirken başka bir güzergâh daha uygun basınç koşulları sağlayabilir. Kararı üç başlıkta inceleyin.','Karar desteği',[
('Kaynak ve talep','Bina ve dairelerden gelen yeni talebi mevcut kaynak kapasitesiyle karşılaştırın. Aynı kaynaktan beslenen hatları birlikte değerlendirin.'),
('Profil ve donatılar','Yüksek ve alçak noktaları profilde bulun. Vantuz, tahliye, pompa ve basınç düşürücü ihtiyaçlarını proje koşullarına göre inceleyin.'),
('Keşif ve maliyet','Hat uzunluğu, boru sınıfı ve kazı miktarı değiştiğinde birim fiyatlarınızla oluşan farkı karşılaştırın.')])}
questions['platform']=('İnternet olmadan hangi işlemler yapılabilir?','Çevrimdışı çalışacak katmanları, formları ve altlığı önceden cihaza indirin. Yerel kayıtları bağlantı geldiğinde eşitleyin. Aynı nesnenin farklı ekiplerce güncellenmesi durumunda değişiklikleri kontrol edin.')
def experiment():
 return '<section class="lab">'+block('<div>'+intro('Önizleme 12 · Etkileşimli örnek','Üç köşe.<br>Tek nesne.','İlk köşeden 3 metre sağa, 4 metre yukarı çıkın. Sonra 3 metre sağa, 4 metre aşağı inin. İki kenar da 5 metre. Bir kenara tıklayın ve seçime bakın.')+'''<button class="btn" id="draw">Çizimi baştan göster</button><p class="annotation">Önizleme komutunu açıklayan web simülasyonu.</p></div>
 <div class="plot"><div>ÇOKLU 500005;4550000 @3;4 @3;-4</div>
 <svg viewBox="0 0 440 270" aria-label="İki kenarlı açık çoklu çizgi" role="group">
 <path class="axis" d="M70 230H370 M220 30V230"/>
 <path class="line" d="M70 230L220 30 370 230" pathLength="1"/>
 <circle cx="70" cy="230" r="6"/><circle cx="220" cy="30" r="6"/><circle cx="370" cy="230" r="6"/>
 <text x="87" y="121">5 m</text><text x="315" y="121">5 m</text>
 <path class="edge" tabindex="0" role="button" aria-label="Sol kenarı seç" d="M70 230L220 30"/>
 <path class="edge" tabindex="0" role="button" aria-label="Sağ kenarı seç" d="M220 30L370 230"/>
 </svg><div id="readout" aria-live="polite">3 köşe · 2 kenar · 10 m</div></div>''','split')+'</section>'
for k,(name,tag,img,sym,d,state,rows,related) in products.items():
 action=(film(k,'Filmi izle · '+('00:48' if k=='cad-gis' else '02:30' if k=='aqua' else '00:30')) if k!='geosuite' else '')+link(related,'İlgili araçlar' if k=='geosuite' else 'Çap karşılaştırması' if k=='aqua' else 'Uygulama rehberi','text')
 body=hero(k,name,d,img,'<small>'+state+'</small>'+action,'urunler')
 if k=='cad-gis':body+=experiment()
 body+=block('<div>'+intro(tag,{'cad-gis':'Çizim sırasında','geosuite':'Tek pakette ne değişecek?','aqua':'Arşivden imalata','cad-agli':'Çizim masanız QGIS’te.','platform':'Bir saha gününün akışı'}[k])+'</div>'+steps(rows),'split')
 if k=='aqua':
  body+='<section class="pale">'+block('<figure class="screen"><img src="assets/sel.png" alt="Pirio Aqua test projesinde iki alternatif hat" loading="lazy"><figcaption>Pirio Aqua 0.8.3 · Test ekranı</figcaption></figure><div>'+intro('Güzergâh seçimi','Aynı hedefe iki yol.','Seçilen noktalar ilk güzergâhı oluşturuyor. Üstteki noktalardan geçen alternatif, farklı bir kesim uzunluğu ve kot profili anlamına geliyor.')+link('vadi','Basınç örneğini dene','text')+'</div>','split')+'</section>'
 if k=='geosuite': body+='<section class="pale">'+block(intro('Modül planı','GeoSuite içinde')+faq([('Çizim ve ölçme','CAD Ağlı çizim komutları, Survey Abana ölçü işlemleri, Measure Cide ise metraj araçları için planlanıyor.'),('Dönüşüm ve parsel','Transform Tosya veri dönüşümlerini, Parcel Pınarbaşı parsel işlemlerini ortak bir arayüzde sunmayı hedefliyor.'),('Otomasyon','Automation Altay ile tekrarlanan proje işlemlerini ortak komutlarla yürütmeyi hedefliyoruz.')]))+'</section>'
 if k in focus:
  lead,story,tag2,items=focus[k]
  body+='<section class="cases">'+block('<div>'+intro(tag2,lead,story)+'</div><div>'+faq(items).replace('<details>','<details open>',1)+'</div>','split')+'</section>'
 body+=block('<div>'+intro('Sık sorulanlar','Başlamadan önce')+'</div><div>'+faq([questions[k],('Sürümü nasıl değerlendirebilirim?','İletişim sayfasında '+name+' seçeneğini seçin. Kullandığınız yazılım sürümünü ve örnek iş akışınızı belirtin. Test erişimi ve uyumluluk durumunu birlikte değerlendirelim.')])+link('iletisim','Ürün hakkında yazın','text').replace('iletisim.html','iletisim.html?urun='+k)+'</div>','split')
 if k=='geosuite': body+=mapdemo()
 page(k,d,body,'urunler')
tools=[('Pirio DGN Converter','DGN V7 ve V8 dosyalarındaki tabakaları geometri türlerine ayırın. Düzenlenebilir yazıları inceleyin. Bazı ortak hücreler eksik çözülebilir, dönüşüm raporunu kontrol edin.'),('GeoKML','KML dosyalarını QGIS projesinde düzenlemek ve harita verisini paylaşmak için kullanın. Aktarımdan sonra etiketleri ve geometrileri karşılaştırın.'),('Pirio Layer Manager','Haritada bir bölge belirleyin. Kesişen katmanları önizleyin, gruplandırın ve dışa aktarın. Tek nesneye tıklayarak ilgili katmanı etkinleştirin.'),('GeoYazı','Harita yazılarını düzenleyin. Etiketlerle çizimden aktarılan yazıların birbirini örttüğü alanları baskı ölçeğinde inceleyin.'),('Seçili Hat Metrajı','Bir güzergâha ait çizgileri seçin ve toplam uzunluğu alın. Ölçü birimini kontrol edin. Seçimin dışında kalan hatlar toplama girmez.'),('Karayolu Otomasyonu','Karayolu geçişlerine ilişkin proje verilerini QGIS ortamında hazırlayın. Üretilen belgeleri güncel kurum şablonuyla karşılaştırın.')]
page('eklentiler','DGN, KML, katman yönetimi, harita yazıları ve metraj için QGIS eklentileri.',hero('eklentiler','QGIS eklentileri','Günlük çizim ve veri hazırlama işlerinde kullanabileceğiniz bağımsız araçlar.','archive',link('geosuite','GeoSuite planı','btn navy'),'urunler')+block(steps(tools)+'<div>'+intro('Kullanım','Uyumluluk kontrolü','Araçlar farklı test aşamalarında. İşletim sisteminiz, QGIS sürümünüz ve dosya biçiminizle birlikte bilgi isteyin.')+link('iletisim','Bilgi isteyin','text')+'</div>','split'),'urunler')
def profile():
 return '''<div class="profile"><svg viewBox="0 0 500 204" role="img" aria-label="Örnek profil, kotlar 812 ile 846 metre arasında"><path fill="#a3e5d5" d="M10 166 130 86 250 30 370 122 490 70V202H10Z"/><path stroke="#00766e" stroke-width="4" fill="none" d="M10 166 130 86 250 30 370 122 490 70"/><circle id="marker" cx="250" cy="30" r="9" fill="#092540" stroke="white" stroke-width="3"/></svg>
 <label for="station">Ölçü noktası seçin</label><input id="station" type="range" min="0" max="4" value="2"><output for="station">N3 · 200 m · Kot 846 m</output></div>'''
for k,(t,tag,img,product,d,rows) in guides.items():
 b=hero(k,t,d,img,link(product,titles[product],'btn navy'),'cozumler')+block('<div>'+intro('Uygulama rehberi','Üç adımda kontrol')+'</div>'+steps(rows),'split')
 if k=='arazi-modeli':b+='<section class="pale">'+block('<div>'+intro('Etkileşimli örnek','Hat boyunca kot','Sürgüyü hareket ettirerek her 100 metrede bir alınan ölçüleri inceleyin. En yüksek nokta üçüncü ölçüde. Bu temsili profil, beş örnek noktadan oluşuyor.')+'</div>'+profile(),'split')+'</section>'
 b+=block(intro('Devamını keşfedin','İlgili ürünler')+cards([product,'eklentiler' if product=='cad-gis' else 'geosuite']),'pairs')
 page(k,d,b,'cozumler')
vadi=hero('vadi','Boru çapı değişirse <em>ne olur?</em>','Bir köyün mevcut şebekesine toplam 162 daire bulunan 100 bina ekleniyor. B_Vadi testinde yeni bölümün hesaplanan ek talebi 2,038 L/s.','river',link('aqua','Pirio Aqua','btn navy'),'cozumler')
vadi+=block('''<div>'''+intro('B_Vadi · Sentetik veri','Bir çap seçin.','Ana hat ve kollar için tek çap denemelerini karşılaştırın. Çap arttıkça bu örnekteki en düşük basıncın proje eşiğine nasıl yaklaştığına bakın.')+'''
<div class="sizes" role="group" aria-label="PE100 SDR11 dış çapı, mm"><button aria-pressed="false">Ø75</button><button aria-pressed="true">Ø90</button><button aria-pressed="false">Ø110</button></div>
<a class="text" href="assets/b-vadi.csv" download>Örnek tabloyu indir (CSV) ↓</a></div>
<div class="result" aria-live="polite"><small>En düşük basınç</small><div><strong>1,490</strong> bar</div><div class="meter"><i></i></div><small>Bu örneğin eşiği · 1,500 bar</small><p>Eşiğin 0,010 bar altında.</p></div>''','split')
vadi+=block(intro('Nasıl okumalı?','Sonucun sınırları','Değerler Pirio Aqua 0.8.5.2 test raporundaki önceden hesaplanmış PE100 SDR11 tek çap taramasından alınmıştır. Ø110 bu üç seçenek içinde örnek basınç eşiğini aşar. Kesimlere göre değişen boru planı farklı sonuç verir. Bu karşılaştırma uygulama onayı veya boru önerisi değildir.'),'flush')
page('vadi','Pirio Aqua B_Vadi örneğinde 75, 90 ve 110 mm borular için hesaplanan en düşük basınçları karşılaştırın.',vadi,'cozumler')
(root/'assets/b-vadi.csv').write_text('B_Vadi sentetik örnek - PE100 SDR11 çap (mm);Minimum basınç (bar);Maksimum basınç (bar);Azami hız (m/s)\n75;0,716;4,903;0,688\n90;1,490;4,903;0,651\n110;1,800;4,903;0,651\n',encoding='utf-8-sig')
def videocards():
 items=[('cad-gis','engine','Pirio CAD-GIS','00:48'),('platform','valve','Pirio Platform','00:30'),('cad-agli','draft','Pirio CAD Ağlı','00:30'),('aqua','dam','Pirio Aqua','02:30'),('pirio','city','','00:30')]
 return ''.join(f'<figure>{picture(img)}<div>'+film(key,t).replace('class="play"','class="play" aria-label="'+(t or 'Pirio ürün ailesi')+' filmini izle"')+f'<small>{dur}</small></div></figure>' for key,img,t,dur in items)
films=videocards()
page('kaynaklar','Pirio ürün filmleri, teknik çizim, konumsal veri ve saha uygulamaları için rehberler.',heading('Kaynaklar','İzleyin, <em>deneyin.</em>','Bir çizginin nasıl oluştuğunu, bir ölçünün ofise nasıl ulaştığını ve haritadaki verinin proje kararlarına nasıl yön verdiğini keşfedin.')+block(films,'flush films')+block(intro('Uygulama kitaplığı','Adım adım rehberler')+cards(list(guides)) +link('vadi','B_Vadi örneği ve veri tablosu','text'),'flush'))
corp=hero('kurumsal','Haritadan gelen <em>bir yazılım ekibi.</em>','GeoKod olarak Kastamonu’da harita mühendisliği ve yazılım geliştirmeyi bir araya getiriyoruz. Pirio’yu, sahadaki bir ölçünün ofiste çizime, analize ve karara dönüşürken izlediği yolu düşünerek tasarlıyoruz.','office',geo())
corp+='<section class="feature">'+picture('engine')+'<div class="wrap">'+intro('Ana hedefimiz','Pirio CAD-GIS','Tek bir güzergâhın ölçüsü, çizimi ve parsel ilişkisi farklı dosyalara dağıldığında her değişikliği yeniden kontrol etmek gerekir. Bağımsız masaüstü yazılımımızı bu işleri aynı proje içinde yapabilmek için geliştiriyoruz.')+link('cad-gis','CAD-GIS’i keşfedin')+film('cad-gis','Filmi izle · 00:48')+'</div></section>'
corp+=block('<div>'+intro('Ürün ailesi','Her araç, <em>gerçek bir sorudan.</em>','Sahadaki ekibin ve ofisteki mühendisin yaşadığı sorunlar ürünlerimizin hangi işi önce çözmesi gerektiğini belirliyor.')+'</div><div class="stories">'+''.join(f'<a href="{k}.html"><small>{titles[k]}</small><h3>{question}</h3><p>{answer}</p></a>' for k,question,answer in [
('cad-agli','Yıllar önceki çizim bugün nasıl kullanılır?','NCZ tabakalarını ve kotları QGIS’e taşıyıp güncel araziyle birlikte inceleyerek.'),
('geosuite','Ekip her projede aynı araçları mı arıyor?','Çizimden metraja, farklı görevlerin komutlarını tek bir modüler pakette topluyoruz.'),
('platform','Bu fotoğraf hangi kayda aitti?','Saha notunu, fotoğrafı ve konumu tek bir nesneye bağlayarak ofiste yeniden eşleştirme işini azaltıyoruz.'),
('aqua','Yeni hat eski aboneleri etkiler mi?','İlave talebin mevcut şebekeye etkisini tasarım aşamasında karşılaştırmaya yardımcı oluyoruz.')])+'</div>','split')
corp+='<section class="pale">'+block('<div>'+intro('Geliştirme yaklaşımımız','Önce küçük bir ölçü, sonra büyük bir proje.','Bir komutun yaptığı işi ölçülebilir bir örnekle sınarız. CAD-GIS için bu bazen yalnızca üç köşe ve iki kenardır.')+link('cad-gis','Çizim örneğini deneyin','text')+'</div>'+steps([('Ölçüyü doğrula','Her biri beş metre olan iki kenarın toplamını ve nesne sayısını kontrol ederiz.'),('Kaydı yeniden aç','Projeyi kapatıp yeniden açtığımızda aynı kimlik ve katmanla karşılaşmayı bekleriz.'),('Sınırı görünür kıl','Bir dosya biçiminde henüz desteklenmeyen geometri varsa, kullanıcıyı aktarım öncesinde bilgilendirmeyi önceliklendiririz.')]),'split')+'</section>'
page('kurumsal','Kastamonu’da GeoKod tarafından geliştirilen Pirio CAD-GIS ve onu tamamlayan harita mühendisliği yazılımları.',corp)
contact='''<div>'''+intro('İletişim','Projenizi <em>anlatın.</em>','Hangi verilerle çalışıyorsunuz? Hangi aşamada desteğe ihtiyacınız var? Kısa bir örnekle bize yazın.')+'''<a class="text" href="mailto:info@pirio.app">info@pirio.app ↗</a><p>GeoKod Geospatial · Kastamonu, Türkiye</p>'''+geo()+'''</div><div class="compose"><h3>E-posta taslağı</h3><label for="topic">Ürün veya konu</label><select id="topic"><option value="genel">Genel bilgi ve iş birliği</option>'''+''.join(f'<option value="{k}">{titles[k]}</option>' for k in [*products,'eklentiler'])+'''</select><label for="note">Mesajınız</label><textarea id="note" maxlength="550" rows="5" placeholder="Kullandığınız yazılımı ve ihtiyacınızı paylaşın."></textarea><a class="btn navy" id="mail" href="mailto:info@pirio.app">E-posta uygulamasını aç ↗</a><button id="copy">Taslağı kopyala</button><small id="status" role="status">Gönderimi kendi e-posta uygulamanızda tamamlarsınız. Bu sayfa mesajınızı kaydetmez.</small></div>'''
page('iletisim','GeoKod Geospatial ile Pirio ürünleri, test sürümleri ve iş birliği hakkında iletişime geçin.',block(contact.replace('h2>','h1>'),'split contact'))
page('404','Sayfa bulunamadı',heading('404','Bu sayfa bulunamadı.','Aradığınız ürünün adresi değişmiş olabilir.')+block(link('index','Ana sayfaya dön'),'flush'))
(root/'search.js').write_text('const pages = '+json.dumps(index,ensure_ascii=False,indent=1)+';',encoding='utf8')
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://pirio.app/{k if k!="index" else ""}</loc></url>\n' for k in titles)+'</urlset>')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://pirio.app/sitemap.xml\n')
