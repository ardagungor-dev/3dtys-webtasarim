# -*- coding: utf-8 -*-
"""3DTYS site içeriği: marka, ürünler, duyurular, birimler, menü."""

BRAND = "3DTYS"
BRAND_LONG = "3DTYS Teknoloji A.Ş."
TAGLINE = "Katman katman geleceğe"
# Kurgusal kurumsal bilgiler (footer + iletişim)
ADDRESS = "Kocaeli Üniversitesi Teknoloji Fakültesi"
PHONE = "1234567890"
EMAIL = "info@3dtys.com.tr"
CRM_EMAIL = "crm@3dtys.com.tr"  # müşteri ilişkileri temsilcisi (şikayet/öneri)
HOURS = "Pzt–Cmt: 09.00–19.00"
DESIGNER = "Arda Başar Güngör — 241307064 (TBL303 Web Tasarımı Dersi Projesi)"

# ---------------------------------------------------------------------------
# ÜRÜN FOTOĞRAFLARI — Pexels ücretsiz lisans, assets/img/foto/ altında.
# Sözlükte girdisi olan ürün SVG placeholder yerine gerçek fotoğraf kullanır.
# ---------------------------------------------------------------------------
FOTOS = {
    "k40-pro": "assets/img/foto/k40-pro.jpg",        # hotend baskı yaparken (yatay)
    "k20-mini": "assets/img/foto/k20-mini.jpg",      # minyatür baskı yapan kompakt yazıcı
    "p1-duo": "assets/img/foto/p1-duo.jpg",          # hızlı FDM hotend yakın çekim
    "photon-d2": "assets/img/foto/photon-d2.jpg",    # rezin çıkışlı diş modelleri
    "pla-set-10": "assets/img/foto/pla-set-10.jpg",  # PLA makara (etiketli)
    "petg-set": "assets/img/foto/petg-set.jpg",      # koyu fonda makara
    "abs-pro": "assets/img/foto/abs-pro.jpg",        # yazıcıda eriyen filament
    "tpu-flex": "assets/img/foto/tpu-flex.jpg",      # esnek/şeffaf makaralar
    "nozul-set": "assets/img/foto/nozul-set.jpg",    # hotend + fan yakın çekim
    "bakim-kiti": "assets/img/foto/bakim-kiti.jpg",  # alet duvarı + yazıcılar
    "pei-plaka": "assets/img/foto/pei-plaka.jpg",    # elde esnek tabla
    "filtre-kit": "assets/img/foto/filtre-kit.jpg",  # karbon + HEPA filtre
}
FOTO_ATOLYE = "assets/img/foto/atolye.jpg"           # renkli parça dolaplı atölye


def urun_img(pid, prefix=""):
    """Ürün görsel URL'i: fotoğrafı olan üründe foto, yoksa SVG placeholder."""
    path = FOTOS.get(pid)
    if path:
        return f"{prefix}{path}"
    return f"{prefix}assets/img/katman/urun-{pid}.svg"


# ---------------------------------------------------------------------------
# ÜRÜNLER — 12 ürün, her birinin kendi detay sayfası var
# cat: yazici | filament | aksesuar ; featured: ana sayfa slider'ında 3 ürün
# ---------------------------------------------------------------------------
PRODUCTS = [
    {
        "id": "k40-pro",
        "name": "Katman K40 Pro",
        "cat": "yazici",
        "cat_label": "3D Yazıcı",
        "price": 18499,
        "old_price": 21999,
        "badge": "Yeni",
        "featured": True,
        "short": "500 mm/s baskı hızı, otomatik seviyeleme ve 400×400×480 mm devasa hacmiyle amiral gemisi FDM yazıcı.",
        "desc": [
            "K40 Pro, 3DTYS'nin üç yıllık Ar-Ge birikiminin zirvesi. Çift senkronlu Z ekseni ve "
            "Klipper güdümlü hareket kontrolü sayesinde saniyede 500 milimetre hızı titremeden "
            "sürdürür; uzun serilerde bile ilk katman ile son katman arasında kalite farkı hissedilmez.",
            "Tek tıkla otomatik seviyeleme yapan 36 noktalı kapasitif sensörü, manyetik PEI tabla ve "
            "350 °C'ye kadar çıkabilen hotend'i ile PLA'dan karbon dolgulu naylona kadar geniş bir "
            "malzeme yelpazesini kutudan çıktığı gibi destekler.",
        ],
        "specs": [
            ("Baskı Teknolojisi", "FDM / Tek Extruder"),
            ("Baskı Hacmi", "400 × 400 × 480 mm"),
            ("Maks. Baskı Hızı", "500 mm/s"),
            ("Nozul Sıcaklığı", "En fazla 350 °C"),
            ("Tabla", "Manyetik PEI, otomatik seviyeleme (36 nokta)"),
            ("Bağlantı", "Wi-Fi, Ethernet, USB, SD Kart"),
            ("Yazılım", "Klipper + KatmanOS arayüzü"),
            ("Garanti", "2 yıl Türkiye geneli"),
        ],
    },
    {
        "id": "photon-d2",
        "name": "Katman Photon D2",
        "cat": "yazici",
        "cat_label": "Rezin (MSLA) Yazıcı",
        "price": 14999,
        "old_price": None,
        "badge": "8K Çözünürlük",
        "featured": True,
        "short": "10,3\" 8K mono LCD ekranı ile kuyumcu seviyesinde detay üreten MSLA rezin yazıcı.",
        "desc": [
            "Photon D2, takı, minyatür ve diş hekimliği uygulamaları için tasarlandı. 10,3 inç boyutundaki "
            "8K mono LCD, 19×24 mikron piksel boyutuyla küçücük detayları bile eksiksiz basar; katman "
            "süreleri fotoğraf makinesi deklanşörü kadar kısa sürer.",
            "Kapalı hazne mimarisi ve aktif karbon filtresi, rezin kokusunu çalışma ortamından tamamen "
            "uzaklaştırır. Otomatik rezin dağıtma sistemi, büyük modellerde bile her katmanın eşit "
            "kalınlıkta sertleşmesini garanti eder.",
        ],
        "specs": [
            ("Baskı Teknolojisi", "MSLA (Mono LCD)"),
            ("Ekran", "10,3\" 8K mono LCD (22 µm XY)"),
            ("Baskı Hacmi", "223 × 126 × 230 mm"),
            ("Katman Kalınlığı", "0,01 – 0,20 mm"),
            ("Rezin Sistemi", "Otomatik dağıtma + seviye sensörü"),
            ("Hava Filtresi", "Aktif karbon, çift fan"),
            ("Bağlantı", "USB, Wi-Fi transfer"),
            ("Garanti", "2 yıl Türkiye geneli"),
        ],
    },
    {
        "id": "pla-set-10",
        "name": "PLA+ Filament 10'lu Set",
        "cat": "filament",
        "cat_label": "Filament Seti",
        "price": 3290,
        "old_price": 3990,
        "badge": "Çok Satan",
        "featured": True,
        "short": "20 sıcak renkten seçilmiş 10 spool PLA+; 1,75 mm ± 0,03 mm tolerans, 1 kg tambur.",
        "desc": [
            "Atölyemizde binlerce baskıyla testlenmiş PLA+ formülü; standart PLA'ya kıyasla %40 daha "
            "yüksek darbe dayanımı ve neredeyse sıfır tel çekme (stringing) davranışı sunar. Her spool "
            "kurutulmuş vakumlu ambalajında, nem göstergeli kilitli poşette sevk edilir.",
            "Set içeriğini alışveriş sayfasındaki renk seçiciyle kendiniz oluşturursunuz: pastelden neona, "
            "naturelden ahşap dokulu mat bitişe 20 renk arasından 10 spool seçin, kalanını sonraki "
            "siparişinize saklayın.",
        ],
        "specs": [
            ("Malzeme", "PLA+ (modifiye polilaktik asit)"),
            ("Çap", "1,75 mm ± 0,03 mm"),
            ("Ağırlık", "10 × 1 kg tambur"),
            ("Renk Seçenekleri", "20 renk, karışık seçilebilir"),
            ("Baskı Sıcaklığı", "200 – 220 °C"),
            ("Tabla Sıcaklığı", "50 – 60 °C"),
            ("Ambalaj", "Vakumlu + nem göstergeli kilitli poşet"),
        ],
    },
    {
        "id": "k20-mini",
        "name": "Katman K20 Mini",
        "cat": "yazici",
        "cat_label": "3D Yazıcı",
        "price": 8999,
        "old_price": None,
        "badge": "Başlangıç",
        "featured": False,
        "short": "Masaüstüne sığan, kutudan çıkar çıkmaz baskıya başlayan kompakt FDM yazıcı.",
        "desc": [
            "K20 Mini, ilk yazıcısını alan kullanıcılar için sadeleştirilmiş bir deneyim sunar: tek dokunuşla "
            "otomatik seviyeleme, esnek manyetik tabla ve hazır profil kütüphanesi ile kurulum 15 dakikadan "
            "az sürer.",
            "Kompakt gövdesine rağmen sessiz sürücüler ve titreşim önleyici ayaklarıyla gece baskılarında "
            "bile fark edilmez; okullar ve hobi atölyeleri için ideal çalışma arkadaşıdır.",
        ],
        "specs": [
            ("Baskı Teknolojisi", "FDM"),
            ("Baskı Hacmi", "220 × 220 × 250 mm"),
            ("Maks. Baskı Hızı", "250 mm/s"),
            ("Tabla", "Esnek manyetik, otomatik seviyeleme (25 nokta)"),
            ("Sürücüler", "TMC 2209 sessiz stepper"),
            ("Bağlantı", "Wi-Fi, USB, SD Kart"),
            ("Garanti", "2 yıl Türkiye geneli"),
        ],
    },
    {
        "id": "p1-duo",
        "name": "Katman P1 Duo",
        "cat": "yazici",
        "cat_label": "IDEX Çift Extruder",
        "price": 27499,
        "old_price": None,
        "badge": "Profesyonel",
        "featured": False,
        "short": "IDEX mimarisiyle iki malzemeyi aynı baskıda birleştiren profesyonel üretim yazıcısı.",
        "desc": [
            "P1 Duo'nun bağımsız çift kafası (IDEX), bir kafa baskı yaparken diğerinin yolundan tamamen "
            "çekildiği için otlama (oozing) izi bırakmaz. PVA gibi çözülebilir destek malzemeleriyle karmaşık "
            "geometriler tek denemede çıkar.",
            "Kapalı kabin ve 65 °C'ye çıkan kabin ısıtması, ABS ve ASA baskılarında çekme ve kat ayrılmasını "
            "büyük ölçüde ortadan kaldırır. Kurumsal kullanıcılar için uçtan uca filament kurutma modülü "
            "opsiyoneldir.",
        ],
        "specs": [
            ("Baskı Teknolojisi", "FDM / IDEX (bağımsız çift kafa)"),
            ("Baskı Hacmi", "300 × 300 × 350 mm"),
            ("Maks. Baskı Hızı", "350 mm/s"),
            ("Kabin Isıtması", "65 °C"),
            ("Destek Malzemesi", "PVA / HIPS çözülebilir destek"),
            ("Filtre", "HEPA + aktif karbon"),
            ("Garanti", "2 yıl Türkiye geneli"),
        ],
    },
    {
        "id": "petg-set",
        "name": "PETG 4'lü Temel Set",
        "cat": "filament",
        "cat_label": "Filament Seti",
        "price": 1890,
        "old_price": None,
        "badge": None,
        "featured": False,
        "short": "Su ve UV direnci yüksek PETG; matara, saksı ve dış mekan parçaları için 4 spool.",
        "desc": [
            "PETG, baskı kolaylığını teknik dayanımla buluşturur: şeffaf seçenekleriyle su seviyesi "
            "göstergelerinden, mat renkleriyle dış mekan saksılarına kadar geniş bir uygulama alanı vardır.",
            "Düşük çekme oranı sayesinde büyük parçalarda tabaka ayrılması yaşanmaz; gıda ile temas "
            "uyumlu granülden üretilir.",
        ],
        "specs": [
            ("Malzeme", "PETG (gıda ile temas uyumlu granül)"),
            ("Çap", "1,75 mm ± 0,04 mm"),
            ("Ağırlık", "4 × 1 kg tambur"),
            ("Renkler", "Şeffaf, duman, mat siyah, adaçayı"),
            ("Baskı Sıcaklığı", "230 – 250 °C"),
            ("UV / Su Direnci", "Yüksek — dış mekan uyumlu"),
        ],
    },
    {
        "id": "abs-pro",
        "name": "ABS Pro 2'li Paket",
        "cat": "filament",
        "cat_label": "Filament",
        "price": 1240,
        "old_price": None,
        "badge": None,
        "featured": False,
        "short": "Düşük kokulu, düşük çekmeli ABS Pro; fonksiyonel parçalar ve tamir işleri için.",
        "desc": [
            "ABS Pro, klasik ABS'nin kokusunu ve çatlamaya eğilimini formül değişikliğiyle azaltır. "
            "Aşınmaya dayanıklı yapısıyla menteşe, klips ve araç tutucularında yıllarca formunu korur.",
            "Kapalı kabinli yazıcılarda (P1 Duo, K40 Pro) en verimli sonucu verir; aseton buharı ile "
            "yüzey parlatmaya uygundur.",
        ],
        "specs": [
            ("Malzeme", "ABS+ (modifiye akrilonitril büten stiren)"),
            ("Çap", "1,75 mm ± 0,04 mm"),
            ("Ağırlık", "2 × 1 kg tambur"),
            ("Renkler", "Mat siyah, gri"),
            ("Baskı Sıcaklığı", "240 – 260 °C"),
            ("Kabin Önerisi", "Kapalı kabin (65 °C)"),
        ],
    },
    {
        "id": "tpu-flex",
        "name": "TPU 95A Esnek Filament",
        "cat": "filament",
        "cat_label": "Filament",
        "price": 899,
        "old_price": None,
        "badge": None,
        "featured": False,
        "short": "95A sertliğinde esnek TPU; kılıflar, contalar ve darbe emici parçalar için.",
        "desc": [
            "TPU 95A, kaşık gibi eğilip kalıcı deformasyon yaşamayan yapısıyla telefon kılıfı, tekerlek ve "
            "sızdırmazlık contası üretiminde en çok tercih edilen malzemedir.",
            "Doğrusal besleyici (direct drive) extruderlarla sorunsuz beslenir; K40 Pro ve K20 Mini ile "
            "hazır profillerimiz kutudan çıktığı gibi çalışır.",
        ],
        "specs": [
            ("Malzeme", "TPU 95A"),
            ("Çap", "1,75 mm ± 0,05 mm"),
            ("Ağırlık", "1 × 0,8 kg tambur"),
            ("Renkler", "Siyah, kırmızı, doğal"),
            ("Baskı Sıcaklığı", "220 – 240 °C"),
            ("Besleme", "Direct drive extruder önerilir"),
        ],
    },
    {
        "id": "pei-plaka",
        "name": "Manyetik PEI Baskı Plakası",
        "cat": "aksesuar",
        "cat_label": "Aksesuar",
        "price": 749,
        "old_price": None,
        "badge": None,
        "featured": False,
        "short": "Çift taraflı (düz + tozlu) PEI yüzey; K40 Pro ve K20 Mini ile birebir uyumlu.",
        "desc": [
            "Çift taraflı plakanın bir yüzü düz PEI (parlak taban), diğer yüzü tozlu kaplama (gizli katman "
            "izi) baskılar. Isıtıldığında parça kendiliğinden ayrılır; soğumuş plakayı hafifçe bükmek "
            "parçayı düşürmek için yeterlidir.",
            "Yay çelik taban bükülmez; manyetik taban 2 saniyede takılır, üst yüzeyi izopropanol ile "
            "temizlenen plaka yüzlerce baskı boyunca ilk günkü tutuşunu korur.",
        ],
        "specs": [
            ("Boyutlar", "400 × 400 mm / 220 × 220 mm seçenekleri"),
            ("Yapı", "Yay çelik + manyetik taban"),
            ("Yüzeyler", "Düz PEI + tozlu kaplama (çift taraf)"),
            ("Uyumluluk", "K40 Pro, K20 Mini, P1 Duo"),
            ("Maks. Sıcaklık", "120 °C"),
        ],
    },
    {
        "id": "nozul-set",
        "name": "Sertleştirilmiş Çelik Nozul Seti (12'li)",
        "cat": "aksesuar",
        "cat_label": "Aksesuar",
        "price": 429,
        "old_price": None,
        "badge": None,
        "featured": False,
        "short": "0,2 – 1,0 mm arası 12 nozul; karbon dolgulu ve aşındırıcı filamentler için güvenli.",
        "desc": [
            "Sertleştirilmiş çelik gövde, aşındırıcı filamentlerde (karbon fiber, fosforlu, metal dolgulu) "
            "pirinç nozulların saatler içinde aşınmasına karşı tam koruma sağlar.",
            "Set 0,2 / 0,4 / 0,6 / 0,8 / 1,0 mm uçları ve yedek silikon kılıflarla birlikte bölmeli "
            "kutusunda gelir.",
        ],
        "specs": [
            ("İçerik", "12 adet nozul (0,2 – 1,0 mm)"),
            ("Malzeme", "Sertleştirilmiş çelik, krom kaplama"),
            ("Diş", "M6 — Katman yazıcıları ve yaygın FDM uyumlu"),
            ("Ekstra", "10 silikon kılıf + nozul anahtarı"),
        ],
    },
    {
        "id": "filtre-kit",
        "name": "Karbon Hava Filtre Kiti",
        "cat": "aksesuar",
        "cat_label": "Aksesuar",
        "price": 599,
        "old_price": None,
        "badge": None,
        "featured": False,
        "short": "Rezin buharı ve ince partikülleri süzen, vidassız monte edilen filtre modülü.",
        "desc": [
            "Aktif karbon + HEPA kademeli filtre, rezin yazıcılardan gelen buharları ve FDM yazıcıların "
            "saldığı ultra ince partikülleri (UFP) süzerek atölye havasını temiz tutar.",
            "Manyetik arka panel sayesinde vida kullanmadan 30 saniyede yazıcıya monte edilir; kartuş "
            "değişimi tek hareketle yapılır.",
        ],
        "specs": [
            ("Filtre Kademesi", "HEPA H13 + aktif karbon"),
            ("Verim", "%99,2 UFP tutma"),
            ("Montaj", "Manyetik, vidassız"),
            ("Kartuş Ömrü", "Yaklaşık 400 saat"),
            ("Uyumluluk", "Tüm Katman yazıcıları"),
        ],
    },
    {
        "id": "bakim-kiti",
        "name": "Yazıcı Bakım Kiti",
        "cat": "aksesuar",
        "cat_label": "Aksesuar",
        "price": 389,
        "old_price": None,
        "badge": None,
        "featured": False,
        "short": "6 aylık bakım için her şey bir arada: yağlayıcı, PTFE tüp, yataklar, anahtar seti.",
        "desc": [
            "Yılda iki kez yapılan rutin bakımda ihtiyacınız olan tüm sarf malzemesi tek kutuda: PTFE "
            "yağlayıcı, çelik yatak seti, kapiller temizleme iğneleri ve Allen anahtarları.",
            "Kutunun kapağında bulunan karekod ile erişilen video rehber, bakım adımlarını adım adım "
            "gösterir.",
        ],
        "specs": [
            ("İçerik", "Yağlayıcı, 4 çelik yatak, 5 temizleme iğnesi"),
            ("Anahtarlar", "1,5 / 2 / 2,5 / 3 mm Allen seti"),
            ("Ekstra", "PTFE tüp (1 m) + tel fırça"),
            ("Rehber", "Karekodlu video bakım kılavuzu"),
        ],
    },
]

CATEGORIES = [
    {
        "id": "yazici",
        "title": "3D Yazıcılar",
        "slug": "urunler-3d-yazicilar",
        "icon": "bx-printer",
        "short": "FDM ve MSLA rezin yazıcılar; masaüstünden üretim hattına.",
        "desc": "Hobi, eğitim ve endüstriyel kullanım için kendi geliştirdiğimiz FDM ve rezin yazıcı ailesi. "
        "Tüm modeller 2 yıl garanti, ücretsiz kurulum eğitimi ve ömür boyu yazılım desteği ile gelir.",
    },
    {
        "id": "filament",
        "title": "Filamentler",
        "slug": "urunler-filamentler",
        "icon": "bx-circle-quarter",
        "short": "PLA+, PETG, ABS Pro ve TPU; 42 renk, vakumlu ambalaj.",
        "desc": "Kendi hattımızda ürettiğimiz ve her partisi atölyemizde baskıyla test ettiğimiz filamentler. "
        "Nem göstergeli vakumlu ambalaj ve parti bazlı kalite raporu standarttır.",
    },
    {
        "id": "aksesuar",
        "title": "Aksesuarlar & Yedek Parçalar",
        "slug": "urunler-aksesuarlar",
        "icon": "bx-wrench",
        "short": "PEI plakalar, nozullar, filtre kitleri ve bakım setleri.",
        "desc": "Yazıcınızı ilk günkü performansında tutan her şey: baskı plakaları, nozul setleri, hava "
        "filtreleri ve periyodik bakım kitleri — hepsi stoktan aynı gün kargoda.",
    },
]

# ---------------------------------------------------------------------------
# DUYURULAR — en yeniden en eskiye (ana sayfada ilk 5'i gösterilir)
# type: kampanya | ürün | etkinlik | servis | duyuru | kurumsal
# ---------------------------------------------------------------------------
DUYURULAR = [
    {
        "id": "k40-lansman",
        "date": "2026-12-01",
        "type": "kampanya",
        "title": "K40 Pro Lansmanı: %15 İndirim + Hediye Filament",
        "summary": "Amiral gemimiz K40 Pro'nun lansmanına özel aralık ayı boyunca %15 indirim ve 2 spool hediye PLA+.",
        "body": "Yeni amiral gemimiz K40 Pro, 1 Aralık itibarıyla tüm 3DTYS satış noktalarında ve "
        "online mağazamızda satışa sunuldu. Lansmana özel kampanya kapsamında 31 Aralık 2026'ya kadar "
        "verilecek siparişlerde %15 lansman indirimi uygulanır ve her K40 Pro siparişine 2 spool hediye "
        "PLA+ filament eklenir. Kampanya kodu: K40GEO. Stoğun yalnızca sınırlı bir bölümü kalan "
        "bayilerimiz için erken sipariş öneririz.",
        "attachments": [("k40-pro-kampanya.pdf", "pdf"), ("k40-lansman-banner.jpg", "img")],
    },
    {
        "id": "petg-renkler",
        "date": "2026-11-24",
        "type": "ürün",
        "title": "PETG Ailesine 6 Yeni Renk Eklendi",
        "summary": "Adaçayı, hardal, petrol mavisi başta olmak üzere 6 yeni PETG rengi stoklarda.",
        "body": "En çok tercih edilen teknik filamentimiz PETG'nin renk ailesi 6 yeni tonla genişledi: "
        "adaçayı, hardal, petrol mavisi, kiremit, pudra ve duman beyazı. Tüm yeni renkler aynı gıda ile "
        "temas uyumlu granülden üretilmiş olup 1,75 mm ± 0,04 mm tolerans garantisindedir. Renk "
        "kartelası ek dosyasında; mağazamızdaki 4'lü PETG setlerinde yeni renkleri seçebilirsiniz.",
        "attachments": [("petg-renk-kartelasi.pdf", "pdf"), ("petg-urun-listesi.docx", "word")],
    },
    {
        "id": "aralik-atolye",
        "date": "2026-11-15",
        "type": "etkinlik",
        "title": "Aralık 3D Baskı Atölyesi: Kayıtlar Açıldı",
        "summary": "11 Aralık Cumartesi günü 12 istasyonlu atölyemizde başlangıç seviyesi eğitim; kontenjan 16 kişi.",
        "body": "Atölye & Eğitim Birimimizin düzenlediği başlangıç seviyesi 3D baskı atölyesi 11 Aralık "
        "Cumartesi 10.00–16.00 saatleri arasında Teknopark kampüsümüzdeki 12 istasyonlu atölyede "
        "gerçekleşecek. Katılımcılar kendi ilk baskılarını üretip eve götürecek. Kontenjan 16 kişidir, "
        "ücret 750 ₺ olup K40 sahiplerine %50 indirim uygulanır. Kayıt için satış birimimizle "
        "iletişime geçebilirsiniz.",
        "attachments": [("atolye-programi.docx", "word"), ("atolye-afis.jpg", "img")],
    },
    {
        "id": "bakim-kampanya",
        "date": "2026-11-02",
        "type": "servis",
        "title": "Yazıcı Bakım Hizmetinde %20 Kış Kampanyası",
        "summary": "Tüm marka yazıcılarda periyodik bakım hizmeti aralık–şubat arasında %20 indirimli.",
        "body": "Teknik Servis Birimimiz, kış aylarında baskı yoğunluğu artan kullanıcılar için "
        "periyodik bakım hizmetinde %20 kampanya başlattı. Bakım kapsamında mekanik kalibrasyon, nozul "
        "değişimi, yatak yağlama ve 1 saatlik test baskısı yer alır. Kargonuzla gönderdiğiniz yazıcılar "
        "48 saat içinde sevk edilir; hizmet Kocaeli dışına kargo ile de sağlanır.",
        "attachments": [("bakim-kampanya.pdf", "pdf")],
    },
    {
        "id": "kargo-ucretsiz",
        "date": "2026-10-20",
        "type": "duyuru",
        "title": "1.500 ₺ Üzeri Siparişlerde Ücretsiz Kargo",
        "summary": "Türkiye'nin her yerine 1.500 ₺ ve üzeri filament ve aksesuar siparişlerinde kargo bedava.",
        "body": "Filament ve aksesuar kategorilerinde 1.500 ₺ ve üzeri tüm siparişlerde kargo ücretsizdir. "
        "Yazıcı siparişlerinde sigortalı taşıma ve kurulum eğitimi her zaman dahildir. Siparişler 17.00'ye "
        "kadar aynı gün, sonrasında ilk iş gününde kargoya teslim edilir.",
        "attachments": [("kargo-duyurusu.pdf", "pdf")],
    },
    {
        "id": "edu-indirim",
        "date": "2026-10-05",
        "type": "kampanya",
        "title": "Üniversite Öğrencilerine %10 Edu İndirimi",
        "summary": "Öğrenci belgesi ile tüm filament ve aksesuar alımlarında %10 indirim.",
        "body": "Eğitim sezonuna özel olarak üniversite öğrencilerine yönelik Edu İndirim programımız "
        "başlamıştır. Geçerli öğrenci belgesini satış birimimize ileten öğrenciler filament ve aksesuar "
        "kategorilerinde tüm yıl boyunca %10 indirim kazanır. İndirim kurumsal faturalı alımlarda "
        "uygulanmaz, öğrenci adına düzenlenir.",
        "attachments": [("edu-indirim-kosullari.pdf", "pdf"), ("edu-basvuru-formu.docx", "word")],
    },
    {
        "id": "bayi-toplanti",
        "date": "2026-09-18",
        "type": "kurumsal",
        "title": "3DTYS 2027 Bayi Toplantısı Gerçekleştirildi",
        "summary": "37 bayimizin katıldığı yıllık toplantıda 2027 ürün yol haritası paylaşıldı.",
        "body": "18 Eylül'de Teknopark kampüsümüzde gerçekleşen yıllık bayi toplantısında 37 yetkili "
        "bayimizla 2027 ürün yol haritasını, yeni servis ağı hedeflerini ve eğitim programlarını "
        "konuştuk. Toplantı özetini ve sunum notlarını ek dosyalardan inceleyebilirsiniz.",
        "attachments": [("bayi-toplanti-ozeti.pdf", "pdf"), ("toplanti-fotograflari.jpg", "img")],
    },
]

# ---------------------------------------------------------------------------
# BİRİMLER
# ---------------------------------------------------------------------------
BIRIMLER = [
    {
        "id": "satis",
        "title": "Satış Birimi",
        "slug": "birim-satis",
        "icon": "bx-store",
        "short": "Showroom deneyimi, baskı danışmanlığı ve kurumsal satış.",
        "stats": [("6", "uzman personel"), ("1.200+", "yıllık yazıcı satışı"), ("37", "yetkili bayi")],
        "body": [
            "Satış Birimimiz, Teknopark showroom'umuzda ve online kanallarımızda müşterilerimize doğru "
            "ürünü seçme yolculuğunda eşlik eder. Hangi yazıcının ihtiyacınıza uygun olduğunu, hangi "
            "filamentin projenize yakıştığını canlı baskı demosuyla gösteririz.",
            "Kurumsal müşterilerimiz için okullar, prototip atölyeleri ve üretim firmalarına özel "
            "teklifler, toplu filament sözleşmeleri ve yenileme planları hazırlarız.",
        ],
    },
    {
        "id": "teknik-servis",
        "title": "Teknik Servis Birimi",
        "slug": "birim-teknik-servis",
        "icon": "bx-wrench",
        "short": "Kurulum, periyodik bakım ve 48 saatte taahhüt edilen arıza dönüşü.",
        "stats": [("48 sa", "arıza dönüş taahhüdü"), ("%97,8", "ilk müdahalede çözüm"), ("3.400+", "tamamlanan bakım")],
        "body": [
            "Teknik Servis Birimimiz, satılan her yazıcının ömrü boyunca yanınızda olur: kurulum, "
            "operatör eğitimi, periyodik bakım ve arıza müdahalesi. Türkiye genelinde kargo ile "
            "servis ağı çalışır; Kocaeli–İstanbul hattında yerinde servis yapılır.",
            "Tüm orijinal yedek parçalar Gebze deposunda stoklanır; arızalı parça değişimi çoğu durumda "
            "aynı gün tamamlanır. Bakım kampanyalarımızı duyurular sayfamızdan takip edebilirsiniz.",
        ],
    },
    {
        "id": "atolye",
        "title": "Atölye & Eğitim Birimi",
        "slug": "birim-atolye",
        "icon": "bxs-graduation",
        "short": "12 istasyonlu atölyede başlangıç ve ileri seviye eğitimler, okul işbirlikleri.",
        "stats": [("12", "eğitim istasyonu"), ("850+", "eğitim alan katılımcı"), ("21", "okul işbirliği")],
        "body": [
            "Atölye & Eğitim Birimimiz, 3D baskıyı herkese öğretmek için kuruldu. Ayda iki kez açılan "
            "başlangıç atölyelerinde katılımcılar kendi baskılarını üretip eve götürüyor; ileri seviye "
            "modüllerinde yazıcı kalibrasyonu ve büyük parça stratejileri öğretiliyor.",
            "Okul işbirlikleri kapsamında 21 okulda öğrenci kulüplerine yazıcı ve müfredat desteği "
            "sağlıyoruz; öğretmenlerimize ücretsiz '3D baskı ders kitı' eğitimi veriyoruz.",
        ],
    },
]

# ---------------------------------------------------------------------------
# HAKKIMIZDA / MİSYON-VİZYON içerikleri
# ---------------------------------------------------------------------------
ABOUT_STORY = [
    "3DTYS, 2021'de Kocaeli Üniversitesi Teknopark'ındaki iki kişilik bir ofiste, ilk yazıcı "
    "prototipiyle başladı. Bugün 38 kişilik ekibiyle kendi FDM ve MSLA yazıcılarını tasarlıyor, "
    "kendi filament hattında üretim yapıyor ve Türkiye'nin 41 ilindeki bayileriyle müşterilerine ulaşıyor.",
    "Adımız işimize benziyor: baskıyı katman katman, adım adım büyütüyoruz. Her yeni ürün, atölyemizde "
    "binlerce test baskısından geçer; her filament partisi kalite raporuyla ambalanır. Amacımız sadece "
    "cihaz satmak değil, Türkiye'de 3D baskı kültürünü yerli kaynakla büyütmek.",
]

VALUES = [
    ("bx-heart-circle", "Tutku", "3D baskı bizim için iş değil yaşam biçimi; her yeni katman bizim için yeni bir heyecan."),
    ("bx-shield-quarter", "Güven", "Verdiğimiz her teknik veri, atölyemizde testlenmiş gerçek sonuçlara dayanır."),
    ("bx-recycle", "Sürdürülebilirlik", "Ambalajlarımızda geri dönüştürülmüş karton, üretim artıklarında yeniden granülasyon kullanırız."),
    ("bx-group", "Topluluk", "Atölyelerimiz, okul işbirliklerimiz ve açık profil kütüphanemizle bilgiyi paylaşırız."),
]

TIMELINE = [
    ("2021", "İki mühendis, Teknopark'ta ilk prototip: K10."),
    ("2022", "Filament hattı kuruldu; ilk PLA+ partisi üretildi."),
    ("2023", "K20 Mini ile seri üretim; ilk 1.000 yazıcı satışı."),
    ("2024", "Bayi ağı 20 ile genişledi; atölye programı başladı."),
    ("2025", "Photon rezin serisi lansmanı; 37 bayiye ulaşıldı."),
    ("2026", "K40 Pro ve P1 Duo ile profesyonel segmente giriş."),
]

MISSION = (
    "3D baskı teknolojisini Türkçe destek, yerli üretim ve erişilebilir fiyatla her masaya, her "
    "atölyeye ve her sınıfa taşımak; kullanıcılarımızın hayal ettiklerini katman katman gerçeğe "
    "dönüştürebilmeleri için gerekli tüm araçları ve bilgiyi tek çatı altında sunmak."
)

VISION = (
    "2030'a kadar Türkiye'de eğitim veren her ortaöğretim okuluna bir 3D yazıcı ulaştırmak, hobi "
    "segmentinde yurt dışına ürün ihraç eden ilk Türk yazıcı markası olmak ve ürettiğimiz her "
    "filamentin izini sürülebilir kılmak."
)

# İletişim sayfası ek bilgileri
CONTACT_CARDS = [
    ("bx-map", "Adres", ADDRESS),
    ("bx-phone-call", "Telefon", PHONE),
    ("bx-envelope", "E-posta", EMAIL),
    ("bx-time-five", "Çalışma Saatleri", HOURS),
]

SOCIALS = [
    ("bxl-instagram", "Instagram", "#"),
    ("bxl-youtube", "YouTube", "#"),
    ("bxl-linkedin", "LinkedIn", "#"),
    ("bxl-twitter", "X (Twitter)", "#"),
]


def tl(n):
    """Fiyatı Türkçe biçimde biçimlendir: 18499 -> '18.499 ₺'"""
    return f"{n:,}".replace(",", ".") + " ₺"


def tr_date(iso):
    """2026-12-01 -> 01 Aralık 2026"""
    aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
             "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    y, m, d = iso.split("-")
    return f"{int(d)} {aylar[int(m) - 1]} {y}"
