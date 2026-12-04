# 3DTYS — TBL303 Web Tasarımı Dersi Projesi

**Marka:** 3DTYS — 3D Yazıcı ve Filament Satış Sitesi (kendi belirlediğimiz benzer sektör)
**Renk paleti:** antrasit (#17181c) + amber (#f2b90d) — porima3d.com kurumsal dilinden esinlenme
**Şablon:** Sneat Dashboard — Free Bootstrap 5
URL: https://themeselection.com/item/sneat-dashboard-free-bootstrap/
GitHub: https://github.com/themeselection/sneat-html-admin-template-free
Lisans: MIT (footer'da ThemeSelection atıfı korunmuştur)

> ⚠️ **Excel listesine bu şablonun adını + URL'ini kaydetmeyi unutma** (şablon tek kişi/grup tarafından kullanılabilir; kaydetmezsen proje kabul edilmez).

## Nasıl Çalıştırılır?

Statik HTML'dir, sunucu gerektirmez: `index.html`'e çift tıkla.
İdeal görüntüleme için (haritalar/fonts için önerilir):

```
python -m http.server 8000
# tarayıcıda: http://localhost:8000
```

Canlı sunum: GitHub Pages — **https://ardagungor-dev.github.io/3dtys-webtasarim/**
(repo: https://github.com/ardagungor-dev/3dtys-webtasarim)

## Sayfa Haritası

**Ön yüz (kök klasör):**
| Sayfa | Dosya |
|---|---|
| Ana Sayfa (slider + duyurular) | index.html |
| Ürünlerimiz | urunlerimiz.html |
| 3D Yazıcılar / Filamentler / Aksesuarlar | urunler-3d-yazicilar.html, urunler-filamentler.html, urunler-aksesuarlar.html |
| 12 ürün detay sayfası | urun-<urun-id>.html (ör. urun-k40-pro.html) |
| Birimlerimiz + 3 birim | birimlerimiz.html, birim-satis.html, birim-teknik-servis.html, birim-atolye.html |
| Hakkımızda / Misyon-Vizyon | hakkimizda.html, misyon-vizyon.html |
| Duyurular (tümü, en yeniden eskiye) | duyurular.html |
| Rakamlarla 3DTYS (chart sayfası) | rakamlarla-3dtys.html |
| İletişim (form + Google Harita) | iletisim.html |

**Arka yüz — Yönetim Paneli (server-side kod yok, sadece tasarım):**
| Sayfa | Dosya |
|---|---|
| Yönetici Girişi (bilgiler dolu gelir) | yonetim/giris.html |
| Gösterge Paneli (chart'lı) | yonetim/index.html |
| Ürün Yönetimi (tablo + veri giriş formu) | yonetim/urunler.html |
| Duyuru Yönetimi (başlık, içerik, PDF/Word/resim ekleme) | yonetim/duyurular.html |
| Mesaj Kutusu (formdan gelen mesajlar) | yonetim/mesajlar.html |
| Site Ayarları | yonetim/ayarlar.html |

## İster Karşılama Tablosu (rapor için birebir eşleme)

| İster (PDF) | Nerede karşılanıyor |
|---|---|
| Responsive tasarım | Sneat (Bootstrap 5 grid) + katman.css medya sorguları; tüm sayfalar mobil uyumlu |
| Modern/yenilikçi tasarım | Özel marka kimliği: antrasit + amber palet (Porima 3D'nin kurumsal dilinden esinlenme), Space Grotesk + Public Sans fontları |
| Üst kısımda menü çubuğu | Tüm sayfalarda aynı sticky navbar (header tutarlılığı) |
| Alt menüler (≥2-3 alt başlık) | "Ürünlerimiz" (4 alt) ve "Birimlerimiz" (4 alt) dropdown'ları |
| Tek tıklama sayfaları | Hakkımızda, Misyon-Vizyon, İletişim menüden direkt açılır |
| ≥3 ürün, otomatik değişen slider | Ana sayfa carousel'i (5 sn'de otomatik ilerler, tıklanabilir, ürün detayına gider) |
| Slider → detay sayfası (özellik, açıklama, ücret, görseller) | 12 adet urun-*.html detay sayfası |
| ≥5 duyuru + tıklayınca modal | Ana sayfada 5 duyuru kartı, her biri Bootstrap modal ile açılır |
| Duyuruya dosya ekleme mantığı (PDF/Word/resim) | Kaldirildi (tercih) — duyuru modal'larinda ek dosya cipleri hâlâ gorunuyor; hoca buna takilirse geri eklenebilir |
| "Daha Fazla" + tüm duyurular sayfası (yeni→eski) | duyurular.html + ana sayfadaki "Daha Fazla" butonu |
| Google Harita entegrasyonu | iletisim.html altındaki gömülü harita iframe'i — konum: Kocaeli Üniversitesi Teknoloji Fakültesi |
| Şikayet/Öneri formu (başlık + içerik, CRM'e e-posta mantığı) | iletisim.html formu; doğrulama + localStorage kaydı + crm@3dtys.com.tr yönlendirme metni (sunucu kodu yok) |
| Footer (adres, telefon, sosyal medya, tasarımcı, tanıtım) | Tüm sayfalarda aynı kt-footer |
| Admin panelleri (server-side kod YOK) | yonetim/ klasörü — tümü veri girişine uygun tasarım |
| Chart/grafik ("Sayılarla KOÜ" benzeri) | rakamlarla-3dtys.html — 4 KPI + 5 ApexCharts grafiği (kendi kurgu verilerimiz, KOÜ verisi kopyalanmadı) |
| Mikro animasyonlar | Scroll-reveal, hover kaldırma, sayaç animasyonu (prefers-reduced-motion desteğiyle) |
| Erişilebilirlik | Skip-link, aria etiketleri, klavye odak stilleri, kontrastlı palet, alt metinleri |
| Eşsizlik / şablon kaydı | Sneat + sektörel özelleştirme; Excel listesine kayıt SİZE AİT |

## Öğrencinin Yapacakları (teslim öncesi checklist)

1. ~~Footer'daki tasarımcı bilgisi~~ TAMAM — Arda Başar Güngör — 241307064 yazıyor.
2. **Excel listesine kaydet:** öğrenci no, ad-soyad, site URL'i (hosting sonrası),
   şablon adı (Sneat) + şablon URL'i.
3. ~~**Canlı sunucuya yükle**~~ TAMAM — GitHub Pages yayında: https://ardagungor-dev.github.io/3dtys-webtasarim/
4. **Zip'i** Gdrive/OneDrive'a yükle, linkini raporda adının altına ekle.
5. **Raporu** verilen formatta hazırla: şablon seçimi, özelleştirme süreci, zorluklar.
   Yukarıdaki eşleme tablosu raporun iskeleti olarak kullanılabilir.
6. **Ek özellikleri sunumda belirt** (ister gereği): ürün detay galerisi,
   tabloda çalışan sil/düzenle işlemleri, mesaj durum yönetimi,
   animasyonlu sayaçlar, reduced-motion erişilebilirlik desteği.

## Geliştirici Notu (tools/ klasörü)

Site, `tools/` içindeki Python üreticisiyle derlenir (ortak header/footer tutarlılığı
için). Üretilmiş HTML'ler zaten klasörde hazır — **derlemeden site çalışır.**
İçerikte toplu değişiklik gerektirirse:

```
python tools/build.py    # content.py verilerini yeniden işler
```

Tek tek sayfa düzenlemek için HTML dosyalarını doğrudan düzenlemek de mümkündür;
`tools/` klasörünü teslimatta silmek serbest (site bağımsız çalışır).

## Fotoğraflar (assets/img/foto/)

Ürün görselleri Pexels ücretsiz lisansla (atıf zorunlu değil) edinildi; her ürün
ayrıca SVG şematik çizimle birlikte detay galerisinde sunulur. Fotoğraf kimlikleri:

| Dosya | Pexels ID | Ürün |
|---|---|---|
| k40-pro.jpg | 40948481 | Katman K40 Pro |
| k20-mini.jpg | 35063297 | Katman K20 Mini |
| p1-duo.jpg | 40948467 | Katman P1 Duo |
| photon-d2.jpg | 33800640 | Katman Photon D2 |
| pla-set-10.jpg | 40193395 | PLA+ 10'lu Set |
| petg-set.jpg | 31353177 | PETG 4'lü Set |
| abs-pro.jpg | 30658376 | ABS Pro 2'li |
| tpu-flex.jpg | 31336838 | TPU 95A |
| nozul-set.jpg | 31336881 | Çelik Nozul Seti |
| bakim-kiti.jpg | 19583512 | Yazıcı Bakım Kiti |
| pei-plaka.jpg | 31121900 | Manyetik PEI Plaka |
| filtre-kit.jpg | 33693530 | Karbon Hava Filtre Kiti |
| atolye.jpg | 19583534 | Hakkımızda sayfası atölye fotoğrafı |
