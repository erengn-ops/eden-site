# Eden Floral Art - SEO Rehberi

Son güncelleme: 12 Ekim 2026 (seo-deep dalı). Alan adı: https://edenfloralart.com (GitHub Pages).

## 1. Anahtar kelime haritası

Not: Arama hacmi verisi (Search Console / Google Ads Keyword Planner) elde yok; aşağıdaki seçimler ürün-niyet eşleşmesine göre yapıldı. Hacimleri Search Console "Performans" raporu dolunca doğrulayın.

| Sayfa | Birincil anahtar kelime | İkincil / uzun kuyruk | Not |
|---|---|---|---|
| `/` | dev çiçek | dev çiçek kiralama, dev kağıt çiçek, el yapımı dev çiçek, tül krapon organze çiçek, çiçek lambader, Eden Floral Art | Marka + kategori sayfası; alt sayfalara iç link |
| `/dogum-odasi-susu/` | doğum odası süsü | dev çiçek kiralama (metinde), hastane odası süsleme, hastane kapı süsü, bebek karşılama süsü, doğum odası kapı süsü, dev çiçek aranjmanı | Rekabet: hazır kapı süsü ürün sayfaları; fark: dev, el yapımı |
| `/nisan-susleme/` | nişan süsleme | dev çiçek kiralama, nişan süsü, söz süsleme, kına süsü, düğün çiçek dekoru, flower backdrop, çiçek fon, gelin-damat yolu çiçek, takı töreni arka fon | |
| `/vitrin-tasarimi/` | vitrin süsleme | dev çiçek kiralama, vitrin çiçek dekoru, mağaza vitrin tasarımı, vitrin dekorasyonu, mağaza köşe dekoru, ışıklı çiçek vitrin | B2B / mağaza sahibi niyeti |
| `/organizasyon/` | organizasyon çiçek dekoru | dev çiçek kiralama, organizasyon firmalarına dev çiçek, flower backdrop organizasyon, etkinlik çiçek dekoru, konsepte özel çiçek tasarımı | B2B |
| `/sosyal-medya/` | (ana dal sayfası, diğer ajan ekliyor) | Eden Floral Art Instagram, @eden.floralart | Sitemap'e eklendi; sayfa ana dalda yayınlanınca title/description/canonical/JSON-LD eklenmeli |
| `/lambader/` | dev çiçek lambader | organze lambader, çiçek masa lambası, çiçek lambader, krapon çiçek lambader | 1 Kasım 2026'da açıldı; satış yolu `/magaza/` (Shopier), özel renk DM. Fiyat sayfada yazılmaz (mağaza sayfasındaki güncel liste) |

Satış ve kiralama ikisi de mevcut (sahibi onayladı, 12 Ekim 2026): "dev çiçek kiralama" ana sayfa, nişan, vitrin ve organizasyon sayfalarında "Kiralama veya satın alma" bölümü/SSS ile geçer; nişan, vitrin ve organizasyon meta description'larına da sığdığı yerde eklendi.

Kelime kullanım ilkesi: birincil kelime title, H1, meta description ve ilk paragrafta; ikincil kelimeler H2/H3 ve metin içinde doğal biçimde. Başlık/metin şişirilmedi.

## 2. Sayfa sayfa yapılan değişiklikler

- Her sayfada benzersiz `<title>` (en çok 60 karakter) ve meta description (140-160 karakter); `og:*` ve `twitter:*` aynı metne eşitlendi.
- Tek H1, birincil kelimeyle. Landing sayfalarına H2/H3'lü, 250-350 kelimelik bilgi bölümü eklendi (nedir, malzeme, boyut, sipariş adımları, iç linkler). Ana sayfaya "Dev çiçek nedir, nerelerde kullanılır?" bölümü eklendi.
- Canonical, `hreflang="tr"` + `x-default`, `og:locale tr_TR`, `<html lang="tr">`, `robots` meta (max-image-preview:large).
- Landing sayfalarında görünür breadcrumb (Ana sayfa / Sayfa) + BreadcrumbList.
- Yapısal veri (JSON-LD, `@graph`): Florist (alan adı: `/#business`, adres/telefon yok, `areaServed` Türkiye/TR, `sameAs` Instagram + Shopier), WebSite, WebPage, ImageObject (hero görseli), BreadcrumbList ve Service (landing sayfalar), FAQPage (sayfadaki gerçek SSS'den üretilir; ana sayfa dahil). `aggregateRating` / `review` yok.
- Performans: hero görseli `preload` + `fetchpriority="high"` (lazy değil), Google Fonts CSS bloklamadan yüklenir (`preload` + `media=print` takası, `noscript` yedekli), `preconnect` var; JS `defer`; görsellerde `width/height` var.
- `site.webmanifest` + `theme-color` eklendi. `robots.txt` ve `sitemap.xml` (lastmod'lu, `/sosyal-medya/` dahil) güncellendi.
- Alt metinler birkaç yerde anahtar kelime farkındalıklı ama doldurmadan güncellendi; görsel dosya adları değişmedi.

## 3. Sahibinin onaylaması gereken noktalar (HTML'de `TODO` yorumu)

Onaylananlar (12 Ekim 2026): sipariş zamanı (genellikle 2–3 hafta önce), üretim süresi (işe/tasarıma göre 1–3 hafta), kargo (yalnız kargo süresi: Türkiye geneli en fazla 3–4 gün, üretim buna dahil değil; ücret paket boyutuna göre), boyut (tasarıma göre değişir, kişiye/mekâna özel), satış ve kiralama (ikisi de), organizasyon firmaları için kiralama veya satın alma, BIRELIN / @ginzadesignjewelry / @zumicoevent adlarının anılma izni.

Hâlâ açık:

- Yerinde kurulum yapılan şehirler.
- Bakım/saklama önerisi ve tekrar kullanım ("solmaz, tozdan ve nemden uzak saklayın" gibi genel öneriler yazıldı; onaylayın).
- Organizasyon firmalarına toptan/düzenli sipariş koşulları (kiralama veya satın alma modeliyle çalışıldığı onaylandı).
- Vitrin sezonluk yenileme / şehir dışı montaj.
- Adres/telefon eklenirse JSON-LD `address` / `telephone` alanları eklenmeli (şimdilik yok).

## 4. Google Search Console ve Bing Webmaster Tools (HTML etiketi yöntemi)

Doğrulama etiketi henüz eklenmedi (yer tutucu yok). Adımlar:

**Google Search Console**
1. https://search.google.com/search-console adresine girin, "Mülk ekle" → **URL öneki** seçeneğine `https://edenfloralart.com/` yazın (Alan adı seçeneği DNS kaydı ister; HTML etiketi yalnız URL öneki ile çıkar).
2. Doğrulama yöntemi olarak **HTML etiketi**ni seçin. Verilen `<meta name="google-site-verification" content="...">` değerini bize iletin; ana sayfanın (`index.html`) `<head>` kısmına eklenir.
3. Siteyi yayınlayın (push), sonra Search Console'da **Doğrula**'ya basın.
4. Sol menü **Site Haritaları** → `sitemap.xml` yazıp **Gönder**.
5. **URL Denetimi**'nde dört landing sayfasını ve ana sayfayı tek tek denetleyip "Dizine eklenmesini iste" deyin.

**Bing Webmaster Tools**
1. https://www.bing.com/webmasters → Search Console'dan içe aktarma varsa en kolayı odur; yoksa "Siteyi ekle" → `https://edenfloralart.com/`.
2. Doğrulamada **HTML Meta Tag** yöntemini seçin; `<meta name="msvalidate.01" content="...">` değerini bize iletin, aynı `<head>`'e eklenir.
3. Yayından sonra **Doğrula**, ardından **Site Haritaları** → `https://edenfloralart.com/sitemap.xml` gönderin.

Sonrasında izlenecekler: Kapsam (Dizine eklenen sayfa sayısı), Performans (sorgular: "doğum odası süsü", "nişan süsleme" vb. ve konum), Geliştirmeler (Breadcrumb, SSS), Core Web Vitals (birkaç hafta veri sonra).

Yapısal veriyi doğrulamak için: https://search.google.com/test/rich-results ve https://validator.schema.org (her landing URL'sini yayından sonra deneyin).

## 5. Google İşletme Profili (Google Business Profile)

Henüz oluşturulmadı; öneriler:

- İşletme türü: hizmet alanı işletmesi (service-area business). Adres ve müşteri ziyareti yoksa **adresi gizleyin**; "Müşterilere adresimde hizmet vermiyorum" seçeneğini işaretleyin. Sahibi adres göstermek isterse atölye adresi ayrı karar (sitede harita bağlantısı zaten footer'da).
- Hizmet alanı: Türkiye geneli kargo olsa da GBP hizmet alanı en çok 20 bölge/şehirle sınırlıdır; fiilen yerinde hizmet verilen şehirleri seçin (TODO sahibi).
- Ana kategori için "Çiçekçi" mi yoksa "Etkinlik dekorasyon / parti malzemeleri" mi daha uygun, Google'ın kategori listesinden seçin; ek kategorilere dev çiçek, vitrin dekoru gibi karşılıkları ekleyin. Adı değiştirmeyin: tam olarak "Eden Floral Art".
- Web sitesi: `https://edenfloralart.com/`; ek bağlantılar: Instagram ve Shopier. Telefon yoksa boş bırakılabilir; mesajlaşma/Instagram bağlantısını açıklamada belirtin.
- Hizmetler bölümüne dört landing sayfasının adlarını (doğum odası süsü, nişan süsleme, vitrin süsleme, organizasyon) ekleyin; fiyat yazmayın ya da "DM'den teklif" notu düşün.
- Fotoğraflar: sitedeki gerçek iş fotoğrafları. Sahte yorum yok; gerçek müşterilerden yorum isteyin.
- Doğrulama (video / posta kodu vb.) Google'ın istediği yöntemle sahibi tarafından yapılır.

## 6. Sonraki adımlar (öneri)

- ~~Lambader için ayrı landing sayfası~~ yapıldı (bkz. bölüm 8).
- Sitedeki görsel kalitesi eski olan dosyalar (README'de listeli) yenilendiğinde LCP ve görsel arama için kazanç.
- Search Console verisi gelince title/description'ları tıklama oranına göre ayarlayın.
- İç link: ana sayfa hizmet kartları ve landing sayfaların "Diğer hizmetler" bağlantıları zaten karşılıklı; `/sosyal-medya/` sayfası yayında olunca ona da link verin.

## 7. seo-deep dalı: ikinci tur (12 Ekim 2026)

Denetim sonucu: tüm sayfalarda tek H1, başlık hiyerarşisi, canonical, hreflang tr + x-default, OG/Twitter, JSON-LD (hepsi JSON olarak ayrıştırılıyor) ve görsel alt/width/height zaten doğruydu; FAQPage metinleri görünür SSS ile birebir eşleşiyor (betikle doğrulandı). 404 `noindex`, robots/sitemap sağlam.

Yapılanlar:

- **Dört hizmet sayfası + ana sayfa**: ek içerik bölümleri (kapı süsü / bebek karşılama süsü ayrımı, seçim kriterleri, zaman çizelgesi, bakım, İstanbul-İzmir kurulum ve Türkiye geneli kargo; nişanda "dev kağıt çiçek arka fon" malzeme farkı; vitrinde güneş alan vitrin ve kiralama; organizasyonda satış/kiralama ve takvim). Her sayfaya 4-5 yeni SSS (ana sayfaya 2) eklendi; görünür SSS ve FAQPage JSON-LD birlikte güncellendi.
- **Yerel SEO / JSON-LD**: Florist düğümü artık `["Florist","LocalBusiness"]`, `areaServed` İstanbul + İzmir (City) + Türkiye (Country), `founder` Elif ve Seren (yalnız ad), `hasOfferCatalog` (dört hizmet sayfası). Service düğümlerinde aynı `areaServed`. Adres, telefon, puan yok.
- **Rehber**: `/rehber/` (CollectionPage + ItemList), `/rehber/dogum-odasi-susu-nasil-secilir/` ve `/rehber/dev-kagit-cicek-bakimi/` (Article + BreadcrumbList, yalnız onaylı bilgiler). Hizmet sayfalarından, ana sayfadan ve tüm footer'lardan bağlantı; üst menüde yalnız rehber sayfalarında "Rehber" var. Sitemap'e üç URL eklendi. Yeni CSS `.guide-*`, `.prose-fig` (assets/style.css sonu).
- **/sosyal-medya/**: description 177 → 131 karakter; JSON-LD `@graph` (WebPage + BreadcrumbList + WebSite + Florist) ve areaServed.
- **Performans**: ilk ekranda olmayan büyük görseller 1500px yerine 1000 sürümüne alındı (ana sayfa BIRELIN referans, vitrin SPRING, nişan sarı çiçekler); hero preload/fetchpriority, font `display=swap` + bloklamayan yükleme, `defer` JS zaten vardı. Yeni rehber sayfaları gsap/lenis yüklemez (hafif).
- Dokunulmayanlar: `data/instagram.json`, `images/ig/`.

Emin olunmayan / sahibinin kontrol etmesi gerekenler:

- Kiralama koşulları (süre, iade, depozito) sitede hiçbir yerde yazılmadı; "koşulları sipariş sırasında birlikte netleştiririz" denildi.
- "Hastane kuralları için hastaneye sorun" tavsiyesi genel öneri; doğrulayın.
- Rehberlerdeki "bezi sıkıp yüzeye dokunun" gibi küçük bakım ipuçları genel mantıktır; sahibi onaylamalı.
- Rehber yazarı Organization (Eden Floral Art) olarak işaretli; kişi adı yok.

### Sahibinin kendisi yapacakları (site dışı)

1. **Google İşletme Profili** oluşturun (bkz. bölüm 5): hizmet alanı işletmesi, adres gizli, hizmet bölgeleri İstanbul ve İzmir, web sitesi `https://edenfloralart.com/`.
2. **Search Console**: mülkü doğrulayın, `https://edenfloralart.com/sitemap.xml` gönderin, yeni URL'leri (/rehber/ dahil) "Dizine eklenmesini iste" ile denetleyin; Bing Webmaster'a içe aktarın.
3. **Backlink**: BIRELIN ve @zumicoevent'ten kendi sitelerinde / Instagram biyografilerinde Eden Floral Art'a bağlantı isteyin (marka adı + `https://edenfloralart.com/`); ginza için de aynı izin alınıp sorulabilir.
4. **Google yorumu**: memnun müşterilerden İşletme Profili'nde gerçek yorum isteyin (sahte/teşvikli yorum yok).
5. **Instagram biyografi bağlantısı**: `https://edenfloralart.com/` (isterseniz `?utm_source=instagram`); vurgulanan gönderilere ilgili sayfa bağlantısı ekleyin.
6. Yayından 2-4 hafta sonra Search Console Performans raporuna bakıp title/description'ları tıklama oranına göre ayarlayın.

- **Kiralama kuralı (12 Eki 2026):** Kiralama yalnız İstanbul ve İzmir'de; diğer şehirlere yalnız satın alma + kargo (3–4 gün). Tüm kiralama metinleri, meta açıklamaları ve FAQ/JSON-LD buna göre nitelendi; "dev çiçek kiralama" anahtar kelimesi "İstanbul ve İzmir'de dev çiçek kiralama" olarak korundu. Yeni kiralama cümlesi eklerken bu kuralı belirtin.

## 8. `/lambader/` sayfası (1 Kasım 2026)

- Title: "Dev Çiçek Lambader, Organze Lambader | Eden Floral Art" (54 kr); description 157 kr; tek H1 "Dev çiçek lambader, elde yapılır, ışıkla açar."
- Yapı vitrin sayfasıyla aynı: hero + 4 fayda + ~270 kelimelik bilgi bölümü (nedir, malzeme, boyut, sipariş, satın alma/kiralama) + 8 görselli örnek ızgarası (Shopier ilan fotoğrafları, başlıklar ilan bağlantılı) + 10 SSS + kapanış. JSON-LD: `@graph` (Florist, WebSite, WebPage, ImageObject, BreadcrumbList, Service) + FAQPage; fiyat, puan, yorum yok. Florist `hasOfferCatalog`'a lambader eklendi (landing sayfalarının hepsinde).
- Boyut/malzeme bilgileri sahibinin kendi Shopier ilanlarından (`data/shopier.json`): tek gövdeli Polin/Freya/Sun toplam boy 1,60–1,70 m, çiçek çapı 55 cm, esnek boru gövde + demir ayaklık, krepe kağıt; ikili Freya organze + krapon, 170/160 cm; masa lambaları EVA foam, 17–34 cm çap, 26–30 cm yükseklik.
- İç linkler: ana sayfa (hizmet kartı + "Hangi anlar için?" listesi), tüm sayfaların footer'ı, mağaza girişi, vitrin sayfası (ışıklı organze bölümü), bakım rehberi.
- Sahibi yanıtladı (1 Kasım 2026): lambader kiralanmıyor, yalnız satılıyor; esnek gövde + demir ayaklık ikili organze modellerde de geçerli; klasik duy, kablo 2 m, ışık rengi müşterinin seçimi; kargo 4 iş günü; Shopier görsellerinin çözünürlüğü yeterli.

## 9. GEO turu (8 Kasım 2026)

- `/llms.txt` eklendi (işletme özeti, temel bilgiler, sayfa listesi; yalnız sitede zaten yazan bilgiler). Yeni sayfa eklenince güncelleyin.
- Ana sayfa girişine görünür "Eden Floral Art nedir?" alıntılanabilir paragraf; SSS'ye "Eden Floral Art ne yapar?" ve "Dev kağıt çiçek nerede yapılır, nereden sipariş verilir?" (görünür SSS + FAQPage JSON-LD birlikte).
- `robots.txt`: OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User, Claude-SearchBot, Claude-User, Applebot açıkça izinli.
- Rehber sayfalarında görünür "Son güncelleme" + `dateModified`. Fiyat sayfada olmadığı için "fiyatı" sorusuna ayrı sayfa açılmadı (SSS: fiyatlar boyuta/adede göre DM'den).

## 10. GEO + SEO ikinci tur (8 Kasım 2026)

- Google otomatik tamamlama (tr) kontrolü: "dev kağıt çiçek yapımı", "krapon kağıt çiçek yapımı", "dev çiçek kiralama", "doğum odası süsleme izmir" öneriliyor; "nişan süsleme kağıt çiçek", "kağıt çiçek kiralama" için öneri yok. Boşluklara göre dört sayfa eklendi (yalnız sitede/SEO.md'de yazan bilgilerle, fiyatsız):
  - `/rehber/dev-kagit-cicek-nedir/` (nedir, malzeme, atölyede yapılış; "kendin yap tarifi değildir" notu)
  - `/rehber/kagit-cicek-mi-kumas-cicek-mi/` (krapon/tül/organze, güneş farkı)
  - `/rehber/dev-cicek-kiralama-mi-satin-alma-mi/` (kiralama yalnız İstanbul ve İzmir; lambader kiralanmaz)
  - `/atolye/` (E-E-A-T: Elif ve Seren, dört adımlı sipariş, örnek işler; HowTo + AboutPage)
- Her sayfada: cevap-önce lead, görünür SSS + FAQPage (aynı veriden üretilir), BreadcrumbList + görünür breadcrumb, ImageObject, Florist düğümü (ana sayfayla aynı), Article (rehberler), "İlgili sayfalar" ve "Hizmetlerimiz" bağlantıları.
- İç link: beş hizmet sayfasının altına "İlgili rehberler" bloğu, iki eski rehbere ilgili liste, rehber dizini + ItemList, ana sayfa metni, tüm footer'lara "Atölye". Sitemap (lastmod güncellendi) ve llms.txt yeni sayfalarla güncellendi.
- Denetim betiği (scratchpad): JSON-LD ayrışıyor, tek H1, canonical, sitemap, SSS görünür = JSON-LD, görsel alt/width/height, kırık/yetim link. Önceden var olan küçük uyarılar: isler title 66 kr, nisan/organizasyon description 168-170 kr.
- Görsel SEO: mevcut sayfalarda alt/width/height/lazy zaten tamamdı; WebP kullanılıyor, yeni araç eklenmedi.

## 11. Tarih dürüstlüğü (8 Kasım 2026)

- Kural: `dateModified`, görünür "Son güncelleme", `article:modified_time` ve sitemap `lastmod` yalnız o sayfanın metin/veri içeriği gerçekten değiştiğinde güncellenir; footer/menü bağlantısı, "İlgili rehberler" listesi, CSS sürüm numarası ve JSON-LD katalog eklemesi tarih güncellemesi sayılmaz. `datePublished` değişmez.
- Düzeltilen: iki eski rehberin tarihi yalnız tarih alanı değiştirilerek 8 Kasım'a çekilmişti; geri alındı (doğum odası seçim rehberi 12 Ekim, bakım rehberi 1 Kasım: lambader cümlesi). Sitemap: doğum odası 20 Ekim, nişan ve organizasyon 12 Ekim, vitrin ve lambader 1 Kasım, sosyal medya 30 Ekim (Instagram verisi), ana sayfa ve rehber dizini ile dört yeni sayfa 8 Kasım.
- Kumaş/kağıt ve kiralama/satın alma rehberlerine karşılaştırma tablosu eklendi (içerik aynı, biçim tablo).

## 12. Kanca turu (26 Kasım 2026)

Search Console (90 gün, 26 Kas): 515 gösterim, 34 tık, ort. 7,3. Sayfa: doğum odası 13 tık/186 gösterim (6,4), ana sayfa 9/71 (8,8), organizasyon 7/106 (6,8), nişan 4/77 (6,9), vitrin 0/42 (8,3), dev kağıt çiçek nedir 0/18 (13,2), bakım 0/12 (5,0). Sorgu: "vitrin süsleme" 24, "çiçekçi vitrin dekorasyonu" 9,3, "dev çiçek organizasyon" 4,9, "çiçekli arka fon nişan" 9, "kağıt çiçeği bakımı" 1,0.

Rakip SERP gözlemi: bu sorgularda ilk sayfa çoğunlukla ürün listeleri (Çiçeksepeti, Koçtaş, Trendyol), Armut ilanları ve şablon siteleri; "çiçekli arka fon nişan" tarafında 100x70 cm baskı branda fonlar. Bilgi veren, gerçek iş görselli hizmet sayfası az. Boşluk buna göre dolduruldu.

İlke: her niyet kümesi tek sayfada (yeni URL açılmadı, reklam açılış URL'leri aynı). Başlık, açıklama, H1 ve ilk iki cümle okuyanın derdini tanır, sonra çözüm ve net bilgi gelir. Kanca başlıklarında marka eki 60 karakteri aşıyorsa kaldırıldı (Google site adını ayrıca gösterir).

- `/vitrin-tasarimi/` (vitrin süsleme, vitrin dekorasyonu, çiçekçi vitrin dekorasyonu): yeni "Vitrininiz neden fark edilmiyor olabilir?" bölümü, sezona göre vitrin fikirleri (yılbaşı, Sevgililer Günü, bahar, Anneler Günü, yaz, açılış) ve önerilen sipariş zamanı tablosu (2–3 hafta önerisi + 1–3 hafta üretim + 3–4 gün kargodan hesaplandı), çiçekçi vitrini bölümü, çalışılan mağazalar listesi (isler sayfasında zaten yayımlı adlar), galeriye isler'deki 6 gerçek vitrin görseli, 4 yeni SSS.
- `/nisan-susleme/` (çiçekli arka fon nişan): baskı (branda) fon ile dev çiçek fon karşılaştırma tablosu, renk seçimi bölümü, 3 yeni SSS.
- `/organizasyon/` (dev çiçek organizasyon): "Dev çiçek organizasyonda nerelerde kullanılır?" bölümü (yalnız yapılmış işlerden), 1 yeni SSS; açıklama 180 → 155 karakter.
- Ana sayfa, lambader, doğum odası (yalnız giriş), işlerimiz (başlık 66 → 65), atölye, rehber dizini ve üç rehber: kanca girişleri ve açıklamalar. Bakım rehberinin başlığı (1. sırada) korunmuştur.
- İç bağlantı metinleri "vitrin süsleme", "çiçekli arka fon", "dev çiçek organizasyon" yönünde güncellendi. Sitemap lastmod yalnız içeriği değişen sayfalarda 26 Kasım; rehberlerde dateModified ve görünür tarih aynı.

2–4 hafta sonra bakılacaklar: "vitrin süsleme" sırası (hedef ilk 10, sonra ilk 5), vitrin sayfasının gösterimi; "çiçekli arka fon nişan" ve "dev kağıt çiçek" sırası; organizasyon ve ana sayfada TO (yeni açıklamalar); bakım rehberi 1. sırada kalıyor mu.

## 9. `/izmir/` sayfası (29 Kasım 2026)

- Neden: Google'da "izmir dev krapon çiçek" aramasında İzmir'e ayrılmış sayfamız yoktu; sonuçları başlığında/açıklamasında "İzmir" geçen atölye Instagram gönderileri ve İşletme Profili olan yerel işletmeler (yerel paket) dolduruyordu. Site genelinde "İzmir" kurulum/kiralama cümlelerinde geçiyor ama hiçbir title/H1'de yoktu.
- Title: "İzmir Dev Çiçek ve Doğum Odası Süsü | Eden Floral Art" (53 kr); description 147 kr; H1 "İzmir'de dev çiçek, krapon, tül ve organzeden."
- İçerik yalnız sitede zaten onaylı bilgilerle: İzmir'de kiralama ve yerinde kurulum ("genellikle"), süreler, malzemeler. Uydurma İzmir işi, semt, hastane adı yok. Bölümler: doğum odası, nişan/kına, vitrin, organizasyon, krapon vs tül/organze, kiralama vs satın alma, sipariş adımları, 8 SSS (görünür SSS ile FAQPage birebir).
- JSON-LD: Florist + WebSite + WebPage + ImageObject + BreadcrumbList + Service (`areaServed` İzmir) + FAQPage.
- İç link: tüm sayfaların footer'ına "İzmir"; ana sayfadaki "İstanbul, İzmir ve Türkiye geneli" paragrafından link. Sitemap ve llms.txt'ye eklendi.
- Sonraki: Search Console'da `/izmir/` için "Dizine eklenmesini iste"; İşletme Profili (bölüm 5) yerel paket için şart; İzmir işleri olunca sayfaya gerçek İzmir örnekleri eklenmeli.

## 13. 4 Aralık 2026 turu (SEO + GEO)

Denetim (betikle, tüm sayfalar): tek H1, canonical, OG/Twitter görseli, JSON-LD ayrışması, görsel alt/width/height, kırık iç bağlantı, hreflang karşılıklılığı, görünür SSS = FAQPage. Hepsi temizdi; önceden var olan küçük uyarılar: ana sayfa description 161 kr, doğum odası seçim rehberi 162 kr; ana sayfada iki parallax görselinde `loading` yok (ilk ekrana yakın, bilerek bırakıldı); en büyük görsel 272 KB (WebP). Florist/LocalBusiness düğümü zaten her sayfadaydı (`@graph` içinde `["Florist","LocalBusiness"]`, adres/telefon/puan yok, `hasMap` atölye harita bağlantısı).

Yapılanlar:

- **robots.txt**: arama botları (Googlebot, Bingbot, Applebot), yapay zekâ arama/asistan botları (OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User, Claude-SearchBot, Claude-User, DuckAssistBot) ve eğitim botları (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Meta-ExternalAgent) açıkça izinli.
- **llms-full.txt** (yeni): sitemap'teki her sayfanın `<main>` metni (menü, `aria-hidden` süsleme ve betikler hariç). Üretici `scripts/llms_full.py`; sayfa eklenince ya da metin değişince yeniden çalıştırın. `llms.txt` yeni sayfalar, İngilizce bölüm, hazır model fiyat aralığı ve llms-full bağlantısıyla güncellendi.
- **Beş hizmet sayfası** (doğum odası, nişan, vitrin, organizasyon, lambader): hero'nun hemen altına soru başlıklı, 2–3 cümlelik "kim yapıyor, ne kadar sürüyor, nasıl sipariş verilir" cevabı ve "Fiyat neye göre değişir?" paragrafı. 26 Kasım kanca girişleri yeniden yazılmadı, yalnız blok eklendi. Lambaderde fiyat yine sayfaya yazılmadı (mağaza + fiyat rehberine bağlantı).
- **Yeni sayfalar**:
  - `/istanbul/`: İzmir sayfasının eşi ama kendi içeriğiyle (BIRELIN Couture Nişantaşı vitrini gerçek İstanbul işi; kiralama müsaitliğinin İstanbul/İzmir dönemlerine göre değiştiği Instagram gönderisine dayanıyor). Service `areaServed` İstanbul + FAQPage.
  - `/rehber/dev-cicek-fiyatlari/`: fiyatı belirleyen beş şey, hazır modellerin **4 Aralık 2026'da Shopier'den canlı okunan** fiyat tablosu, özel sipariş için fiyat almak üzere yazılacaklar, kiralama fiyatının sitede olmadığı. Article + FAQPage.
  - İngilizce küme: `/en/`, `/en/hospital-room-flowers/` (↔ doğum odası), `/en/flower-backdrop/` (↔ nişan), `/en/window-display/` (↔ vitrin). Yalnız Türkçe sayfalardaki onaylı bilgiler çevrildi; İngilizce DM ile cevap verileceği ve yurt dışı kargo YAZILMADI. hreflang `tr`/`en` karşılıklı, `x-default` Türkçe sayfa. Organizasyon ve lambader için İngilizce sayfa açılmadı (İngilizce ana sayfadan Türkçe sayfaya bağlantı).
- **İç bağlantı**: tüm Türkçe footer'lara "İstanbul" ve "English"; ana sayfa "İstanbul, İzmir" paragrafına İstanbul bağlantısı ve rehber paragrafına fiyat rehberi; rehber dizinine fiyat rehberi (görünür liste + ItemList).
- **Sitemap**: 23 adres. lastmod 4 Aralık yalnız içeriği değişenlerde (beş hizmet sayfası, rehber dizini, altı yeni sayfa). Footer/bağlantı eklenen diğer sayfaların tarihi değişmedi (bölüm 11 kuralı).

Başka dil açılmadı: işletme yerel (İstanbul/İzmir kiralama + Türkiye içi kargo), sipariş Türkçe Instagram DM ile; Almanca/Rusça vb. için talep verisi yok. Search Console'da İngilizce sorgu görünürse yeniden değerlendirin.

Bulunan ama dokunulmayanlar:

- `magaza/` sayfası 12 Ekim Shopier verisiyle duruyor; 4 Aralık'ta Shopier'de "İkili dandelion" (7.000 TL) yeni, "3'lü gül" 13.000 → 11.000 TL. `data/shopier.json` güncellenmiyor; Shopier eşitleme iş akışına bakılmalı.
- Instagram'da kiralık müsaitlik için Balıkesir de geçiyor (16 Eki); sitede kiralama kuralı İstanbul + İzmir olduğu için eklenmedi. Sahibi onaylarsa kiralama metinleri güncellenir.
- Çerez onay bandı (`assets/analytics.js`) İngilizce sayfalarda da Türkçe görünüyor.
- Dört rehber/atölye sayfasının FAQPage'i `@graph` içinde; iki eski rehberde (doğum odası seçimi, bakım) görünür SSS ve FAQPage yok.

Sahibinin onaylaması gerekenler: İngilizce DM'lere cevap verilip verilmediği; Balıkesir kiralaması; ekip İstanbul/İzmir dönem planının sayfada anılması.

2–4 hafta sonra: Search Console'da `/istanbul/`, `/rehber/dev-cicek-fiyatlari/` ve `/en/` gösterimleri ("dev çiçek fiyatları", "istanbul dev çiçek kiralama"); Bing "AI Performance" raporunda alıntı.

## 14. Sıra turu (4 Aralık 2026, akşam)

Amaç genel temizlik değil, belirli sorgularda üst sıra. Ölçüm ve tablo: `SIRA-TAKIP.md`; İşletme Profili metinleri: `GBP-HAZIRLIK.md`.

- **Bulgu:** "izmir hastane odası süsleme", "izmir hastane odası süsü", "doğum odası süsleme izmir" aramalarında ilk 10'da (sonuncusunda ilk 20'de) yokuz. Üsttekiler Instagram profilleri, organizasyon firmalarının şehir × hizmet sayfaları (moonlightorganizasyon.com/izmir-hastane-odasi-susleme/, ~400 kelime, fiyatsız, SSS'siz), Armut ve gigbi dizinleri; sağda adı bu öbek olan bir İşletme Profili kartı. Harita paketi bu sorgularda yok, "izmir nişan süsleme"de var. "dev çiçek izmir"de 3., ama /organizasyon/ ile; /izmir/ henüz hiç gösterim almamış. "dev çiçek kiralama" 2., "dev kağıt çiçek" ~8. Google Ads reklamımız doğum odası aramalarında görünüyor (organik değil).
- **Karar:** /dogum-odasi-susu/ ülke geneli "doğum odası süsü" niyetine (o SERP ürün listeleriyle dolu), /izmir/ şehir geneline hizmet ediyor; üst sıradakiler şehir × hizmet sayfası olduğu için tek bir **`/izmir/hastane-odasi-susleme/`** açıldı. İlçe/hastane şablonu açılmadı: depoda ve Instagram verisinde İzmir'de belirli bir hastane ya da ilçe işi yok.
- **Yeni sayfa:** başlık "İzmir Hastane Odası Süsleme: Doğum Odasına Dev Çiçek" (52 kr, marka eki sığmadığı için yok), cevap-önce giriş, dev çiçeğin balon/kapı süsü paketlerinden farkı, sipariş adımları tablosu (2–3 hafta önce, 1–3 hafta üretim, kurulum, kargo 3–4 gün), hastane kuralları, fiyatı belirleyenler + hazır set aralığı (4 Ara Shopier, 7.000–18.000 TL, fiyat rehberinden), kiralama/satın alma, 4 gerçek görsel, 8 SSS (görünür = FAQPage). JSON-LD: Florist, WebSite, WebPage, iki ImageObject, BreadcrumbList (Ana sayfa / İzmir / Hastane odası süsleme), Service (`areaServed` İzmir). Adres, telefon, puan, hastane adı yok.
- **Kanibalizasyon önlemi:** /izmir/ başlığı "İzmir Dev Çiçek ve Doğum Odası Süsü" → "İzmir Dev Çiçek Kiralama ve Satışı" (description de); doğum bölümü yeni sayfaya "İzmir hastane odası süsleme" bağlantı metniyle gidiyor. /dogum-odasi-susu/ İzmir paragrafından da aynı bağlantı.
- **Görsel arama:** Instagram 15 Eki "yeni set" fotoğrafı `images/dogum-odasi-kapi-susu-organze-krapon-set.webp` adıyla eklendi (doğum odası galerisinde nişan fotoğrafının yerine). `scripts/sitemap_gorsel.py`: sitemap'e her sayfanın `<main>` görsellerini `<image:image>` olarak yazar (ig/ ve shop/ hariç); sayfa ya da görsel değişince yeniden çalıştırın. Hastane fotoğrafı (`dogum-odasi.webp`) hâlâ 480 px eski Instagram kopyası: orijinali en büyük görsel kazancı.
- **Haritalar:** footer'daki atölye bağlantısı Google Haritalar'da "Eden Floral Art, Maltepe/İstanbul" kaydını açıyor. İzmir harita paketi için profilin sahiplenilmesi ve İzmir kararı sahibinde (GBP-HAZIRLIK.md).
- Sitemap 24 adres; llms.txt ve llms-full.txt güncellendi.
