# Aryolas web sitesi

## Değişiklik nasıl yayına girer
`main` dalına gönderilen her değişiklik GitHub Actions ile siteyi yeniden üretir, denetler ve FTPS ile hosting'e yükler. Yalnızca değişen dosyalar gider. Denetim hata bulursa yükleme durur, canlı site olduğu gibi kalır.

Durumu deponun **Actions** sekmesinden izleyin. Eski haline dönmek için ilgili commit'i geri alın (revert); site kendiliğinden eski haline döner.

Hosting'deki dosyaları elle değiştirmeyin; dosya bir sonraki değişiminde üzerine yazılır.

### İlk kurulum
FTP sunucusu ve kullanıcı adı `.github/workflows/yayinla.yml` içinde yazılı. Tek gizli bilgi şifredir: Settings > Secrets and variables > Actions altında `FTP_SIFRE` adıyla durur. FTP hesabı yalnızca `public_html` klasörüne yetkilidir.

## Elle yükleme (yedek yol)
`python3 olustur.py` çalıştırın, `yayin/` klasörünün içindekileri zip'leyin ve web kök dizininde açın.

| Panel | Web kök dizini |
| --- | --- |
| cPanel | `public_html` |
| DirectAdmin | `domains/aryolas.com.tr/public_html` |
| Plesk | `httpdocs` |

1. Kök dizindeki mevcut dosyaları yedekleyin. Hosting'in varsayılan `index` dosyasını silin.
2. Zip dosyasını kök dizine yükleyip orada açın, sonra zip'i silin.
3. SSL sertifikasını etkinleştirin. Çalıştığını gördükten sonra panelden HTTPS yönlendirmesini açın.
4. Alan adı başka bir sunucuyu gösteriyorsa yalnızca A veya CNAME kayıtlarını değiştirin. MX ve TXT kayıtlarına dokunmayın, yoksa info@ e-postası durabilir.
5. Google Search Console ve Bing Webmaster Tools'a alan adını ekleyip `sitemap.xml` adresini gönderin.

`.htaccess` Linux, `web.config` Windows sunucu içindir. İkisi bir arada durabilir.

Bilgisayarda denemek için: `python3 -m http.server 8000 -d yayin` ve http://localhost:8000

## Bilgi değiştirme
`ayarlar.json` dosyasını düzenleyip `python3 olustur.py` çalıştırın. Ek paket gerekmez.
- Fiyat girilen ürün için Google'ın okuduğu ürün verisi otomatik eklenir.
- Yayını Google'dan gizlemek için `yayinda` değerini `false` yapın.
- Yeni yazı: `kaynak/icerik.py` içine mevcut yazılardan birini örnek alarak ekleyin. Liste ve site haritası kendiliğinden güncellenir.
- Görseller `kaynak/img` içinde. Gerçek ürün fotoğrafı çekilince aynı adla değiştirin (webp).

## Yazarken
"%100 doğal", "hakiki", "saf" ve sağlık vaatleri kullanmayın. Asitliği tek başına yazmayın. "Edremit Zeytinyağı" adını coğrafi işaret denetimi yoksa ürün adı olarak kullanmayın.
