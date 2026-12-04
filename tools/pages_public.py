# -*- coding: utf-8 -*-
"""Ön yüz (public) sayfa gövdeleri — header/footer partials.py'dan gelir."""
from content import (PRODUCTS, CATEGORIES, DUYURULAR, BIRIMLER, VALUES,
                     ABOUT_STORY, MISSION, VISION, CONTACT_CARDS, tl, tr_date,
                     BRAND, ADDRESS, CRM_EMAIL, urun_img, FOTO_ATOLYE)
import partials as P


def _featured():
    return [p for p in PRODUCTS if p["featured"]]


# ---------------------------------------------------------------------------
# ANA SAYFA
# ---------------------------------------------------------------------------
def _slide(p, active):
    from content import tl
    indirim = ""
    if p["old_price"]:
        indirim = (f'<span class="kt-slide-fiyat-eski">{tl(p["old_price"])}</span>'
                   f'<span class="kt-slide-indirim">%{round((1 - p["price"] / p["old_price"]) * 100)} indirim</span>')
    badge = f'<span class="badge rounded-pill bg-light text-dark mb-2">{p["badge"]}</span>' if p["badge"] else ""
    return f"""      <div class="carousel-item{' active' if active else ''}" data-bs-interval="5000">
        <div class="kt-slide">
          <div class="container">
            <div class="row align-items-center g-4">
              <div class="col-lg-6 kt-slide-caption">
                {badge}
                <h1 class="kt-slide-baslik">{p['name']}</h1>
                <p class="kt-slide-metin">{p['short']}</p>
                <div class="d-flex align-items-center flex-wrap gap-2 mb-4">
                  <span class="kt-slide-fiyat">{tl(p['price'])}</span>
                  {indirim}
                </div>
                <div class="d-flex flex-wrap gap-2">
                  <a href="urun-{p['id']}.html" class="btn btn-light btn-lg kt-slide-btn">
                    <i class='bx bx-show-alt me-1'></i>Ürünü İncele
                  </a>
                  <a href="iletisim.html" class="btn btn-outline-light btn-lg kt-slide-btn">Bize Ulaşın</a>
                </div>
              </div>
              <div class="col-lg-6">
                <a href="urun-{p['id']}.html" class="d-block text-center" aria-label="{p['name']} detay sayfasına git">
                  <img src="{urun_img(p['id'])}" class="kt-slide-img" alt="{p['name']} ürün görseli" />
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>"""


def _hero():
    slides = []
    for i, p in enumerate(_featured()):
        slides.append(_slide(p, i == 0))
    indicators = "".join(
        f'<button type="button" data-bs-target="#ktHero" data-bs-slide-to="{i}"'
        f'{" class=\"active\"" if i == 0 else ""} aria-label="Slayt {i + 1}: {p["name"]}"></button>'
        for i, p in enumerate(_featured())
    )
    return f"""    <!-- Ana slider: otomatik ilerler, slaytlar ürün detayına gider -->
    <section class="kt-hero" aria-label="Öne çıkan ürünler">
      <div id="ktHero" class="carousel slide" data-bs-ride="carousel" data-bs-touch="true">
        <div class="carousel-indicators">{indicators}</div>
        <div class="carousel-inner">
{chr(10).join(slides)}
        </div>
        <button class="carousel-control-prev" type="button" data-bs-target="#ktHero" data-bs-slide="prev">
          <span class="carousel-control-prev-icon" aria-hidden="true"></span>
          <span class="visually-hidden">Önceki slayt</span>
        </button>
        <button class="carousel-control-next" type="button" data-bs-target="#ktHero" data-bs-slide="next">
          <span class="carousel-control-next-icon" aria-hidden="true"></span>
          <span class="visually-hidden">Sonraki slayt</span>
        </button>
      </div>
    </section>"""


def _categories_strip():
    cards = []
    for c in CATEGORIES:
        cards.append(f"""      <div class="col-md-6 col-lg-4">
        <a href="{c['slug']}.html" class="card kt-kat-card h-100 reveal">
          <div class="card-body">
            <div class="kt-kat-ikon"><i class='bx {c['icon']}'></i></div>
            <h5 class="card-title">{c['title']}</h5>
            <p class="card-text text-muted">{c['short']}</p>
            <span class="kt-kat-link">İncele <i class='bx bx-right-arrow-alt'></i></span>
          </div>
        </a>
      </div>""")
    return "\n".join(cards)


def _announcements(limit=5, with_more=True):
    cards = []
    for d in DUYURULAR[:limit]:
        cards.append(P.duyuru_card(d))
    modals = "".join(P.duyuru_modal(d) for d in DUYURULAR[:limit])
    more = ""
    if with_more:
        more = """
      <div class="text-center mt-4">
        <a href="duyurular.html" class="btn btn-outline-primary btn-lg kt-daha-fazla">
          Daha Fazla <i class='bx bx-chevron-right ms-1'></i>
        </a>
      </div>"""
    return f"""    <!-- Duyurular / Fırsatlar / Kampanyalar (en az 5 duyuru, modal detay) -->
    <section class="kt-section" id="duyurular">
      <div class="container">
        <div class="kt-section-head reveal">
          <span class="kt-section-etiket">GÜNCEL</span>
          <h2 class="kt-section-baslik">Duyurular & Kampanyalar</h2>
          <p class="kt-section-alt">Yeni duyuruların detayını görmek için kartın üzerine tıklayın.</p>
        </div>
        <div class="row g-4">
{chr(10).join(cards)}
        </div>
{more}
      </div>
{modals}
    </section>"""


def _featured_products():
    picks = ["k40-pro", "pla-set-10", "photon-d2", "pei-plaka"]
    cards = []
    for pid in picks:
        p = next(x for x in PRODUCTS if x["id"] == pid)
        cards.append(P.product_card(p))
    return f"""    <!-- Öne çıkan ürünler -->
    <section class="kt-section kt-section-alt-bg">
      <div class="container">
        <div class="kt-section-head reveal">
          <span class="kt-section-etiket">VİTRİN</span>
          <h2 class="kt-section-baslik">Öne Çıkan Ürünler</h2>
          <p class="kt-section-alt">Atölyemizde test edilmiş, en çok tercih edilen ürünlerimiz.</p>
        </div>
        <div class="row g-4">
{chr(10).join(cards)}
        </div>
        <div class="text-center mt-4">
          <a href="urunlerimiz.html" class="btn btn-primary btn-lg">
            Tüm Ürünlerimizi Görün <i class='bx bx-chevron-right ms-1'></i>
          </a>
        </div>
      </div>
    </section>"""


def _stats_strip():
    stats = [
        ("12400", "+", "Tamamlanan Baskı"),
        ("3150", "+", "Mutlu Müşteri"),
        ("41", "", "İlde Bayi Ağı"),
        ("850", "+", "Eğitim Alan Katılımcı"),
    ]
    items = "".join(
        f"""      <div class="col-6 col-lg-3">
        <div class="kt-saya reveal">
          <span class="kt-saya-sayi"><span data-count="{v}">0</span>{suffix}</span>
          <span class="kt-saya-etiket">{label}</span>
        </div>
      </div>"""
        for v, suffix, label in stats
    )
    return f"""    <!-- İstatistik şeridi -->
    <section class="kt-stats-strip" aria-label="3DTYS rakamları">
      <div class="container">
        <div class="row g-4">{items}</div>
        <p class="text-center mb-0 mt-4">
          <a href="rakamlarla-3dtys.html" class="kt-stats-link">Rakamlarla {BRAND} — grafiklerle inceleyin <i class='bx bx-bar-chart-alt-2 ms-1'></i></a>
        </p>
      </div>
    </section>"""




def index_body():
    return "\n".join([
        _hero(),
        _categories_strip_wrap(),
        _announcements(),
        _featured_products(),
        _stats_strip(),
    ])


def _categories_strip_wrap():
    return f"""    <!-- Ürün kategorileri -->
    <section class="kt-section">
      <div class="container">
        <div class="kt-section-head reveal">
          <span class="kt-section-etiket">ÜRÜNLERİMİZ</span>
          <h2 class="kt-section-baslik">Üç Kategori, Sonsuz Olasılık</h2>
        </div>
        <div class="row g-4">
{_categories_strip()}
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------------------
# HAKKIMIZDA
# ---------------------------------------------------------------------------
def hakkimizda_body():
    return f"""{P.page_header("Hakkımızda", "2021'de iki mühendisle başladık; bugün Türkiye'nin 41 ilinde kendi üretimimiz 3D yazıcı ve filamentlerle varız.",
                     crumb=[("index.html", "Ana Sayfa"), ("#", "Hakkımızda")])}
    <section class="kt-section">
      <div class="container">
        <div class="row align-items-center g-5">
          <div class="col-lg-6 reveal">
            <h2 class="kt-bolum-baslik">Kısa Hikâyemiz</h2>
            {"".join(f'<p class="kt-govde-metin">{par}</p>' for par in ABOUT_STORY)}
            <div class="d-flex flex-wrap gap-3 mt-4">
              <span class="kt-ozet-chip"><i class='bx bx-buildings me-1'></i>Kocaeli Teknopark</span>
              <span class="kt-ozet-chip"><i class='bx bx-group me-1'></i>38 kişilik ekip</span>
              <span class="kt-ozet-chip"><i class='bx bx-package me-1'></i>Yerli üretim</span>
            </div>
          </div>
          <div class="col-lg-6 reveal">
            <img src="{FOTO_ATOLYE}" alt="3DTYS atölyesinden örnek baskılar" class="img-fluid kt-yuvarlak-gorsel" />
          </div>
        </div>
      </div>
    </section>
    """


# ---------------------------------------------------------------------------
# MİSYON-VİZYON
# ---------------------------------------------------------------------------
def misyon_body():
    return f"""{P.page_header("Misyon & Vizyon", "Ne için var olduğumuz ve nereye katman katman ilerlediğimiz.",
                     crumb=[("index.html", "Ana Sayfa"), ("#", "Misyon-Vizyon")])}
    <section class="kt-section">
      <div class="container">
        <div class="row g-4">
          <div class="col-lg-6">
            <div class="card kt-mv-card kt-mv-misyon h-100 reveal">
              <div class="card-body p-4 p-lg-5">
                <div class="kt-mv-ikon"><i class='bx bx-target-lock'></i></div>
                <h2 class="kt-mv-baslik">Misyonumuz</h2>
                <p class="kt-mv-metin mb-0">{MISSION}</p>
              </div>
            </div>
          </div>
          <div class="col-lg-6">
            <div class="card kt-mv-card kt-mv-vizyon h-100 reveal">
              <div class="card-body p-4 p-lg-5">
                <div class="kt-mv-ikon"><i class='bx bx-globe'></i></div>
                <h2 class="kt-mv-baslik">Vizyonumuz</h2>
                <p class="kt-mv-metin mb-0">{VISION}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------------------
# ÜRÜN SAYFALARI
# ---------------------------------------------------------------------------

def urunlerimiz_body():
    cards = "\n".join(P.product_card(p) for p in PRODUCTS)
    return f"""{P.page_header("Ürünlerimiz", "Kendi atölyemizde ürettiğimiz ve test ettiğimiz 3D yazıcılar, filamentler ve aksesuarlar.",
                     crumb=[("index.html", "Ana Sayfa"), ("#", "Ürünlerimiz")])}
    <section class="kt-section">
      <div class="container">
        <div class="kt-section-head reveal">
          <span class="kt-section-etiket">KATALOG</span>
          <h2 class="kt-section-baslik">Tüm Ürünlerimiz</h2>
        </div>
        <div class="row g-4">
{cards}
        </div>
      </div>
    </section>"""


def category_body(cat):
    cards = "\n".join(P.product_card(p) for p in PRODUCTS if p["cat"] == cat["id"])
    return f"""{P.page_header(cat["title"], cat["desc"],
                     crumb=[("index.html", "Ana Sayfa"), ("urunlerimiz.html", "Ürünlerimiz"), ("#", cat["title"])])}
    <section class="kt-section">
      <div class="container">
        <div class="row g-4">
{cards}
        </div>
        <div class="row g-3 mt-5">
          <div class="col-md-4"><div class="kt-guven-chip reveal"><i class='bx bx-shield-quarter'></i> 2 yıl resmi garanti</div></div>
          <div class="col-md-4"><div class="kt-guven-chip reveal"><i class='bx bxs-truck'></i> 17.00'ye kadar aynı gün kargo</div></div>
          <div class="col-md-4"><div class="kt-guven-chip reveal"><i class='bx bx-support'></i> Türkçe canlı destek</div></div>
        </div>
      </div>
    </section>"""


def urun_detay_body(p):
    cat = next(c for c in CATEGORIES if c["id"] == p["cat"])
    indirim = ""
    if p["old_price"]:
        indirim = (f'<span class="kt-fiyat-eski">{tl(p["old_price"])}</span>'
                   f'<span class="badge rounded-pill bg-danger ms-2">%{round((1 - p["price"] / p["old_price"]) * 100)} indirim</span>')
    badge = f'<span class="badge rounded-pill bg-primary mb-2">{p["badge"]}</span>' if p["badge"] else ""
    hizli = "".join(
        f'<li class="list-group-item d-flex justify-content-between px-0 bg-transparent border-0"><span class="text-muted">{k}</span><span class="fw-semibold">{v}</span></li>'
        for k, v in p["specs"][:4]
    )
    specs_rows = "".join(
        f'          <tr><th scope="row" class="text-muted fw-normal">{k}</th><td class="fw-semibold">{v}</td></tr>'
        for k, v in p["specs"]
    )
    desc_html = "".join(f'<p class="kt-govde-metin">{par}</p>' for par in p["desc"])
    return f"""    <div class="container mt-4">
      <nav aria-label="Sayfa yolu">
        <ol class="breadcrumb kt-breadcrumb">
          <li class="breadcrumb-item"><a href="index.html">Ana Sayfa</a></li>
          <li class="breadcrumb-item"><a href="urunlerimiz.html">Ürünlerimiz</a></li>
          <li class="breadcrumb-item"><a href="{cat['slug']}.html">{cat['title']}</a></li>
          <li class="breadcrumb-item active" aria-current="page">{p['name']}</li>
        </ol>
      </nav>
    </div>
    <section class="kt-section pt-3">
      <div class="container">
        <div class="row g-5">
          <div class="col-lg-6 reveal">
            <div class="card kt-galeri">
              <img src="{urun_img(p['id'])}" class="card-img-top kt-galeri-ana" id="ktGaleriAna"
                   alt="{p['name']} ürün fotoğrafı" />
            </div>
            <div class="d-flex gap-3 mt-3">
              <button type="button" class="kt-thumb active" data-src="{urun_img(p['id'])}">
                <img src="{urun_img(p['id'])}" alt="Ürün fotoğrafı" />
              </button>
              <button type="button" class="kt-thumb" data-src="assets/img/katman/urun-{p['id']}.svg">
                <img src="assets/img/katman/urun-{p['id']}.svg" alt="Şematik ürün çizimi" />
              </button>
            </div>
          </div>
          <div class="col-lg-6 reveal">
            {badge}
            <small class="text-muted text-uppercase fw-semibold d-block">{p['cat_label']}</small>
            <h1 class="kt-urun-ad mt-1">{p['name']}</h1>
            <p class="kt-govde-metin mt-3">{p['short']}</p>
            <ul class="list-group kt-hizli-ozet my-4">{hizli}</ul>
            <div class="d-flex align-items-center flex-wrap gap-2 mb-4">
              <span class="kt-fiyat-buyuk">{tl(p['price'])}</span>
              {indirim}
            </div>
            <p class="text-muted small"><i class='bx bx-info-circle me-1'></i>Fiyatlara KDV dahildir. Kampanyalı fiyatlar stoklarla sınırlıdır.</p>
            <div class="d-flex flex-wrap gap-2">
              <button type="button" class="btn btn-primary btn-lg kt-sepet-btn" data-urun="{p['name']}">
                <i class='bx bx-cart me-1'></i>Sepete Ekle
              </button>
              <a href="iletisim.html" class="btn btn-outline-primary btn-lg">Bilgi / Teklif Al</a>
            </div>
            <div class="d-flex flex-wrap gap-3 mt-4 kt-guven-mini">
              <span><i class='bx bxs-truck'></i> Ücretsiz kargo (1.500₺+)</span>
              <span><i class='bx bx-shield-quarter'></i> 2 yıl garanti</span>
              <span><i class='bx bx-refresh'></i> 14 gün iade</span>
            </div>
          </div>
        </div>

        <!-- Sekmeler -->
        <div class="card mt-5 reveal">
          <div class="card-header">
            <ul class="nav nav-tabs card-header-tabs" role="tablist">
              <li class="nav-item" role="presentation">
                <button class="nav-link active" data-bs-toggle="tab" data-bs-target="#tab-aciklama" type="button" role="tab" aria-selected="true">Açıklama</button>
              </li>
              <li class="nav-item" role="presentation">
                <button class="nav-link" data-bs-toggle="tab" data-bs-target="#tab-ozellikler" type="button" role="tab" aria-selected="false">Teknik Özellikler</button>
              </li>
              <li class="nav-item" role="presentation">
                <button class="nav-link" data-bs-toggle="tab" data-bs-target="#tab-kargo" type="button" role="tab" aria-selected="false">Kargo & Garanti</button>
              </li>
            </ul>
          </div>
          <div class="card-body">
            <div class="tab-content">
              <div class="tab-pane fade show active" id="tab-aciklama" role="tabpanel">{desc_html}</div>
              <div class="tab-pane fade" id="tab-ozellikler" role="tabpanel">
                <table class="table kt-ozellik-tablo">
                  <tbody>
{specs_rows}
                  </tbody>
                </table>
              </div>
              <div class="tab-pane fade" id="tab-kargo" role="tabpanel">
                <p class="kt-govde-metin">Siparişleriniz 17.00'ye kadar aynı gün kargoya teslim edilir. 1.500 ₺ ve üzeri filament ve aksesuar siparişlerinde kargo ücretsizdir. Yazıcı siparişlerinde sigortalı taşıma ve ücretsiz kurulum eğitimi dahildir.</p>
                <p class="kt-govde-metin mb-0">Ürünlerimiz 2 yıl Türkiye geneli garantilidir. Teknik Servis Birimimiz arıza bildirimlerine 48 saat içinde döner; Kocaeli–İstanbul hattında yerinde servis sağlanır.</p>
              </div>
            </div>
          </div>
        </div>

      </div>
    </section>"""


# ---------------------------------------------------------------------------
# BİRİMLER
# ---------------------------------------------------------------------------
def birimlerimiz_body():
    cards = []
    for b in BIRIMLER:
        stats = "".join(
            f'<div class="col-4"><div class="kt-birim-sayi">{v}</div><div class="kt-birim-sayi-alt">{l}</div></div>'
            for v, l in b["stats"]
        )
        cards.append(f"""      <div class="col-lg-4">
        <div class="card kt-birim-card h-100 reveal">
          <div class="card-body p-4">
            <div class="kt-kat-ikon"><i class='bx {b['icon']}'></i></div>
            <h5 class="card-title">{b['title']}</h5>
            <p class="card-text text-muted">{b['short']}</p>
            <div class="row text-center my-3">{stats}</div>
            <a href="{b['slug']}.html" class="btn btn-outline-primary btn-sm w-100">Birimi İncele</a>
          </div>
        </div>
      </div>""")
    return f"""{P.page_header("Birimlerimiz", "Müşterilerimizi üç uzman birimimiz karşılar: satış, teknik servis ve atölye & eğitim.",
                     crumb=[("index.html", "Ana Sayfa"), ("#", "Birimlerimiz")])}
    <section class="kt-section">
      <div class="container">
        <div class="row g-4">{chr(10).join(cards)}</div>
      </div>
    </section>"""


def birim_body(b):
    stats = "".join(
        f"""      <div class="col-md-4">
        <div class="kt-saya reveal">
          <span class="kt-saya-sayi">{v}</span>
          <span class="kt-saya-etiket">{l}</span>
        </div>
      </div>"""
        for v, l in b["stats"]
    )
    paras = "".join(f'<p class="kt-govde-metin">{p}</p>' for p in b["body"])
    return f"""{P.page_header(b["title"], b["short"],
                     crumb=[("index.html", "Ana Sayfa"), ("birimlerimiz.html", "Birimlerimiz"), ("#", b["title"])])}
    <section class="kt-section">
      <div class="container">
        <div class="row align-items-center g-5">
          <div class="col-lg-7 reveal">
            <h2 class="kt-bolum-baslik">Ekibimizin İşleyişi</h2>
            {paras}
            <div class="d-flex flex-wrap gap-2 mt-4">
              <a href="iletisim.html" class="btn btn-primary"><i class='bx bx-phone-call me-1'></i>Bu Birime Ulaşın</a>
              <a href="duyurular.html" class="btn btn-outline-primary">Güncel Duyurular</a>
            </div>
          </div>
          <div class="col-lg-5 reveal">
            <div class="card kt-birim-ozet">
              <div class="card-body text-center p-4">
                <div class="kt-kat-ikon mx-auto"><i class='bx {b['icon']}'></i></div>
                <h5 class="card-title mt-3">{b['title']}</h5>
                <p class="text-muted small mb-0">{ADDRESS}</p>
              </div>
            </div>
          </div>
        </div>
        <div class="row g-4 mt-4">{stats}</div>
      </div>
    </section>"""


# ---------------------------------------------------------------------------
# DUYURULAR (tümü — en yeniden en eskiye)
# ---------------------------------------------------------------------------
def duyurular_body():
    cards = "\n".join(P.duyuru_card(d) for d in DUYURULAR)
    modals = "".join(P.duyuru_modal(d) for d in DUYURULAR)
    return f"""{P.page_header("Duyurular", "Tüm duyurular, fırsatlar ve kampanyalar — en yeniden en eskiye doğru sıralanmıştır.",
                     crumb=[("index.html", "Ana Sayfa"), ("#", "Duyurular")])}
    <section class="kt-section">
      <div class="container">
        <div class="row g-4" id="duyuruListesi">
{cards}
        </div>
        <p class="text-center text-muted mt-5 mb-0 reveal">
          <i class='bx bx-sort-down me-1'></i>Liste en yeniden en eskiye doğru sıralanmıştır.
        </p>
      </div>
{modals}
    </section>"""


# ---------------------------------------------------------------------------
# RAKAMLARLA KATMAN3D (istatistik + chart sayfası)
# ---------------------------------------------------------------------------
def rakamlarla_body():
    kpis = [
        ("bx-printer", "12400", "+", "Tamamlanan Baskı", "Atölye ve müşteri baskıları (2021–2026)"),
        ("bx-package", "847", "+", "Satılan Yazıcı", "K40, K20, P1 ve Photon ailesi"),
        ("bx-purchase-tag", "42", "", "Filament Rengi", "PLA+, PETG, ABS Pro ve TPU paleti"),
        ("bxs-graduation", "850", "+", "Atölye Katılımcısı", "Başlangıç ve ileri seviye eğitimler"),
    ]
    kpi_html = "".join(
        f"""      <div class="col-sm-6 col-lg-3">
        <div class="card kt-kpi reveal">
          <div class="card-body">
            <div class="d-flex align-items-center gap-3">
              <div class="kt-kpi-ikon"><i class='bx {icon}'></i></div>
              <div>
                <div class="kt-kpi-sayi"><span data-count="{v}">0</span>{suffix}</div>
                <div class="fw-semibold">{label}</div>
              </div>
            </div>
            <p class="text-muted small mb-0 mt-3">{note}</p>
          </div>
        </div>
      </div>"""
        for icon, v, suffix, label, note in kpis
    )
    return f"""{P.page_header("Rakamlarla 3DTYS", "Beş yıllık yolculuğumuzun grafiklerle anlatımı — satışlar, kategoriler, renkler ve eğitimler.",
                     crumb=[("index.html", "Ana Sayfa"), ("#", "Rakamlarla 3DTYS")])}
    <section class="kt-section">
      <div class="container">
        <div class="row g-4">{kpi_html}</div>

        <div class="row g-4 mt-4">
          <div class="col-lg-7">
            <div class="card h-100 reveal">
              <div class="card-header"><h5 class="mb-0"><i class='bx bx-trending-up me-1'></i>Yıllara Göre Yazıcı Satışı (adet)</h5></div>
              <div class="card-body"><div id="chart-satis" class="kt-chart"></div></div>
            </div>
          </div>
          <div class="col-lg-5">
            <div class="card h-100 reveal">
              <div class="card-header"><h5 class="mb-0"><i class='bx bx-pie-chart-alt-2 me-1'></i>Kategori Dağılımı (2026)</h5></div>
              <div class="card-body"><div id="chart-kategori" class="kt-chart"></div></div>
            </div>
          </div>
          <div class="col-lg-6">
            <div class="card h-100 reveal">
              <div class="card-header"><h5 class="mb-0"><i class='bx bx-palette me-1'></i>En Çok Satan Filament Renkleri (2026, spool)</h5></div>
              <div class="card-body"><div id="chart-renk" class="kt-chart"></div></div>
            </div>
          </div>
          <div class="col-lg-6">
            <div class="card h-100 reveal">
              <div class="card-header"><h5 class="mb-0"><i class='bx bxs-graduation me-1'></i>Atölye Katılımcı Trendi (kişi)</h5></div>
              <div class="card-body"><div id="chart-atolye" class="kt-chart"></div></div>
            </div>
          </div>
        </div>

        </div>

        <p class="text-center text-muted small mt-4 reveal">
          <i class='bx bx-info-circle me-1'></i>
          Bu sayfadaki veriler TBL303 Web Tasarımı projesi için kurgulanmış örnek verilerdir.
        </p>
      </div>
    </section>"""


# ---------------------------------------------------------------------------
# İLETİŞİM
# ---------------------------------------------------------------------------
def iletisim_body():
    cards = "".join(
        f"""      <div class="col-sm-6">
        <div class="card kt-iletisim-card h-100 reveal">
          <div class="card-body">
            <div class="kt-iletisim-ikon"><i class='bx {icon}'></i></div>
            <h6 class="fw-semibold mb-1">{baslik}</h6>
            <p class="text-muted small mb-0">{metin}</p>
          </div>
        </div>
      </div>"""
        for icon, baslik, metin in CONTACT_CARDS
    )
    return f"""{P.page_header("İletişim", "Bize yazın, arayın veya showroom'umuza uğrayın — ekibimiz en kısa sürede döner.",
                     crumb=[("index.html", "Ana Sayfa"), ("#", "İletişim")])}
    <section class="kt-section">
      <div class="container">
        <div class="row g-5">
          <div class="col-lg-7 reveal">
            <div class="card kt-form-card">
              <div class="card-body p-4 p-lg-5">
                <h2 class="kt-bolum-baslik mb-1">Şikayet ve Öneri Formu</h2>
                <p class="text-muted small mb-4">
                  Bu formu doldurduğunuzda mesajınız müşteri ilişkileri temsilcimize ({CRM_EMAIL}) e-posta ile iletilir.
                </p>
                <div class="alert alert-success d-none" id="formBasarili" role="alert">
                  <i class='bx bx-check-circle me-1'></i>
                  Mesajınız alındı! Müşteri ilişkileri temsilcimize iletildi — en geç 1 iş günü içinde dönüş yapılacaktır.
                </div>
                <form id="sikayetForm" class="kt-form" novalidate>
                  <div class="row g-3">
                    <div class="col-md-6">
                      <label for="fAd" class="form-label">Ad Soyad <span class="text-danger">*</span></label>
                      <input type="text" class="form-control" id="fAd" name="ad" required placeholder="Adınız ve soyadınız" />
                      <div class="invalid-feedback">Lütfen adınızı ve soyadınızı yazın.</div>
                    </div>
                    <div class="col-md-6">
                      <label for="fEposta" class="form-label">E-posta <span class="text-danger">*</span></label>
                      <input type="email" class="form-control" id="fEposta" name="eposta" required placeholder="ornek@eposta.com" />
                      <div class="invalid-feedback">Geçerli bir e-posta adresi girin.</div>
                    </div>
                    <div class="col-12">
                      <label for="fKonu" class="form-label">Konu Başlığı <span class="text-danger">*</span></label>
                      <input type="text" class="form-control" id="fKonu" name="konu" required placeholder="Mesajınızın konusu" />
                      <div class="invalid-feedback">Lütfen bir konu başlığı yazın.</div>
                    </div>
                    <div class="col-12">
                      <label for="fMesaj" class="form-label">Mesajınız <span class="text-danger">*</span></label>
                      <textarea class="form-control" id="fMesaj" name="mesaj" rows="5" required placeholder="Şikayet veya önerinizi buraya yazın..."></textarea>
                      <div class="invalid-feedback">Lütfen mesajınızı yazın.</div>
                    </div>
                    <div class="col-12 d-flex flex-wrap gap-2 align-items-center">
                      <button type="submit" class="btn btn-primary btn-lg">
                        <i class='bx bx-send me-1'></i>Formu Gönder
                      </button>
                    </div>
                  </div>
                </form>
              </div>
            </div>
          </div>
          <div class="col-lg-5">
            <div class="row g-3">{cards}</div>
          </div>
        </div>

        <!-- Google Harita -->
        <div class="card mt-5 reveal">
          <div class="card-header"><h5 class="mb-0"><i class='bx bx-map me-1'></i>Konumumuz — Google Haritalar</h5></div>
          <div class="card-body p-0">
            <iframe
              class="kt-harita"
              src="https://www.google.com/maps?q=Kocaeli%20%C3%9Cniversitesi%20Teknoloji%20Fak%C3%BCltesi&output=embed"
              title="3DTYS konumu — Kocaeli Üniversitesi Teknoloji Fakültesi"
              loading="lazy"
              allowfullscreen
              referrerpolicy="no-referrer-when-downgrade"></iframe>
          </div>
          <div class="card-footer text-muted small">
            <i class='bx bx-directions me-1'></i>
            {ADDRESS} — haritada açmak için
            <a href="https://www.google.com/maps/search/?api=1&query=Kocaeli+Universitesi+Teknoloji+Fakultesi" target="_blank" rel="noopener">buraya tıklayın</a>.
          </div>
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------------------
# SAYFA HARİTASI: slug -> (dosya adı, başlık, meta açıklama, aktif menü, gövde fn)
# ---------------------------------------------------------------------------
def build_pages():
    pages = {}
    pages["index"] = ("index.html", f"{BRAND} — 3D Yazıcı ve Filament | {BRAND}",
                      "3DTYS: Kocaeli merkezli 3D yazıcı ve filament üreticisi. FDM ve rezin yazıcılar, 42 renk filament, aksesuar ve Türkiye geneli servis.",
                      "anasayfa", index_body())
    pages["hakkimizda"] = ("hakkimizda.html", f"Hakkımızda | {BRAND}",
                           "3DTYS'nin hikâyesi: 2021'den bugüne katman katman büyüyen yerli 3D baskı markası.",
                           "hakkimizda", hakkimizda_body())
    pages["misyon"] = ("misyon-vizyon.html", f"Misyon-Vizyon | {BRAND}",
                       "3DTYS'nin misyonu ve vizyonu: 3D baskıyı herkese taşımak.",
                       "misyon", misyon_body())
    pages["urunlerimiz"] = ("urunlerimiz.html", f"Ürünlerimiz | {BRAND}",
                            "Tüm 3DTYS ürünleri: 3D yazıcılar, filamentler ve aksesuarlar.",
                            "urunler", urunlerimiz_body())
    for cat in CATEGORIES:
        pages["cat-" + cat["id"]] = (f"{cat['slug']}.html", f"{cat['title']} | {BRAND}",
                                     cat["desc"], "urunler", category_body(cat))
    for p in PRODUCTS:
        pages["urun-" + p["id"]] = (f"urun-{p['id']}.html", f"{p['name']} | {BRAND}",
                                    p["short"], "urunler", urun_detay_body(p))
    pages["birimler"] = ("birimlerimiz.html", f"Birimlerimiz | {BRAND}",
                         "3DTYS satış, teknik servis ve atölye & eğitim birimleri.",
                         "birimler", birimlerimiz_body())
    for b in BIRIMLER:
        pages["birim-" + b["id"]] = (f"{b['slug']}.html", f"{b['title']} | {BRAND}",
                                     b["short"], "birimler", birim_body(b))
    pages["duyurular"] = ("duyurular.html", f"Duyurular | {BRAND}",
                          "Tüm 3DTYS duyuruları ve kampanyaları, en yeniden en eskiye.",
                          "duyurular", duyurular_body())
    pages["rakamlarla"] = ("rakamlarla-3dtys.html", f"Rakamlarla {BRAND} | {BRAND}",
                           "3DTYS'nin satış, ürün ve eğitim istatistikleri grafiklerle.",
                           "rakamlarla", rakamlarla_body(),
                           ("assets/vendor/libs/apex-charts/apexcharts.js", "assets/js/katman-charts.js"))
    pages["iletisim"] = ("iletisim.html", f"İletişim | {BRAND}",
                         "3DTYS iletişim bilgileri, şikayet ve öneri formu, Google Haritalar konumu.",
                         "iletisim", iletisim_body())
    return pages
