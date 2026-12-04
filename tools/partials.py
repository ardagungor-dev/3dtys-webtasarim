# -*- coding: utf-8 -*-
"""Ortak HTML parçaları: head, public navbar/footer, admin kabuğu, kart üreticileri."""
from content import (BRAND, TAGLINE, ADDRESS, PHONE, EMAIL, HOURS, SOCIALS,
                     DESIGNER, CATEGORIES, DUYURULAR, tr_date, urun_img)

PUBLIC_CSS = (
    'assets/vendor/fonts/iconify-icons.css', 'assets/vendor/css/core.css', 'assets/css/katman.css'
)

TIPI_BADGE = {
    "kampanya": "bg-label-danger",
    "ürün": "bg-label-primary",
    "etkinlik": "bg-label-info",
    "servis": "bg-label-warning",
    "duyuru": "bg-label-success",
    "kurumsal": "bg-label-secondary",
}
EK_EXT = {"pdf": "PDF", "word": "DOC", "img": "JPG"}


# ---------------------------------------------------------------------------
# HEAD
# ---------------------------------------------------------------------------
def head(title, desc, prefix="", extra_css=""):
    css = "\n".join(f'    <link rel="stylesheet" href="{prefix}{c}" />' for c in PUBLIC_CSS)
    if extra_css:
        css += "\n" + "\n".join(f'    <link rel="stylesheet" href="{prefix}{c}" />' for c in extra_css)
    return f"""  <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <link rel="icon" type="image/svg+xml" href="{prefix}assets/img/katman/favicon.svg" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@300;400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet" />
{css}
    <noscript><style>.reveal{{opacity:1 !important;transform:none !important}}</style></noscript>"""


# ---------------------------------------------------------------------------
# PUBLIC NAVBAR — tüm sayfalarda aynı (ister: header tutarlılığı)
# ---------------------------------------------------------------------------
NAV_ITEMS = [
    ("anasayfa", "index.html", "Ana Sayfa", None),
    ("urunler", None, "Ürünlerimiz", [
        ("urunlerimiz", "urunlerimiz.html", "Tüm Ürünlerimiz"),
        ("cat-yazici", "urunler-3d-yazicilar.html", "3D Yazıcılar"),
        ("cat-filament", "urunler-filamentler.html", "Filamentler"),
        ("cat-aksesuar", "urunler-aksesuarlar.html", "Aksesuarlar & Parçalar"),
    ]),
    ("birimler", None, "Birimlerimiz", [
        ("birimler", "birimlerimiz.html", "Tüm Birimler"),
        ("birim-satis", "birim-satis.html", "Satış Birimi"),
        ("birim-servis", "birim-teknik-servis.html", "Teknik Servis Birimi"),
        ("birim-atolye", "birim-atolye.html", "Atölye & Eğitim Birimi"),
    ]),
    ("hakkimizda", "hakkimizda.html", "Hakkımızda", None),
    ("misyon", "misyon-vizyon.html", "Misyon-Vizyon", None),
    ("rakamlarla", "rakamlarla-3dtys.html", "Rakamlarla 3DTYS", None),
    ("iletisim", "iletisim.html", "İletişim", None),
]


def public_nav(active="anasayfa"):
    from svggen import logo_inline
    logo = logo_inline("kt-logo")
    items = []
    for key, href, label, subs in NAV_ITEMS:
        if subs:
            sub_html = "".join(
                f'<li><a class="dropdown-item{ " active" if s_key == active else "" }" '
                f'href="{s_href}" aria-current="{"page" if s_key == active else "false"}">{s_label}</a></li>'
                for s_key, s_href, s_label in subs
            )
            is_open = key == active or any(sk == active for sk, _, _ in subs)
            items.append(f"""      <li class="nav-item dropdown">
        <a class="nav-link dropdown-toggle{' active' if is_open else ''}" href="#" role="button"
           data-bs-toggle="dropdown" aria-expanded="false">{label}</a>
        <ul class="dropdown-menu">
{sub_html}
        </ul>
      </li>""")
        else:
            cur = "page" if key == active else "false"
            items.append(
                f'      <li class="nav-item"><a class="nav-link{" active" if key == active else ""}" '
                f'href="{href}" aria-current="{cur}">{label}</a></li>'
            )
    items_html = "\n".join(items)
    return f"""<a class="skip-link" href="#icerik">İçeriğe geç</a>
<nav class="navbar navbar-expand-lg kt-nav sticky-top" aria-label="Ana menü">
  <div class="container">
    <a class="navbar-brand d-flex align-items-center gap-2" href="index.html">
      {logo}<span class="kt-brand-text">{BRAND}</span>
    </a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#anaMenu"
            aria-controls="anaMenu" aria-expanded="false" aria-label="Menüyü aç/kapat">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="anaMenu">
      <ul class="navbar-nav mx-auto mb-2 mb-lg-0">
{items_html}
      </ul>
      <a href="yonetim/giris.html" class="btn kt-btn-ghost btn-sm d-none d-lg-inline-flex">
        <i class='bx bx-lock-alt me-1'></i>Yönetim Paneli
      </a>
    </div>
  </div>
</nav>"""


# ---------------------------------------------------------------------------
# PUBLIC FOOTER — tüm sayfalarda aynı (ister: footer tutarlılığı)
# ---------------------------------------------------------------------------
def public_footer():
    from svggen import logo_inline
    logo = logo_inline("kt-logo")
    socials = "".join(
        f'<a href="{href}" class="kt-social" aria-label="{label}" title="{label}">'
        f"<i class='bx {icon}'></i></a>"
        for icon, label, href in SOCIALS
    )
    return f"""<footer class="kt-footer" aria-label="Site alt bilgisi">
  <div class="container">
    <div class="row g-4">
      <div class="col-lg-4 col-md-6">
        <a class="d-inline-flex align-items-center gap-2 mb-3 kt-footer-brand" href="index.html">
          {logo}<span>{BRAND}</span>
        </a>
        <p class="kt-footer-desc">
          2021'den bu yana Kocaeli'de kendi 3D yazıcılarımızı ve filamentlerimizi üretiyor,
          atölye eğitimleri ve Türkiye geneli servis ağımızla 3D baskıyı herkese taşıyoruz. {TAGLINE}.
        </p>
        <div class="d-flex gap-2 mt-3">{socials}</div>
      </div>
      <div class="col-lg-2 col-md-6 col-6">
        <h6 class="kt-footer-title">Kurumsal</h6>
        <ul class="kt-footer-links">
          <li><a href="hakkimizda.html">Hakkımızda</a></li>
          <li><a href="misyon-vizyon.html">Misyon-Vizyon</a></li>
          <li><a href="birimlerimiz.html">Birimlerimiz</a></li>
          <li><a href="duyurular.html">Duyurular</a></li>
          <li><a href="iletisim.html">İletişim</a></li>
        </ul>
      </div>
      <div class="col-lg-3 col-md-6 col-6">
        <h6 class="kt-footer-title">Ürünlerimiz</h6>
        <ul class="kt-footer-links">
          <li><a href="urunlerimiz.html">Tüm Ürünlerimiz</a></li>
          <li><a href="urunler-3d-yazicilar.html">3D Yazıcılar</a></li>
          <li><a href="urunler-filamentler.html">Filamentler</a></li>
          <li><a href="urunler-aksesuarlar.html">Aksesuarlar & Parçalar</a></li>
          <li><a href="rakamlarla-3dtys.html">Rakamlarla {BRAND}</a></li>
        </ul>
      </div>
      <div class="col-lg-3 col-md-6">
        <h6 class="kt-footer-title">İletişim</h6>
        <ul class="kt-footer-contact">
          <li><i class='bx bx-map'></i><span>{ADDRESS}</span></li>
          <li><i class='bx bx-phone-call'></i><span>{PHONE}</span></li>
          <li><i class='bx bx-envelope'></i><span>{EMAIL}</span></li>
          <li><i class='bx bx-time-five'></i><span>{HOURS}</span></li>
        </ul>
      </div>
    </div>
    <hr class="kt-footer-hr" />
    <div class="kt-footer-bottom">
      <span>© <span class="kt-year">2026</span> {BRAND} Teknoloji A.Ş. — Tüm hakları saklıdır.</span>
      <span class="kt-designer">Tasarım: {DESIGNER}</span>
      <span class="kt-template-credit">
        Şablon: <a href="https://themeselection.com/item/sneat-dashboard-free-bootstrap/" target="_blank" rel="noopener">Sneat — ThemeSelection</a>
      </span>
    </div>
  </div>
</footer>"""


def public_scripts(prefix="", extra_js=()):
    satirlar = [
        f'    <script src="{prefix}assets/vendor/libs/popper/popper.js"></script>',
        f'    <script src="{prefix}assets/vendor/js/bootstrap.js"></script>',
        f'    <script src="{prefix}assets/js/katman.js"></script>',
    ]
    if extra_js:
        satirlar = [f'    <script src="{prefix}{src}"></script>' for src in extra_js] + satirlar
    return "\n".join(satirlar)


def render_public_page(title, desc, active, body, prefix="", extra_css="", extra_js=()):
    return f"""<!doctype html>
<html lang="tr">
<head>
{head(title, desc, prefix, extra_css)}
  </head>
<body>
{public_nav(active)}
  <main id="icerik">
{body}
  </main>
{public_footer()}
{public_scripts(prefix, extra_js)}
  </body>
</html>
"""


# ---------------------------------------------------------------------------
# ORTAK BİLEŞENLER
# ---------------------------------------------------------------------------
def badge_for_tipi(tipi):
    return TIPI_BADGE.get(tipi, "bg-label-secondary")


def attachment_chips(attachments):
    chips = []
    for name, kind in attachments:
        ext = EK_EXT.get(kind, "DOS")
        chips.append(
            f'<span class="kt-ek-chip"><i class="bx bx-file-blank me-1"></i>{name}'
            f'<span class="kt-ek-ext">{ext}</span></span>'
        )
    return "".join(chips)


def duyuru_modal(d, prefix=""):
    tipi_b = badge_for_tipi(d["type"])
    chips = attachment_chips(d["attachments"])
    return f"""
<!-- Duyuru modalı: {d['title']} -->
<div class="modal fade" id="m-{d['id']}" tabindex="-1" aria-labelledby="m-{d['id']}-b" aria-hidden="true">
  <div class="modal-dialog modal-dialog-centered modal-lg">
    <div class="modal-content">
      <div class="modal-header">
        <h5 class="modal-title" id="m-{d['id']}-b">{d['title']}</h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Kapat"></button>
      </div>
      <div class="modal-body">
        <div class="d-flex flex-wrap gap-2 mb-3">
          <span class="badge rounded-pill {tipi_b} text-capitalize">{d['type']}</span>
          <span class="badge rounded-pill bg-label-dark"><i class="bx bx-calendar me-1"></i>{tr_date(d['date'])}</span>
        </div>
        <p class="mb-2">{d['body']}</p>
        <h6 class="mt-4 mb-2"><i class='bx bx-paperclip me-1'></i>Ek Dosyalar</h6>
        <div class="d-flex flex-wrap gap-2">{chips}</div>
      </div>
      <div class="modal-footer">
        <a href="{prefix}duyurular.html" class="btn btn-outline-primary btn-sm">Tüm Duyurular</a>
        <button type="button" class="btn btn-primary btn-sm" data-bs-dismiss="modal">Kapat</button>
      </div>
    </div>
  </div>
</div>"""


def duyuru_card(d, prefix=""):
    tipi_b = badge_for_tipi(d["type"])
    return f"""      <div class="col-md-6 col-xl-4" data-duyuru-tipi="{d['type']}">
        <article class="card kt-duyuru-card h-100 reveal">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center mb-2">
              <span class="badge rounded-pill {tipi_b} text-capitalize">{d['type']}</span>
              <small class="text-muted"><i class='bx bx-calendar me-1'></i>{tr_date(d['date'])}</small>
            </div>
            <h5 class="card-title mb-2">{d['title']}</h5>
            <p class="card-text text-muted mb-3">{d['summary']}</p>
            <button type="button" class="btn btn-outline-primary btn-sm" data-bs-toggle="modal"
                    data-bs-target="#m-{d['id']}">
              Detayları Gör <i class='bx bx-right-arrow-alt ms-1'></i>
            </button>
          </div>
        </article>
      </div>"""


def product_card(p, prefix="", cols="col-sm-6 col-lg-3"):
    badge = (
        f'<span class="badge rounded-pill bg-primary kt-urun-badge">{p["badge"]}</span>'
        if p["badge"] else ""
    )
    indirim = (
        f'<span class="kt-indirim">%{round((1 - p["price"] / p["old_price"]) * 100)} indirim</span>'
        if p["old_price"] else ""
    )
    from content import tl
    return f"""        <div class="{cols}">
          <article class="card kt-urun-card h-100 reveal">
            <a href="{prefix}urun-{p['id']}.html" class="kt-urun-img-wrap" aria-label="{p['name']} detay sayfası">
              <img src="{urun_img(p['id'], prefix)}" class="kt-urun-img" alt="{p['name']} görseli" loading="lazy" />
              {badge}
            </a>
            <div class="card-body d-flex flex-column">
              <small class="text-muted text-uppercase fw-semibold kt-urun-kat">{p['cat_label']}</small>
              <h5 class="card-title mt-1 mb-2"><a href="{prefix}urun-{p['id']}.html" class="kt-urun-baslik">{p['name']}</a></h5>
              <p class="card-text text-muted small flex-grow-1">{p['short']}</p>
              <div class="d-flex align-items-center justify-content-between mt-2">
                <div>
                  {indirim}
                  <span class="kt-fiyat">{tl(p['price'])}</span>
                  {'<del class="text-muted small ms-1">' + tl(p['old_price']) + '</del>' if p['old_price'] else ''}
                </div>
              </div>
              <a href="{prefix}urun-{p['id']}.html" class="btn btn-primary w-100 mt-3">
                <i class='bx bx-show-alt me-1'></i>Ürünü İncele
              </a>
            </div>
          </article>
        </div>"""


def page_header(baslik, alt=None, crumb=None):
    """Sayfa üstü başlık bandı + breadcrumb"""
    crumbs = ""
    if crumb:
        crumbs = '<nav aria-label="Sayfa yolu"><ol class="breadcrumb kt-breadcrumb">'
        for i, (href, label) in enumerate(crumb):
            if i == len(crumb) - 1:
                crumbs += f'<li class="breadcrumb-item active" aria-current="page">{label}</li>'
            else:
                crumbs += f'<li class="breadcrumb-item"><a href="{href}">{label}</a></li>'
        crumbs += "</ol></nav>"
    alt_html = f'<p class="kt-ph-desc mb-0 mt-2">{alt}</p>' if alt else ""
    return f"""    <section class="kt-page-header reveal">
      <div class="container">
        {crumbs}
        <h1 class="kt-ph-baslik">{baslik}</h1>
        {alt_html}
      </div>
    </section>"""


# ---------------------------------------------------------------------------
# ADMIN KABUĞU (yonetim/) — Sneat layout, server-side kod yok
# ---------------------------------------------------------------------------
ADMIN_MENU = [
    ("index", "index.html", "bx-home-smile", "Gösterge Paneli", None),
    ("urunler", "urunler.html", "bx-package", "Ürün Yönetimi", None),
    ("duyurular", "duyurular.html", "bx-megaphone", "Duyuru Yönetimi", "3"),
    ("mesajlar", "mesajlar.html", "bx-envelope", "Mesaj Kutusu", "6"),
    ("ayarlar", "ayarlar.html", "bx-cog", "Site Ayarları", None),
]


def admin_head(title, prefix="../", extra_css=()):
    css = ["../assets/vendor/fonts/iconify-icons.css", "../assets/vendor/css/core.css",
           "../assets/vendor/libs/perfect-scrollbar/perfect-scrollbar.css",
           "../assets/vendor/css/pages/page-auth.css", "../assets/css/katman.css"]
    css = [c for c in css if c != "../assets/vendor/css/pages/page-auth.css"] + list(extra_css)
    css_html = "\n".join(f'    <link rel="stylesheet" href="{c}" />' for c in css)
    return f"""  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <link rel="icon" type="image/svg+xml" href="../assets/img/katman/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
{css_html}
    <!-- Helpers -->
    <script src="../assets/vendor/js/helpers.js"></script>
    <script src="../assets/js/config.js"></script>"""


def admin_sidebar(active):
    from svggen import logo_inline
    logo = logo_inline("kt-logo")
    items = []
    for key, href, icon, label, badge in ADMIN_MENU:
        is_active = " active open" if key == active else ""
        badge_html = (
            f'<span class="badge rounded-pill bg-danger ms-auto">{badge}</span>' if badge else ""
        )
        items.append(f"""          <li class="menu-item{is_active}">
            <a href="{href}" class="menu-link">
              <i class="menu-icon tf-icons bx {icon}"></i>
              <div class="text-truncate" data-i18n="{label}">{label}</div>
              {badge_html}
            </a>
          </li>""")
    items_html = "\n".join(items)
    return f"""        <aside id="layout-menu" class="layout-menu menu-vertical menu bg-menu-theme">
          <div class="app-brand demo">
            <a href="index.html" class="app-brand-link">
              <span class="app-brand-logo demo kt-brand-mark">{logo}</span>
              <span class="app-brand-text demo menu-text fw-bold ms-2">{BRAND} Panel</span>
            </a>
            <a href="javascript:void(0);" class="layout-menu-toggle menu-link text-large ms-auto">
              <i class="bx bx-chevron-left d-block d-xl-none align-middle"></i>
            </a>
          </div>
          <div class="menu-divider mt-0"></div>
          <div class="menu-inner-shadow"></div>
          <ul class="menu-inner py-1">
{items_html}
            <li class="menu-header mt-3"><span class="menu-header-text">Site</span></li>
            <li class="menu-item">
              <a href="../index.html" class="menu-link" target="_blank">
                <i class="menu-icon tf-icons bx bx-monitor"></i>
                <div class="text-truncate">Siteyi Görüntüle</div>
              </a>
            </li>
            <li class="menu-item">
              <a href="giris.html" class="menu-link">
                <i class="menu-icon tf-icons bx bx-log-out"></i>
                <div class="text-truncate">Çıkış</div>
              </a>
            </li>
          </ul>
        </aside>"""


def admin_navbar():
    return """        <nav class="layout-navbar container-xxl navbar navbar-expand-xl navbar-detached align-items-center bg-navbar-theme" id="layout-navbar">
          <div class="layout-menu-toggle navbar-nav align-items-xl-center me-3 me-xl-0 d-xl-none">
            <a class="nav-item nav-link px-0 me-xl-4" href="javascript:void(0)" aria-label="Menüyü aç/kapat">
              <i class="bx bx-menu bx-sm"></i>
            </a>
          </div>
          <div class="navbar-nav-right d-flex align-items-center" id="navbar-collapse">
            <div class="navbar-nav align-items-center">
              <div class="nav-item d-flex align-items-center">
                <i class="bx bx-search fs-4 lh-0"></i>
                <input type="text" class="form-control border-0 shadow-none ps-1 ps-sm-2" placeholder="Panelde ara..."
                       aria-label="Panelde ara..." />
              </div>
            </div>
            <ul class="navbar-nav flex-row align-items-center ms-auto">
              <li class="nav-item dropdown">
                <a class="nav-link dropdown-toggle hide-arrow p-0" href="javascript:void(0);" data-bs-toggle="dropdown" aria-expanded="false">
                  <span class="position-relative d-inline-block">
                    <i class="bx bx-bell bx-md"></i>
                    <span class="badge rounded-pill badge-notifications badge-notifications-dot bg-danger"></span>
                  </span>
                </a>
                <ul class="dropdown-menu dropdown-menu-end">
                  <li><h6 class="dropdown-header">Bildirimler</h6></li>
                  <li><a class="dropdown-item" href="mesajlar.html">6 yeni müşteri mesajı</a></li>
                  <li><a class="dropdown-item" href="urunler.html">3 üründe stok kritik</a></li>
                  <li><a class="dropdown-item" href="duyurular.html">1 duyuru taslakta bekliyor</a></li>
                </ul>
              </li>
              <li class="nav-item dropdown ms-3">
                <a class="nav-link dropdown-toggle hide-arrow p-0 d-flex align-items-center gap-2" href="javascript:void(0);" data-bs-toggle="dropdown" aria-expanded="false">
                  <span class="avatar avatar-sm bg-label-primary"><span class="avatar-initial rounded-circle bg-label-primary">YÖ</span></span>
                  <span class="d-none d-xl-inline">Yönetici</span>
                </a>
                <ul class="dropdown-menu dropdown-menu-end">
                  <li><a class="dropdown-item" href="ayarlar.html"><i class="bx bx-user me-2"></i>Profilim</a></li>
                  <li><a class="dropdown-item" href="ayarlar.html"><i class="bx bx-cog me-2"></i>Ayarlar</a></li>
                  <li><hr class="dropdown-divider" /></li>
                  <li><a class="dropdown-item" href="giris.html"><i class="bx bx-log-out me-2"></i>Çıkış</a></li>
                </ul>
              </li>
            </ul>
          </div>
        </nav>"""


def admin_footer():
    return """            <footer class="content-footer footer bg-footer-theme">
              <div class="container-xxl footer-container d-flex align-items-center justify-content-between py-4 flex-md-row flex-column">
                <div class="mb-2 mb-md-0">
                  © <span class="kt-year">2026</span> 3DTYS — Yönetim Paneli (TBL303 projesi), made with ❤️ by
                  <a href="https://themeselection.com" target="_blank" class="footer-link">ThemeSelection</a>
                </div>
                <div class="d-none d-lg-inline-block">
                  <a href="../index.html" class="footer-link me-4" target="_blank">Siteyi Görüntüle</a>
                  <a href="https://themeselection.com/license/" class="footer-link" target="_blank">License</a>
                </div>
              </div>
            </footer>"""


def admin_scripts(apex=False):
    vendor = """    <script src="../assets/vendor/libs/popper/popper.js"></script>
    <script src="../assets/vendor/js/bootstrap.js"></script>
    <script src="../assets/vendor/libs/perfect-scrollbar/perfect-scrollbar.js"></script>
    <script src="../assets/vendor/js/menu.js"></script>"""
    apex_html = '\n    <script src="../assets/vendor/libs/apex-charts/apexcharts.js"></script>' if apex else ""
    return f"""{vendor}{apex_html}
    <script src="../assets/js/main.js"></script>
    <script src="../assets/js/katman-admin.js"></script>"""


def render_admin_page(title, active, body, apex=False):
    return f"""<!doctype html>

<html
  lang="tr"
  class="light-style layout-menu-fixed layout-compact"
  data-assets-path="../assets/"
  data-template="vertical-menu-template-free">
  <head>
{admin_head(title)}
  </head>

  <body>
    <!-- Layout wrapper -->
    <div class="layout-wrapper layout-content-navbar">
      <div class="layout-container">
{admin_sidebar(active)}

        <!-- Layout page -->
        <div class="layout-page">
{admin_navbar()}

          <!-- Content wrapper -->
          <div class="content-wrapper">
            <!-- Content -->
            <div class="container-xxl flex-grow-1 container-p-y">
{body}
            </div>
            <!-- / Content -->
{admin_footer()}
            <div class="content-backdrop fade"></div>
          </div>
          <!-- Content wrapper -->
        </div>
        <!-- / Layout page -->
      </div>

      <!-- Overlay -->
      <div class="layout-overlay layout-menu-toggle"></div>
    </div>
    <!-- / Layout wrapper -->
{admin_scripts(apex)}
  </body>
</html>
"""
