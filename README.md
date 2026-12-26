# Aryolas web sitesi

## Değişiklik nasıl yayına girer
1. `main` dalına gönderilen her değişiklikte GitHub Actions siteyi üretir ve denetler.
2. Denetim temizse hazır site `yayin` dalına yazılır. Hata varsa `yayin` değişmez, canlı site olduğu gibi kalır.
3. Hosting'deki `guncelle.php` beş dakikada bir `yayin` dalına bakar, yalnızca değişen dosyaları indirir, özetlerini doğrular ve `public_html` içine koyar.

GitHub'ın hosting'e bağlanması gerekmez; hosting şifresi hiçbir yerde saklanmaz. `yayin` dalını elle değiştirmeyin. Eski haline dönmek için `main` üzerindeki commit'i geri alın (revert).

### İlk kurulum (Güzel Hosting, gcPanel)
1. Dosyalar > Dosya Yöneticisi: `public_html` DIŞINDA, ana dizinde `aryolas` klasörü açın ve `hosting/guncelle.php` dosyasını oraya koyun.
2. Gelişmiş > Cron İşleri: beş dakikada bir seçin, komut: `/usr/local/bin/php /home/KULLANICI/aryolas/guncelle.php`
3. Depo özel ise aynı klasöre `anahtar.txt` koyun. İçinde yalnızca bu depoyu okuyabilen (Contents: Read-only) bir GitHub fine-grained token olmalı. Depo herkese açıksa gerekmez.

## Elle yükleme (yedek yol)
`python3 olustur.py` çalıştırın, `yayin/` klasörünün içindekileri zip'leyin ve web kök dizininde açın.

| Panel | Web kök dizini |
| --- | --- |
| cPanel | `public_html` |
| DirectAdmin | `domains/aryolas.com.tr/public_html` |
| Plesk | `httpdocs` |

1. Kök dizindeki mevcut dosyaları yedekleyin. Hosting'in varsayılan `index` dosyasını silin.
2. Zip dosyasını kök dizine yükleyip orada açın, sonra zip'i silin.
3. Güvenlik > Lets Encrypt SSL ile sertifikayı kurun. Sonra Alan Adları > Alan Adları'nda "HTTPS'ye Zorla Yönlendirme" anahtarını açın.
4. Alan adı başka bir sunucuyu gösteriyorsa yalnızca A veya CNAME kayıtlarını değiştirin. MX ve TXT kayıtlarına dokunmayın, yoksa info@ e-postası durabilir.
5. Google Search Console ve Bing Webmaster Tools'a alan adını ekleyip `sitemap.xml` adresini gönderin.

`.htaccess` güvenlik başlıklarını ve engelleri de taşır. Dışarıdan bir servis (Analytics, harita, video) eklenecekse önce `olustur.py` içindeki Content-Security-Policy satırına izin verin.

Bilgisayarda denemek için: `python3 -m http.server 8000 -d yayin` ve http://localhost:8000

## Bilgi değiştirme
`ayarlar.json` dosyasını düzenleyip `python3 olustur.py` çalıştırın. Ek paket gerekmez.
- Fiyat girilen ürün için Google'ın okuduğu ürün verisi otomatik eklenir.
- Yayını Google'dan gizlemek için `yayinda` değerini `false` yapın.
- Yeni yazı: `kaynak/icerik.py` içine mevcut yazılardan birini örnek alarak ekleyin. Liste ve site haritası kendiliğinden güncellenir.
- Görseller `kaynak/img` içinde. Gerçek ürün fotoğrafı çekilince aynı adla değiştirin (webp).

## Yazarken
"%100 doğal", "hakiki", "saf" ve sağlık vaatleri kullanmayın. Asitliği tek başına yazmayın. "Edremit Zeytinyağı" adını coğrafi işaret denetimi yoksa ürün adı olarak kullanmayın.
