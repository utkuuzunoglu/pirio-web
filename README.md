# Pirio • GeoKod Geospatial

16 sayfa ve özel 404 ekranı. Statik HTML, CSS, JavaScript. Sunucuda derleme veya paket kurulumu gerekmez. Film ve yazı tipleri yereldir.

## Bilgisayarda açma

1. ZIP dosyasının tamamını ayıklayın. ZIP içinden tek dosya açmayın.
2. public klasöründeki index.html dosyasını Chrome veya Edge ile açın. Ürün sayfalarını, aramayı, menüleri ve filmleri kontrol edin.
3. Tarayıcı yerel dosyalarda yazı tipi, geçiş veya pano erişimini kısıtlarsa Cloudflare önizlemesini kullanın. Python kurulu bilgisayarda aşağıdaki komut da kullanılabilir. Komutu README.md dosyasının bulunduğu dizinde çalıştırın.

    python -m http.server 8000 --directory public

Tarayıcıda http://localhost:8000 adresini açın. Bu sunucu Cloudflare'ın _headers ayarlarını uygulamaz.

## GitHub üzerinden yayın

1. GitHub’da mevcut pirio-web deposuna girin. main seçiliyken Code → Download ZIP ile yedek alın.
2. Sol üstte main düğmesini açın. pirio-kurumsal-v4 yazın. Create branch ile main üzerinden bu dalı oluşturun.
3. Yeni dalın seçili olduğunu doğrulayın. Ana dizinde Add file → Upload files açın. Çıkardığınız public klasörünü, README.md ve build.py dosyalarını birlikte yükleme kutusuna sürükleyin. Üst klasörü veya ZIP’i sürüklemeyin. Önceki sürümden dosya kopyalamayın.
4. Listede public/index.html, public/urunler.html, public/_headers ve public/assets/pirio.mp4 yollarını arayın. public/public görüyorsanız kaydetmeden iptal edip doğru dizinde tekrar deneyin. Mevcut dosyaları tek tek silmeyin.
5. Commit mesajı olarak “Pirio kurumsal site v4” yazın. Değişiklikleri pirio-kurumsal-v4 dalına kaydedin.
6. Pull requests → New pull request. Base main, compare pirio-kurumsal-v4 seçin. Files changed bölümünde beklenmeyen silme olmadığını kontrol edin. Create pull request ile isteği açın.
7. Cloudflare → Workers & Pages → mevcut pirio-web projesi → Deployments. Önizlemeler etkinse dal adını ve son commit'i eşleştirin. Preview adresini açın. Önizleme görünmüyorsa dal dağıtımı ayarlarını ve dağıtım günlüğünü kontrol edin. Yeni proje açmayın.
8. Aşağıdaki testleri tamamlayın. GitHub'da Merge pull request → Confirm merge ile yayına alın.
9. Cloudflare dağıtımında Production başarısını ve aynı commit'i kontrol edin. Ana adresi ve örneğin /aqua yolunu yeni sekmede açın. Mevcut özel alan adlarını kontrol edin. Bu sürüm için DNS veya posta ayarı değişikliği gerekmez.
10. Geri dönüş için birleştirilen istekte Revert seçeneğini kullanarak geri alma isteği oluşturun. Değişiklikleri inceleyip birleştirin. Aynı dosyalara daha sonra müdahale edildiyse çakışmaları kontrol edin.

## Önizleme kontrolleri

- Ana sayfada ilk görselin altına kaydırın. Film yarıdan fazla görünür olunca sesli oynatmayı dener. Tarayıcı izin vermediğinde sessiz başlar ve Sesi aç düğmesi görünür. Sistem hareket azaltma tercihi açıksa filmi elle başlatın. Ekrandan çıkınca veya sekme gizlenince durur.
- CAD-GIS sayfasında iki kenardan birini seçin. Her ikisi de vurgulanmalı. Bu bölüm, tanıtım amaçlı web simülasyonudur. Masaüstü yazılımı ve kaynak kodları bu pakete dahil değildir.
- Kaynaklar sayfası CAD-GIS ile açılır. Son film kartında yalnızca süre ve oynatma düğmesi vardır.

- Ürünler sayfasındaki QGIS filtresi dört seçenek göstermeli. Saha filtresi Pirio Platform’u göstermeli.
- Aramada basinc yazıldığında Boru çapı ve basınç sayfası bulunmalı.
- Ana sayfadaki dere yatağı, çalışma alanı ve ölçü noktası kontrollerini ayrı ayrı değiştirin.
- Arazi modeli rehberinde N4 noktasında 300 m ve kot 823 m gösterilmeli.
- B_Vadi örneğinde Ø75, Ø90, Ø110 sırasıyla 0,716 / 1,490 / 1,800 bar göstermeli. CSV indirmeyi kontrol edin.
- Kaynaklar sayfasındaki beş filmi açın. Kapatınca oynatmanın durduğunu kontrol edin.
- Aqua → Ürün hakkında yazın bağlantısı doğru konuyu seçmeli. İletişim e-posta uygulamasını açar. Pano kısıtlıysa metni elle kopyalayın.
- Mobil menüyü, klavye ile gezintiyi ve geçersiz URL için özel 404 sayfasını kontrol edin.

## Yapılandırma

Mevcut Cloudflare Pages Git entegrasyonu için üretim dalı main, framework None, build komutu boş, çıktı dizini public, kök varsayılan. Ana adres https://pirio.app/ varsayıldı. Başka bir birincil adres kullanılıyorsa build.py içindeki URL'leri değiştirip sayfaları yeniden üretin. Cloudflare Pages HTML uzantılarını kaldırdığı için sitemap ve canonical URL'lerde uzantı yoktur.

## Bakım

- Hazır public klasörü yayın için yeterlidir. build.py yalnızca geliştiricinin düzenli içerik güncellemesi içindir. Python 3.10 veya üzeri ile çalışır, ek paket istemez.
- İçerik ve şablonlar build.py içindedir. python build.py komutu HTML, arama dizini, örnek CSV, robots.txt ve site haritasını yeniden üretir. Üretilen sayfalara elle yaptığınız değişikliklerin üzerine yazar. Önce ayrı dalda çalışın.
- Görsel stil public/style.css, etkileşimler public/app.js içindedir. Örnek basınç verileri değişirse app.js ve build.py birlikte güncellenmelidir.
- Ürünler geliştirme veya değerlendirme aşamasındadır. Su örneği ve profil eğitim amaçlıdır. Gerçek mühendislik projesi veya müşteri referansı sunulmaz.
- Harita, şehir, ofis ve saha görselleri yapay zekâ ile üretilmiş temsili sahnelerdir. k.png ve sel.png Pirio Aqua test ekranlarıdır. pirio.mp4, cad-gis.mp4, cad-agli.mp4 ve platform.mp4 özgün enstrümantal müzik ve ekran metinleri içerir. aqua.mp4 mevcut tanıtım filminin web kopyasıdır.
- Manrope ve Lora lisansları public/assets içindedir. Pirio ve GeoKod marka görselleri hak sahiplerine aittir. Deponun açık olması kod, marka veya medyanın kullanımına tek başına izin vermez.
