# Sayfa metinleri. {M} marka adıdır. Bağlantılar [[sayfa-adi|metin]] biçiminde yazılır.
SORULAR = [
 ("Doğal zeytinyağı ile natürel sızma aynı şey mi?",
  "Büyük ölçüde evet. “Doğal” günlük dilde, “natürel” ise mevzuatta kullanılan kelimedir. Natürel zeytinyağı yalnızca yıkama, santrifüj ve süzme gibi mekanik işlemlerle elde edilir. Natürel sızma bu grubun en üst sınıfıdır: serbest asitliği en fazla %0,8 olabilir."),
 ("Zeytinyağının buzdolabında donması ne anlama gelir?",
  "Tek başına bir şey kanıtlamaz. Katılaşma, zeytinin çeşidine ve yağ asidi dengesine göre değişir. Donmayan bir yağ da iyi, donan bir yağ da karışık olabilir. Güvenilir yol analiz raporudur."),
 ("Yeşil zeytinyağı sarı olandan daha mı iyidir?",
  "Hayır. Renk; zeytin çeşidine, olgunluğa ve yağın yaşına göre değişir. Profesyonel tadımcılar renkten etkilenmemek için koyu renkli bardak kullanır."),
 ("Natürel sızma zeytinyağıyla yemek pişirilir mi?",
  "Evet. Tencere yemeklerinde, fırında ve tavada kullanılabilir. Uluslararası Zeytin Konseyi zeytinyağının dumanlanma noktasını yaklaşık 210 °C, uygun kızartma sıcaklığını yaklaşık 180 °C olarak verir."),
 ("Açılan şişeyi ne kadar sürede bitirmeliyim?",
  "Kapağı her açtığınızda yağ havayla temas eder. Şişeyi iki üç ay içinde bitirecek boyu seçmek iyi bir ölçüdür. Kapağı kapalı, ışıktan ve ocaktan uzak tutun."),
]

SAYFALAR = {}

SAYFALAR["dogal-zeytinyagi"] = dict(
 menu="Doğal zeytinyağı",
 baslik="Doğal zeytinyağı nedir, nasıl seçilir?",
 title="Doğal Zeytinyağı Nedir, Nasıl Seçilir? | {M}",
 desc="Doğal zeytinyağı nedir, rivieradan farkı ne, etikette neye bakılır? Sınıflar, analiz değerleri ve sık yapılan ev testlerinin gerçeği.",
 lead="Doğal zeytinyağı, zeytinin sıkılıp ayrıştırılmasıyla elde edilen ve rafine edilmeyen yağdır. Etiketteki karşılığı “natürel sızma” veya “natürel birinci”dir.",
 govde="""
<p class="cevap">Kısa cevap: Etikette <b>natürel sızma zeytinyağı</b> yazan, hasat dönemi belli, koyu cam ya da teneke ambalajlı bir yağ arayın. Satıcıdan partinin analiz raporunu isteyin. Renge ve buzdolabı testine göre karar vermeyin.</p>
<h2>“Doğal” kelimesi neyi anlatır?</h2>
<p>Zeytinyağı bir meyve suyu gibi elde edilir. Zeytin yıkanır, ezilir, hamuru yoğrulur, yağ sudan ve posadan santrifüjle ayrılır. Bu sırada çözücü, ağartma veya yüksek ısı kullanılmıyorsa yağ zeytindeki halini korur. Mevzuatta bu yağların adı <b>natürel zeytinyağı</b>dır ve içine hiçbir katkı maddesi eklenemez.</p>
<p>Rafine zeytinyağında ise kusurlu yağın tadı, kokusu ve asitliği işlemle giderilir. Riviera, rafine yağ ile natürel yağın karışımıdır. İkisi de zeytinden gelir ve güvenle tüketilir, ama “doğal zeytinyağı” diye arayanların kastettiği yağ bunlar değildir.</p>
<h2>Zeytinyağı sınıfları yan yana</h2>
<div class="scroll"><table><thead><tr><th>Sınıf</th><th>Nasıl elde edilir</th><th>En fazla asitlik</th></tr></thead><tbody>
<tr><th>Natürel sızma</th><td>Yalnızca mekanik işlem</td><td class="s">%0,8</td></tr>
<tr><th>Natürel birinci</th><td>Yalnızca mekanik işlem</td><td class="s">%2,0</td></tr>
<tr><th>Riviera</th><td>Rafine ve natürel yağ karışımı</td><td class="s">%1,0</td></tr>
<tr><th>Rafine</th><td>Rafinasyon</td><td class="s">%0,3</td></tr></tbody></table></div>
<p class="kay">Kaynak: Türk Gıda Kodeksi Zeytinyağı ve Pirina Yağı Tebliği (2017/26).</p>
<p>Tabloda ilginç bir ayrıntı var: asitliği en düşük olan sınıf rafine yağ. Yani düşük asit tek başına doğallık göstergesi değildir. Bunun ayrıntısını [[zeytinyagi-asit-orani|asit oranı yazımızda]] anlattık.</p>
<h2>Etiketi beş adımda okuyun</h2>
<ol>
<li><b>Sınıf adı.</b> “Natürel sızma zeytinyağı” ifadesi açıkça yazmalı. “Sızma lezzetinde” gibi yakıştırmalar sınıf adı değildir.</li>
<li><b>Hasat dönemi.</b> Zeytinyağı şarap gibi yıllanmaz, tazeliğini kaybeder. En son hasadı arayın.</li>
<li><b>Köken.</b> Bölge ve mümkünse zeytin çeşidi belirtilmeli.</li>
<li><b>Ambalaj.</b> Koyu cam veya teneke, yağı ışıktan korur. Güneş alan rafta duran şeffaf şişeden uzak durun.</li>
<li><b>İzlenebilirlik.</b> Parti numarası olmalı ve sorduğunuzda o partinin analizini gösterebilmeliler.</li></ol>
<h2>Ev testleri neden yanıltır?</h2>
<p><b>Buzdolabı testi:</b> Yağın soğukta katılaşması zeytinin çeşidine ve yağ asidi dengesine bağlıdır. İki iyi yağdan biri donabilir, diğeri donmayabilir.</p>
<p><b>Su testi:</b> Bütün bitkisel yağlar suyun üstünde yüzer. Bu test hiçbir şeyi ayırt etmez.</p>
<p><b>Renk testi:</b> Erken hasat yağ yeşile, olgun hasat yağ sarıya döner. İkisi de natürel sızma olabilir.</p>
<p>Karışımı kesin olarak gösteren şey laboratuvar analizidir. Raporu nasıl okuyacağınızı [[zeytinyagi-analiz-degerleri|analiz değerleri yazısında]] bulabilirsiniz.</p>
<h2>Tadarken ne aramalı?</h2>
<p>Bir çay kaşığı yağı avucunuzda ısıtın, koklayın, sonra yudumlayıp ağzınızda gezdirin. İyi bir natürel sızmada taze ot, yeşil elma, badem ya da domates yaprağı gibi bir koku gelir. Dilin yanlarında hafif acılık, yutarken boğazda yakıcılık hissedilir. Bunlar kusur değildir; taze zeytinden gelen fenolik bileşiklerin tadıdır. Küf, sirke veya bayat fındık kokusu ise kusurdur.</p>
<h2>Hangi yemekte hangi yağ?</h2>
<ul><li><b>Çiğ kullanım:</b> Salata, meze ve kahvaltıda karakterli bir [[erken-hasat-zeytinyagi|erken hasat]] yağ öne çıkar.</li>
<li><b>Tencere yemeği:</b> Daha yumuşak, olgun hasat bir natürel sızma dengeli sonuç verir.</li>
<li><b>Kızartma:</b> Isıyı kontrol ederek yapılabilir. Ayrıntılar [[zeytinyagi-ile-kizartma|kızartma yazımızda]].</li></ul>
""", sorular=[0,1,2])

SAYFALAR["kaliteli-zeytinyagi-nasil-anlasilir"] = dict(
 rehber=True, baslik="Kaliteli zeytinyağı nasıl anlaşılır?",
 title="Kaliteli Zeytinyağı Nasıl Anlaşılır? 6 Güvenilir İşaret | {M}",
 desc="Buzdolabı testi, renk ve su testi neden işe yaramaz? Kaliteli zeytinyağını anlamanın altı güvenilir işareti: etiket, hasat, ambalaj, analiz, koku ve tat.",
 ozet="Buzdolabı testini unutun. Güvenebileceğiniz altı işaret var.",
 lead="Evde yapılan testlerin çoğu zeytinyağını değil, zeytinin çeşidini ölçer. Güvenilir işaretler etikette, analiz raporunda ve damağınızda.",
 govde="""
<p class="cevap">Kısa cevap: Sınıf adı “natürel sızma” olan, son hasattan gelen, koyu ambalajlı ve parti analizini gösterebilen yağı seçin. Kokusu taze meyveyi andırmalı, boğazda hafif yakıcılık bırakmalı.</p>
<h2>Satın almadan önce bakılacak dört işaret</h2>
<h3>Sınıf adı</h3><p>Etikette “natürel sızma zeytinyağı” yazmalı. Yalnızca “zeytinyağlı” veya zeytin resmi olan ürünler başka yağlar içerebilir. İçindekiler satırını okuyun.</p>
<h3>Hasat dönemi</h3><p>Son tüketim tarihi yağın ne zaman şişelendiğini anlatır, zeytinin ne zaman toplandığını değil. Hasat dönemini açıkça yazan üretici daha çok bilgi veriyor demektir.</p>
<h3>Ambalaj</h3><p>Işık zeytinyağının en hızlı düşmanıdır. Koyu cam ve teneke korur, şeffaf plastik korumaz.</p>
<h3>Analiz raporu</h3><p>Serbest asitlik, peroksit ve UV soğurma değerleri birlikte okunmalı. Bir satıcı yalnızca asit oranını söylüyorsa diğerlerini de isteyin. Hangi değerin ne anlattığını [[zeytinyagi-analiz-degerleri|analiz değerleri yazısında]] bulabilirsiniz.</p>
<h2>Şişeyi açınca bakılacak iki işaret</h2>
<h3>Koku</h3><p>Yağı küçük bir bardağa koyup avucunuzda ısıtın. Taze ot, yeşil domates, elma, badem gibi kokular iyi işarettir. Küf, ıslak karton, sirke veya bayat fındık kokusu kusura işaret eder.</p>
<h3>Tat</h3><p>Hafif acılık ve boğazda yakıcılık taze zeytinden gelir. Hiç tadı olmayan, ağızda yağlı bir tabaka bırakan yağ büyük ihtimalle rafine ağırlıklıdır veya tazeliğini yitirmiştir.</p>
<h2>İşe yaramayan üç test</h2>
<div class="scroll"><table><thead><tr><th>Test</th><th>Gerçekte ne gösterir</th></tr></thead><tbody>
<tr><th>Buzdolabında dondurma</th><td>Zeytin çeşidini ve yağ asidi dengesini. Saflığı göstermez.</td></tr>
<tr><th>Suya damlatma</th><td>Yağın sudan hafif olduğunu. Her yağ yüzer.</td></tr>
<tr><th>Rengine bakma</th><td>Olgunluğu ve çeşidi. Renk sonradan da verilebilir.</td></tr></tbody></table></div>
<h2>Fiyat bir işaret mi?</h2>
<p>Kısmen. Bir litre yağ için kabaca 5 kilo olgun zeytin, erken hasatta bunun iki katına yakını gerekir. Zeytinin maliyetinin altında satılan “natürel sızma” için soru sormak hakkınız. Yüksek fiyat ise tek başına kalite kanıtı değildir.</p>
""")

SAYFALAR["naturel-sizma-riviera-farki"] = dict(
 rehber=True, baslik="Natürel sızma ile riviera arasındaki fark",
 title="Natürel Sızma ve Riviera Zeytinyağı Farkı | {M}",
 desc="Natürel sızma zeytinyağı ile riviera arasındaki fark nedir? Üretim, tat, asitlik ve kullanım yeri açısından karşılaştırma ve hangi mutfak için hangisi.",
 ozet="Biri zeytinden çıktığı gibi, diğeri rafine edilip karıştırılmış.",
 lead="Natürel sızma yalnızca mekanik yöntemle elde edilir. Riviera, rafine zeytinyağına natürel zeytinyağı eklenerek hazırlanır.",
 govde="""
<p class="cevap">Kısa cevap: Zeytinin tadını istiyorsanız natürel sızma. Nötr bir tat ve daha düşük fiyat istiyorsanız riviera. İkisi de zeytinyağıdır, ama yalnızca biri rafine edilmemiştir.</p>
<h2>Yan yana</h2>
<div class="scroll"><table><thead><tr><th></th><th>Natürel sızma</th><th>Riviera</th></tr></thead><tbody>
<tr><th>Elde edilişi</th><td>Yalnızca mekanik işlem</td><td>Rafine ve natürel karışımı</td></tr>
<tr><th>En fazla asitlik</th><td>%0,8</td><td>%1,0</td></tr>
<tr><th>Tat</th><td>Meyvemsi, acı, yakıcı olabilir</td><td>Hafif, nötre yakın</td></tr>
<tr><th>En iyi olduğu yer</th><td>Çiğ kullanım, zeytinyağlılar, fırın</td><td>Zeytin tadı istenmeyen pişirme</td></tr></tbody></table></div>
<p class="kay">Asitlik sınırları: Türk Gıda Kodeksi 2017/26 sayılı Tebliğ.</p>
<h2>Rafinasyon neyi değiştirir?</h2>
<p>Asitliği yüksek veya kusurlu kokan yağ doğrudan tüketilemez. Rafinasyon bu kusurları giderir, ama yağın kendine özgü kokusunu ve tadını da büyük ölçüde alır. Riviera'ya eklenen natürel yağ bu tadın bir kısmını geri verir. Karışımdaki natürel yağ oranı markadan markaya değişir, tadı da buna göre farklılaşır.</p>
<h2>Asit oranına bakıp karıştırmayın</h2>
<p>Rafine yağın asitliği işlemle düşürüldüğü için rivieranın asit oranı bazı natürel sızmalardan düşük çıkabilir. Bu, rivierayı daha “doğal” yapmaz. Önce sınıf adına, sonra değerlere bakın. Neden böyle olduğunu [[zeytinyagi-asit-orani|asit oranı yazısında]] açıkladık.</p>
<h2>Hangisini almalıyım?</h2>
<p>Tek şişe alacaksanız natürel sızma alın: hem salatada hem tencerede işinizi görür. Çok kızartma yapan bir mutfakta riviera ekonomik bir ikinci yağ olabilir. Kızartmada sıcaklığı nasıl ayarlayacağınızı [[zeytinyagi-ile-kizartma|buradan]] okuyabilirsiniz.</p>
""")

SAYFALAR["zeytinyagi-asit-orani"] = dict(
 rehber=True, baslik="Zeytinyağında asit oranı kaç olmalı?",
 title="Zeytinyağında Asit Oranı Kaç Olmalı? | {M}",
 desc="Zeytinyağında asit oranı neyi gösterir, natürel sızmada kaç olmalı? Düşük asit neden tek başına kalite demek değil ve yanında hangi değerlere bakılmalı?",
 ozet="Natürel sızmada en fazla %0,8. Ama tek başına yetmez.",
 lead="Natürel sızmada serbest asitlik en fazla %0,8 olabilir. Yine de bu sayı tek başına yağın iyi olduğunu söylemez.",
 govde="""
<p class="cevap">Kısa cevap: Natürel sızmada üst sınır %0,8. Daha düşük değer, zeytinin sağlam ve hızlı işlendiğini düşündürür. Kaliteyi görmek için peroksit ve UV değerleriyle birlikte okuyun.</p>
<h2>Asit oranı neyi ölçer?</h2>
<p>Zeytin zedelendiğinde, yere düştüğünde ya da çuvalda beklediğinde yağın yapısı çözülür ve serbest yağ asitleri oluşur. Ölçülen şey budur. Yani asit oranı, zeytinin sıkılana kadar nasıl muamele gördüğünün izidir.</p>
<h2>Asidi tadarak anlayamazsınız</h2>
<p>Boğazı yakan yağa “asitli” denir, ama bu yaygın bir yanlış. Serbest yağ asitlerinin bu düzeyde belirgin bir tadı yoktur. Yakıcılık fenolik bileşiklerden gelir ve taze yağda daha belirgindir. Asitliği %0,2 olan bir erken hasat yağ boğazınızı pekâlâ yakabilir.</p>
<h2>Düşük asit neden yetmez?</h2>
<p>Rafine zeytinyağının asitliği en fazla %0,3'tür, çünkü asit rafinasyonda giderilir. Sayıya bakıp en düşük olanı seçen biri, farkında olmadan rafine yağı seçebilir. Asitlik ancak “natürel sızma” sınıfı içinde anlamlı bir karşılaştırmadır.</p>
<h2>Yanında hangi değerlere bakılmalı?</h2>
<div class="scroll"><table><thead><tr><th>Değer</th><th>Ne anlatır</th><th>Natürel sızma sınırı</th></tr></thead><tbody>
<tr><th>Serbest asitlik</th><td>Zeytinin sıkıma kadarki durumu</td><td class="s">≤ %0,8</td></tr>
<tr><th>Peroksit</th><td>Havayla temasın ilk izi</td><td class="s">≤ 20 meq O₂/kg</td></tr>
<tr><th>K232</th><td>Oksitlenmenin erken aşaması</td><td class="s">≤ 2,50</td></tr>
<tr><th>K270</th><td>Bayatlama veya rafine yağ izi</td><td class="s">≤ 0,22</td></tr></tbody></table></div>
<p>Mevzuat da aynı mantıkla çalışır. Etikete asitlik yazan üretici peroksit, mumsu madde ve UV değerlerini de aynı büyüklükte yazmak zorundadır. Her değerin anlamı [[zeytinyagi-analiz-degerleri|analiz değerleri yazısında]].</p>
""")

SAYFALAR["erken-hasat-zeytinyagi"] = dict(
 rehber=True, baslik="Erken hasat zeytinyağı nedir?",
 title="Erken Hasat Zeytinyağı Nedir, Neden Farklı? | {M}",
 desc="Erken hasat zeytinyağı nedir, ne zaman toplanır, neden daha pahalı ve daha yakıcıdır? Olgun hasat yağla tat, verim ve kullanım farkları.",
 ozet="Zeytin yeşilken toplanır. Yağ az, tat yoğun çıkar.",
 lead="Erken hasat yağ, zeytin henüz yeşilken ya da renk dönümünün başındayken toplanıp sıkılarak elde edilir. Az yağ verir, tadı yoğundur.",
 govde="""
<p class="cevap">Kısa cevap: Erken hasat bir sınıf değil, bir zamanlama tercihidir. Yağın sınıfını yine “natürel sızma” ifadesi belirler. Erken hasat yağ daha yeşil kokar, daha acı ve yakıcıdır, bu yüzden en çok çiğ kullanımda parlar.</p>
<h2>Ne zaman toplanır?</h2>
<p>Ege'de bölgeye, çeşide ve yıla göre değişmekle birlikte genellikle ekim ayı ve kasım başı. Takvimden çok zeytinin rengine bakılır: yeşilden mora dönmeye başladığı an sınırdır.</p>
<h2>Neden daha pahalı?</h2>
<p>Yeşil zeytinde su çok, yağ azdır. Olgun zeytinde bir litre yağa kabaca 5 kilo yeterken erken hasatta 8 ila 10 kilo gerekebilir. Zeytin dala daha sıkı tutunduğu için toplaması da daha zahmetlidir.</p>
<h2>Tat farkı</h2>
<div class="scroll"><table><thead><tr><th></th><th>Erken hasat</th><th>Olgun hasat</th></tr></thead><tbody>
<tr><th>Koku</th><td>Taze ot, yeşil elma, domates yaprağı</td><td>Olgun meyve, badem</td></tr>
<tr><th>Acılık ve yakıcılık</th><td>Belirgin</td><td>Hafif</td></tr>
<tr><th>Renk</th><td>Yeşile yakın</td><td>Altın sarısına yakın</td></tr>
<tr><th>Yakıştığı yer</th><td>Salata, meze, ızgara üstü</td><td>Zeytinyağlılar, hamur işi, fırın</td></tr></tbody></table></div>
<h2>Etikette “erken hasat” yazması yeterli mi?</h2>
<p>Zeytinyağı tebliği bu ifadeyi ayrı bir sınıf olarak tanımlamıyor. Bu yüzden hasat tarihini isteyin. “Ekim 2026'da toplandı” bilgisi, “erken hasat” kelimesinden daha çok şey söyler.</p>
""")

SAYFALAR["zeytinyagi-nasil-saklanir"] = dict(
 rehber=True, baslik="Zeytinyağı nasıl saklanır?",
 title="Zeytinyağı Nasıl Saklanır? Teneke, Cam ve Buzdolabı | {M}",
 desc="Zeytinyağı nerede ve nasıl saklanmalı? Işık, ısı ve hava etkisi, tenekeden şişeye aktarma, buzdolabı sorusu ve açılan yağın ne kadar dayandığı.",
 ozet="Üç düşmanı var: ışık, ısı ve hava.",
 lead="Zeytinyağının üç düşmanı ışık, ısı ve havadır. Koyu bir kapta, kapağı kapalı ve ocaktan uzakta tutmak çoğu sorunu çözer.",
 govde="""
<p class="cevap">Kısa cevap: Koyu cam veya tenekede, kapağı kapalı, 14 ila 18 °C civarında serin bir dolapta saklayın. Büyük tenekeyi küçük koyu şişelere bölün. Açılan şişeyi iki üç ayda bitirin.</p>
<h2>Mutfakta en iyi yer</h2>
<p>Ocağın yanı en kullanışlı ama en kötü yerdir: hem sıcak hem aydınlıktır. Kapaklı, fırına bitişik olmayan bir alt dolap idealdir. Masada duracak yağı küçük bir koyu şişede tutun ve biten kısmı tamamlamak yerine şişeyi boşaltıp yıkayarak yeniden doldurun. Eski yağın üstüne yeni yağ eklemek tazesini de bozar.</p>
<h2>5 litrelik tenekeyi nasıl kullanmalı?</h2>
<ol><li>Temiz ve tamamen kuru koyu cam şişeler hazırlayın.</li><li>Tenekeyi açtığınız gün yağı şişelere paylaştırın.</li><li>Şişeleri ağzına yakın doldurun. İçinde ne kadar az hava kalırsa o kadar iyi.</li><li>Sırası gelmeyenleri serin ve karanlık yerde bekletin.</li></ol>
<h2>Buzdolabına konur mu?</h2>
<p>Konabilir, bozulmaz. Yalnızca bulanır ve pütürlenir, oda sıcaklığında eski haline döner. Ama her gün girip çıkması kullanımı zorlaştırır. Serin bir dolap yeterlidir. Bulanmanın saflıkla ilgisi olmadığını da [[kaliteli-zeytinyagi-nasil-anlasilir|bu yazıda]] anlattık.</p>
<h2>Dipteki tortu bozuk mu demek?</h2>
<p>Hayır. Filtre edilmemiş yağda zeytin parçacıkları zamanla dibe çöker. Yine de tortu yağın tadını etkileyebilir. Üstteki berrak yağı başka bir şişeye aktarın.</p>
<h2>Bayatladığını nasıl anlarım?</h2>
<p>Kokusundan. Bayat fındık, eski boya kalemi veya mum kokusu alıyorsanız yağ oksitlenmiştir. Tadı düz ve ağır olur.</p>
""")

SAYFALAR["zeytinyagi-ile-kizartma"] = dict(
 rehber=True, baslik="Zeytinyağı ile kızartma yapılır mı?",
 title="Zeytinyağı ile Kızartma Yapılır mı? Kaç Derecede? | {M}",
 desc="Zeytinyağı kızartmaya uygun mu, dumanlanma noktası kaç derece? Doğru sıcaklık, tava tekniği ve yağın kaç kez kullanılabileceği üzerine kısa rehber.",
 ozet="Yapılır. Önemli olan yağın türünden çok sıcaklığı.",
 lead="Evet, yapılır. Kızartma sıcaklığı 180 °C civarındadır, zeytinyağının dumanlanma noktası ise bunun üstündedir.",
 govde="""
<p class="cevap">Kısa cevap: Uluslararası Zeytin Konseyi dumanlanma noktasını yaklaşık 210 °C, ideal kızartma sıcaklığını yaklaşık 180 °C olarak veriyor. Yağ duman çıkarmadan kızartıyorsanız güvenli aralıktasınız.</p>
<h2>Termometre yoksa</h2>
<p>Yağa küçük bir ekmek parçası atın. Hemen kabarcıklanıp yaklaşık yarım dakikada altın rengini alıyorsa yağ hazırdır. Birkaç saniyede kararıyorsa ocağı kısın. Yağ duman çıkarıyorsa sıcaklık fazladır: ocağı kapatın, tavayı oynatmadan soğumasını bekleyin.</p>
<h2>Temiz kızartmanın dört kuralı</h2>
<ul><li><b>Malzeme kuru olsun.</b> Su hem sıçratır hem yağı yorar.</li><li><b>Tavayı doldurmayın.</b> Soğuk malzeme sıcaklığı düşürür, yiyecek yağ çeker.</li><li><b>Kırıntıyı süzün.</b> Dipte yanan parçalar yağı bozar.</li><li><b>Tavanın başından ayrılmayın.</b> Alev alan yağa asla su dökmeyin. Ocağı kapatıp kapağını örtün.</li></ul>
<h2>Kızartma yağı kaç kez kullanılır?</h2>
<p>Kesin bir sayı yok. Koyulaşan, köpüren, ağır kokan veya eskisinden erken duman çıkaran yağı atın. Lavaboya dökmeyin; ağzı kapalı bir şişede biriktirip belediyenizin bitkisel atık yağ toplama noktasına verin.</p>
<h2>İyi yağı kızartmada harcamaya değer mi?</h2>
<p>Bu bir bütçe sorusu. Karakterli bir [[erken-hasat-zeytinyagi|erken hasat]] yağın kokusu yüksek ısıda büyük ölçüde uçar. Onu salataya ayırıp kızartmada olgun hasat bir natürel sızma veya [[naturel-sizma-riviera-farki|riviera]] kullanmak mantıklıdır.</p>
""")

SAYFALAR["edremit-zeytinyagi"] = dict(
 menu="Edremit", baslik="Edremit zeytinyağı neden farklı?",
 title="Edremit Zeytinyağı: Özellikleri ve Farkı | {M}",
 desc="Edremit zeytinyağı nasıl olur? Ayvalık çeşidi zeytin, Kaz Dağları ve Körfez rüzgârı, su gibi akışkan yapı, hasat dönemi ve coğrafi işaret bilgileri.",
 lead="Kaz Dağları ile Edremit Körfezi arasında yetişen Ayvalık çeşidi zeytin, açık kıvamlı ve dengeli bir yağ verir. Yörenin en bilinen özelliği “su gibi” akışkanlığıdır.",
 govde="""
<p class="cevap">Kısa cevap: Edremit yağı akışkandır, damakta ağır bir tabaka bırakmaz. Meyvemsi kokuludur, acılığı ve yakıcılığı orta düzeyi geçmez. Bunu Ayvalık çeşidi zeytine ve dağla deniz arasındaki iklime borçludur.</p>
<h2>Dağ kuzeyi kapatır, Körfez nem taşır</h2>
<p>Yörenin kuzeyinde Kaz Dağları, güneyinde Madra Dağı var. Bu iki kütle zeytinlikleri sert rüzgârlardan korur. Körfez'den gelen nemli rüzgâr ise ağaçların kurak yılları atlatmasına yardım eder.</p>
<h2>Zeytini: Ayvalık çeşidi</h2>
<p>Yörede yaygın olan zeytin Ayvalık çeşididir; Edremit yağlık adıyla da bilinir. Yağ için yetiştirilir. Yağının kokusunda yeşil badem, elma, çimen, çiçek ve domates gibi notalar aranır.</p>
<h2>Tescil belgesinde Edremit zeytinyağı</h2>
<p>“Edremit Zeytinyağı”, 273 numarayla menşe adı olarak tescilli bir coğrafi işarettir. Belgede yağın nasıl olması gerektiği tarif edilir:</p>
<div class="scroll"><table><thead><tr><th>Özellik</th><th>Belgedeki tarif</th></tr></thead><tbody>
<tr><th>Akışkanlık</th><td>Hafif, su gibi akan yapı</td></tr>
<tr><th>Acılık</th><td>Düşük veya orta</td></tr>
<tr><th>Yakıcılık</th><td>Orta</td></tr>
<tr><th>Hasat</th><td>Ekim ortasından şubat sonuna kadar</td></tr>
<tr><th>Sıkıma kadar bekleme</th><td>En fazla 10 saat</td></tr>
<tr><th>Hamur sıcaklığı</th><td>27 °C'yi geçmemesi önerilir</td></tr></tbody></table></div>
<p class="kay">Kaynak: Türk Patent ve Marka Kurumu, Edremit Zeytinyağı coğrafi işaret tescil belgesi, No 273.</p>
<h2>“Edremit'ten” ile “Edremit Zeytinyağı” aynı şey mi?</h2>
<p>Tam olarak değil. “Edremit Zeytinyağı” korunan bir addır ve ürün denetimden geçtiğinde ambalajında coğrafi işaret amblemi bulunur. Alacağınız yağda bu tescili arıyorsanız ambalajdaki ambleme bakın.</p>
<h2>Mutfakta nerede kullanılır?</h2>
<p>Dengeli yapısı sayesinde hem çiğ hem pişmiş yemeğe uyar. [[erken-hasat-zeytinyagi|Erken hasat]] olanı kahvaltıya, salataya ve soğuk mezeye; olgun hasat olanı tencere yemeğine yakışır.</p>
""")

SAYFALAR["zeytinyagi-analiz-degerleri"] = dict(
 rehber=True, baslik="Zeytinyağı analiz raporu nasıl okunur?",
 title="Zeytinyağı Analiz Değerleri Nasıl Okunur? | {M}",
 desc="Zeytinyağı analiz raporundaki serbest asitlik, peroksit, mumsu madde, K232 ve K270 ne anlatır, natürel sızma sınırları kaçtır? Kısa okuma rehberi.",
 ozet="Beş değer, beş sınır. Raporda neye bakacağınızı bilin.",
 lead="Analiz raporundaki beş değer, zeytinin nasıl işlendiğini ve yağın ne kadar taze olduğunu gösterir. Hepsini birlikte okumak gerekir.",
 govde="""
<p class="cevap">Kısa cevap: Natürel sızmada serbest asitlik en fazla %0,8, peroksit en fazla 20, K232 en fazla 2,50 ve K270 en fazla 0,22 olmalı. Değerler sınırdan ne kadar uzaksa o kadar iyi.</p>
<h2>Beş değer ve sınırları</h2>
<div class="scroll"><table><thead><tr><th>Değer</th><th>Ne anlatır</th><th>Natürel sızma sınırı</th></tr></thead><tbody>
<tr><th>Serbest asitlik</th><td>Zeytinin sıkıma kadar ne kadar zedelendiği</td><td class="s">≤ %0,8</td></tr>
<tr><th>Peroksit</th><td>Havayla temasın ilk izi</td><td class="s">≤ 20 meq O₂/kg</td></tr>
<tr><th>Mumsu madde</th><td>Pirina yağı karışımı şüphesi</td><td class="s">≤ 150 mg/kg</td></tr>
<tr><th>K232</th><td>Oksitlenmenin erken aşaması</td><td class="s">≤ 2,50</td></tr>
<tr><th>K270</th><td>İleri bayatlama veya rafine yağ izi</td><td class="s">≤ 0,22</td></tr></tbody></table></div>
<p class="kay">Kaynak: Türk Gıda Kodeksi Zeytinyağı ve Pirina Yağı Tebliği.</p>
<h2>Raporda önce neye bakmalı?</h2>
<ol><li><b>Numune adı ve tarihi.</b> Rapor elinizdeki yağa ve bu sezona mı ait?</li><li><b>Laboratuvar.</b> Akredite olup olmadığı raporun üstünde yazar.</li><li><b>Beş değer.</b> Yalnızca asitlik yazıyorsa rapor eksiktir.</li><li><b>Duyusal analiz.</b> Natürel sızmada tadım panelinin kusur bulmaması gerekir.</li></ol>
<h2>Asitlik neden tek başına yetmez?</h2>
<p>Rafine yağın asitliği de düşüktür. Bu yüzden etiketleme kuralı, asitlik yazan üreticiden diğer değerleri de aynı boyutta yazmasını ister. Ayrıntısı [[zeytinyagi-asit-orani|asit oranı yazısında]].</p>
<h2>Değerler zamanla değişir mi?</h2>
<p>Evet. Rapor, numunenin alındığı günü gösterir. Işıkta ve sıcakta bekleyen yağın peroksidi ve K değerleri yükselir. Bu yüzden [[zeytinyagi-nasil-saklanir|saklama koşulları]] analiz kadar önemlidir.</p>
""")
