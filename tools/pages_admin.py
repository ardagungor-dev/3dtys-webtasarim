# -*- coding: utf-8 -*-
"""Arka yüz (yonetim/) sayfa gövdeleri — veri girişine uygun tasarım, sunucu kodu yok."""
from content import PRODUCTS, DUYURULAR, tl, tr_date
import partials as P

MESAJLAR = [
    ("m1", "Elif Kaya", "elif.kaya@ornek.com", "K40 Pro kurulum randevusu", "2026-12-03", "yeni",
     "Merhaba, dün aldığım K40 Pro'nun kurulum eğitimi için randevu almak istiyorum. Hafta içi akşam saatleri uygun olur mu?"),
    ("m2", "Murat Demir", "murat.demir@ornek.com", "PETG baskıda tabaka ayrılması", "2026-12-02", "yeni",
     "PETG ile büyük parçalarda tabakalar ayrılıyor. Kabin ısısını 60 derece yaptım ama hala sorun var. Öneriniz nedir?"),
    ("m3", "Zeynep Arslan", "zeynep@okul.k12.tr", "Okulumuza 2 yazıcı teklifi", "2026-11-30", "okundu",
     "Okulumuzun robotik kulübü için 2 adet K20 Mini ve 10 spool PLA+ teklifi almak istiyoruz. Edu indirimi uygulanır mı?"),
    ("m4", "Ahmet Şen", "ahmetsen@ornek.com", "Atölye kaydı faturası", "2026-11-28", "okundu",
     "Aralık atölyesine kayıt oldum, faturamı e-posta ile alabilir miyim?"),
    ("m5", "Selin Yıldız", "selin.yildiz@ornek.com", "PEI plaka uyumluluğu", "2026-11-25", "cozuldu",
     "2022 model başka marka yazıcım var, 220x220 PEI plaka uyumlu olur mu? Teşekkürler, sorunum çözüldü."),
    ("m6", "Burak Çelik", "burak@bayi.com", "Bayi siparişinde fiyat listesi", "2026-11-20", "cozuldu",
     "Yeni dönem bayi fiyat listesini paylaşabilir misiniz? Teşekkürler."),
]

DURUM_BADGE = {"yeni": "bg-label-danger", "okundu": "bg-label-warning", "cozuldu": "bg-label-success"}


def _page_head(baslik, alt, islem_html=""):
    return f"""              <div class="d-flex flex-wrap justify-content-between align-items-center mb-4">
                <div>
                  <h4 class="py-3 mb-1"><span class="text-muted fw-light">Yönetim /</span> {baslik}</h4>
                  <p class="text-muted mb-0">{alt}</p>
                </div>
                <div class="d-flex gap-2">{islem_html}</div>
              </div>"""


# ---------------------------------------------------------------------------
# GÖSTERGE PANELİ
# ---------------------------------------------------------------------------
def _kpi_row():
    kpis = [
        ("bx-cart", "bg-label-primary", "14", "Bugünkü Sipariş", "%18.2 geçen haftaya göre", "text-success"),
        ("bx-dollar-circle", "bg-label-success", "186.400 ₺", "Aylık Ciro", "+%12.4 geçen aya göre", "text-success"),
        ("bx-envelope", "bg-label-warning", "6", "Bekleyen Mesaj", "3 tanesi bugün geldi", "text-muted"),
        ("bx-error", "bg-label-danger", "3", "Kritik Stok", "TPU ve nozul seti azaldı", "text-danger"),
    ]
    cards = []
    for icon, renk, sayi, label, note, note_renk in kpis:
        cards.append(f"""                <div class="col-sm-6 col-xl-3">
                  <div class="card">
                    <div class="card-body">
                      <div class="d-flex align-items-center mb-2">
                        <div class="avatar avatar-sm me-3">
                          <span class="avatar-initial rounded-circle {renk}"><i class='bx {icon}'></i></span>
                        </div>
                        <h6 class="mb-0">{label}</h6>
                      </div>
                      <h4 class="mb-1">{sayi}</h4>
                      <small class="{note_renk}"><i class='bx bx-up-arrow-alt'></i> {note}</small>
                    </div>
                  </div>
                </div>""")
    return "\n".join(cards)


def _son_siparisler():
    rows = [
        ("#3291", "Elif Kaya", "K40 Pro", tl(18499), "Başarılı", "bg-label-success"),
        ("#3290", "Murat Demir", "PETG 4'lü Set", tl(1890), "Beklemede", "bg-label-warning"),
        ("#3289", "Zeynep Arslan", "K20 Mini + PLA+", tl(12494), "Başarılı", "bg-label-success"),
        ("#3288", "Ahmet Şen", "Atölye Kaydı", tl(750), "Başarılı", "bg-label-success"),
        ("#3287", "Burak Çelik", "Nozul Seti ×4", tl(1716), "İptal", "bg-label-danger"),
    ]
    trs = "".join(
        f"""                    <tr>
                      <td><span class="fw-semibold">{no}</span></td>
                      <td>{musteri}</td>
                      <td>{urun}</td>
                      <td>{tutar}</td>
                      <td><span class="badge rounded-pill {renk}">{durum}</span></td>
                    </tr>"""
        for no, musteri, urun, tutar, durum, renk in rows
    )
    return f"""                <div class="col-lg-8">
                  <div class="card h-100">
                    <div class="card-header d-flex justify-content-between align-items-center">
                      <h5 class="mb-0">Son Siparişler</h5>
                    </div>
                    <div class="table-responsive">
                      <table class="table table-hover mb-0">
                        <thead>
                          <tr>
                            <th>Sipariş</th><th>Müşteri</th><th>Ürün</th><th>Tutar</th><th>Durum</th>
                          </tr>
                        </thead>
                        <tbody class="table-border-bottom-0">
{trs}
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>"""


def index_body():
    return f"""{_page_head("Gösterge Paneli", "Mağazanızın bugünkü özeti.",
                          '<span class="badge rounded-pill bg-label-primary">Aralık 2026</span>')}
              <div class="row g-4 mb-4">{_kpi_row()}</div>
              <div class="row g-4 mb-4">
                <div class="col-lg-8">
                  <div class="card h-100">
                    <div class="card-header"><h5 class="mb-0">Son 30 Günün Cirosu (₺)</h5></div>
                    <div class="card-body"><div id="ktAdminCiro" class="kt-chart"></div></div>
                  </div>
                </div>
                <div class="col-lg-4">
                  <div class="card h-100">
                    <div class="card-header"><h5 class="mb-0">Kategori Dağılımı</h5></div>
                    <div class="card-body"><div id="ktAdminKategori" class="kt-chart"></div></div>
                  </div>
                </div>
              </div>
              <div class="row g-4">{_son_siparisler()}
                <div class="col-lg-4">
                  <div class="card h-100">
                    <div class="card-header"><h5 class="mb-0">Hızlı İşlemler</h5></div>
                    <div class="card-body d-grid gap-2">
                      <a href="urunler.html" class="btn btn-primary"><i class='bx bx-package me-1'></i>Yeni Ürün Ekle</a>
                      <a href="duyurular.html" class="btn btn-outline-primary"><i class='bx bxs-megaphone me-1'></i>Yeni Duyuru Yayınla</a>
                      <a href="mesajlar.html" class="btn btn-outline-primary"><i class='bx bx-envelope me-1'></i>Mesajları Aç</a>
                      <a href="ayarlar.html" class="btn btn-outline-primary"><i class='bx bx-cog me-1'></i>Site Ayarları</a>
                    </div>
                  </div>
                </div>
              </div>"""


# ---------------------------------------------------------------------------
# ÜRÜN YÖNETİMİ
# ---------------------------------------------------------------------------
def _urun_form():
    return """                <div class="col-lg-4">
                  <div class="card">
                    <div class="card-header"><h5 class="mb-0"><i class='bx bx-plus-circle me-1'></i>Yeni Ürün Ekle</h5></div>
                    <div class="card-body">
                      <form class="kt-admin-form" data-form-adi="Ürün" novalidate>
                        <div class="mb-3">
                          <label for="uAd" class="form-label">Ürün Adı <span class="text-danger">*</span></label>
                          <input type="text" class="form-control" id="uAd" required placeholder="Örn: Katman K50 Ultra" />
                        </div>
                        <div class="row g-3 mb-3">
                          <div class="col-6">
                            <label for="uKat" class="form-label">Kategori</label>
                            <select id="uKat" class="form-select">
                              <option>3D Yazıcı</option><option>Filament</option><option>Aksesuar</option>
                            </select>
                          </div>
                          <div class="col-6">
                            <label for="uBadge" class="form-label">Etiket</label>
                            <input type="text" class="form-control" id="uBadge" placeholder="Örn: Yeni" />
                          </div>
                          <div class="col-6">
                            <label for="uFiyat" class="form-label">Fiyat (₺) <span class="text-danger">*</span></label>
                            <input type="number" class="form-control" id="uFiyat" required min="0" placeholder="0" />
                          </div>
                          <div class="col-6">
                            <label for="uStok" class="form-label">Stok <span class="text-danger">*</span></label>
                            <input type="number" class="form-control" id="uStok" required min="0" placeholder="0" />
                          </div>
                        </div>
                        <div class="mb-3">
                          <label for="uAciklama" class="form-label">Kısa Açıklama</label>
                          <textarea class="form-control" id="uAciklama" rows="3" placeholder="Ürün özet metni..."></textarea>
                        </div>
                        <div class="mb-3">
                          <label for="uGorsel" class="form-label">Ürün Görseli</label>
                          <input type="file" class="form-control" id="uGorsel" accept=".jpg,.jpeg,.png,.webp" />
                          <small class="text-muted">JPG / PNG — görsel yüklenip ürün kartına bağlanır.</small>
                        </div>
                        <div class="mb-3">
                          <label class="form-label d-block">Durum</label>
                          <div class="form-check form-check-inline">
                            <input class="form-check-input" type="radio" name="uDurum" id="uYayinda" checked />
                            <label class="form-check-label" for="uYayinda">Yayında</label>
                          </div>
                          <div class="form-check form-check-inline">
                            <input class="form-check-input" type="radio" name="uDurum" id="uTaslak" />
                            <label class="form-check-label" for="uTaslak">Taslak</label>
                          </div>
                        </div>
                        <button type="submit" class="btn btn-primary w-100"><i class='bx bx-save me-1'></i>Ürünü Kaydet</button>
                      </form>
                    </div>
                  </div>
                </div>"""


def _urun_tablo():
    kat_badge = {"yazici": "bg-label-primary", "filament": "bg-label-info", "aksesuar": "bg-label-warning"}
    trs = []
    for p in PRODUCTS:
        stok = 12 + (hash(p["id"]) % 40)
        stok_html = (
            f'<span class="badge rounded-pill bg-label-danger">{stok} — kritik</span>' if stok < 5
            else f'<span class="badge rounded-pill bg-label-success">{stok}</span>'
        )
        trs.append(f"""                    <tr data-ad="{p['name']}" data-fiyat="{p['price']}">
                      <td>
                        <div class="d-flex align-items-center">
                          <img src="../assets/img/katman/urun-{p['id']}.svg" alt="{p['name']}" class="rounded me-3 kt-tablo-img" />
                          <div>
                            <div class="fw-semibold">{p['name']}</div>
                            <small class="text-muted">{p['cat_label']}</small>
                          </div>
                        </div>
                      </td>
                      <td><span class="badge rounded-pill {kat_badge[p['cat']]}">{p['cat']}</span></td>
                      <td>{tl(p['price'])}</td>
                      <td>{stok_html}</td>
                      <td>
                        <div class="form-check form-switch">
                          <input class="form-check-input" type="checkbox" role="switch" checked aria-label="{p['name']} yayında" />
                        </div>
                      </td>
                      <td>
                        <button type="button" class="btn btn-sm btn-outline-primary me-1" data-islem="duzenle" data-hedef="urun" aria-label="Duzenle"><i class='bx bx-edit-alt'></i></button>
                        <button type="button" class="btn btn-sm btn-outline-danger" data-islem="sil" aria-label="Sil"><i class='bx bx-trash'></i></button>
                      </td>
                    </tr>""")
    return """                <div class="col-lg-8">
                  <div class="card">
                    <div class="card-header"><h5 class="mb-0">Ürünler (12)</h5></div>
                    <div class="table-responsive">
                      <table class="table table-hover mb-0">
                        <thead>
                          <tr>
                            <th>Ürün</th><th>Kategori</th><th>Fiyat</th><th>Stok</th><th>Yayında</th><th>İşlem</th>
                          </tr>
                        </thead>
                        <tbody class="table-border-bottom-0">
{trs}
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>""".replace("{trs}", "\n".join(trs))


def urunler_body():
    return f"""{_page_head("Ürün Yönetimi", "Ön yüzdeki ürün sayfalarının içeriği buradan yönetilir.")}
              <div class="row g-4">{_urun_tablo()}
{_urun_form()}
              </div>"""


# ---------------------------------------------------------------------------
# DUYURU YÖNETİMİ
# ---------------------------------------------------------------------------
def _duyuru_form():
    return """                <div class="col-lg-4">
                  <div class="card">
                    <div class="card-header"><h5 class="mb-0"><i class='bx bxs-megaphone me-1'></i>Yeni Duyuru Ekle</h5></div>
                    <div class="card-body">
                      <form class="kt-admin-form" data-form-adi="Duyuru" novalidate>
                        <div class="mb-3">
                          <label for="dBaslik" class="form-label">Başlık <span class="text-danger">*</span></label>
                          <input type="text" class="form-control" id="dBaslik" required placeholder="Duyuru başlığı" />
                        </div>
                        <div class="row g-3 mb-3">
                          <div class="col-7">
                            <label for="dTip" class="form-label">Tür</label>
                            <select id="dTip" class="form-select">
                              <option>kampanya</option><option>ürün</option><option>etkinlik</option>
                              <option>servis</option><option>duyuru</option><option>kurumsal</option>
                            </select>
                          </div>
                          <div class="col-5">
                            <label for="dTarih" class="form-label">Tarih</label>
                            <input type="date" class="form-control" id="dTarih" value="2026-12-04" />
                          </div>
                        </div>
                        <div class="mb-3">
                          <label for="dOzet" class="form-label">Kısa Özet</label>
                          <input type="text" class="form-control" id="dOzet" placeholder="Kartlarda görünecek özet metin" />
                        </div>
                        <div class="mb-3">
                          <label for="dIcerik" class="form-label">Duyuru İçeriği <span class="text-danger">*</span></label>
                          <textarea class="form-control" id="dIcerik" rows="4" required placeholder="Modal penceresinde görünecek tam metin..."></textarea>
                        </div>
                        <button type="submit" class="btn btn-primary w-100"><i class='bx bx-send me-1'></i>Duyuruyu Yayınla</button>
                      </form>
                    </div>
                  </div>
                </div>"""


def _duyuru_tablo():
    tipi_badge = partials_badge = __import__("partials").badge_for_tipi
    trs = []
    for d in DUYURULAR:
        trs.append(f"""                    <tr data-baslik="{d['title']}" data-ozet="{d['summary']}">
                      <td class="text-nowrap">{tr_date(d['date'])}</td>
                      <td>
                        <div class="fw-semibold">{d['title']}</div>
                        <small class="text-muted">{d['summary'][:60]}...</small>
                      </td>
                      <td><span class="badge rounded-pill {tipi_badge(d['type'])} text-capitalize">{d['type']}</span></td>
                      <td>
                        <div class="form-check form-switch">
                          <input class="form-check-input" type="checkbox" role="switch" checked aria-label="{d['title']} yayında" />
                        </div>
                      </td>
                      <td>
                        <button type="button" class="btn btn-sm btn-outline-primary me-1" data-islem="duzenle" data-hedef="duyuru" aria-label="Duzenle"><i class='bx bx-edit-alt'></i></button>
                        <button type="button" class="btn btn-sm btn-outline-danger" data-islem="sil" aria-label="Sil"><i class='bx bx-trash'></i></button>
                      </td>
                    </tr>""")
    return """                <div class="col-lg-8">
                  <div class="card">
                    <div class="card-header"><h5 class="mb-0">Yayındaki Duyurular (7)</h5></div>
                    <div class="table-responsive">
                      <table class="table table-hover mb-0">
                        <thead>
                          <tr><th>Tarih</th><th>Duyuru</th><th>Tür</th><th>Yayında</th><th>İşlem</th></tr>
                        </thead>
                        <tbody class="table-border-bottom-0">
{trs}
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>""".replace("{trs}", "\n".join(trs))


def duyurular_body():
    return f"""{_page_head("Duyuru Yönetimi", "Ana sayfadaki duyuru alanını buradan yönetirsiniz: başlık ve içerik.",
                          '<span class="badge rounded-pill bg-label-success">7 duyuru yayında</span>')}
              <div class="row g-4">{_duyuru_tablo()}
{_duyuru_form()}
              </div>"""


# ---------------------------------------------------------------------------
# MESAJ KUTUSU
# ---------------------------------------------------------------------------
def _mesaj_tablo():
    trs = "".join(
        f"""                    <tr data-durum="{durum}">
                      <td>
                        <div class="d-flex align-items-center">
                          <span class="avatar avatar-sm me-3">
                            <span class="avatar-initial rounded-circle bg-label-primary">{ad.split()[0][0]}{ad.split()[-1][0]}</span>
                          </span>
                          <div>
                            <div class="fw-semibold">{ad}</div>
                            <small class="text-muted">{eposta}</small>
                          </div>
                        </div>
                      </td>
                      <td>{konu}</td>
                      <td class="text-nowrap">{tr_date(tarih)}</td>
                      <td><span class="badge rounded-pill {DURUM_BADGE[durum]} text-capitalize">{durum}</span></td>
                      <td>
                        <button type="button" class="btn btn-sm btn-primary" data-bs-toggle="modal" data-bs-target="#msg-{mid}">Oku</button>
                      </td>
                    </tr>"""
        for mid, ad, eposta, konu, tarih, durum, _ in MESAJLAR
    )
    return f"""                <div class="row g-3 mb-3" role="group" aria-label="Mesaj filtreleri">
                  <div class="col-auto">
                    <button type="button" class="btn btn-sm btn-primary rounded-pill kt-msg-filter active" data-filter="tumu">Tümü</button>
                    <button type="button" class="btn btn-sm btn-outline-primary rounded-pill kt-msg-filter" data-filter="yeni">Yeni</button>
                    <button type="button" class="btn btn-sm btn-outline-primary rounded-pill kt-msg-filter" data-filter="okundu">Okundu</button>
                    <button type="button" class="btn btn-sm btn-outline-primary rounded-pill kt-msg-filter" data-filter="cozuldu">Çözüldü</button>
                  </div>
                </div>
                <div class="card">
                  <div class="card-header"><h5 class="mb-0">Gelen Kutusu — Şikayet & Öneri Formu Mesajları</h5></div>
                  <div class="table-responsive">
                    <table class="table table-hover mb-0" id="ktMesajTablo">
                      <thead>
                        <tr><th>Gönderen</th><th>Konu</th><th>Tarih</th><th>Durum</th><th>İşlem</th></tr>
                      </thead>
                      <tbody class="table-border-bottom-0">
{trs}
                      </tbody>
                    </table>
                  </div>
                </div>"""


def _mesaj_modallar():
    modallar = []
    for mid, ad, eposta, konu, tarih, durum, metin in MESAJLAR:
        modallar.append(f"""              <div class="modal fade" id="msg-{mid}" tabindex="-1" aria-labelledby="msg-{mid}-b" aria-hidden="true">
                <div class="modal-dialog modal-dialog-centered modal-lg">
                  <div class="modal-content">
                    <div class="modal-header">
                      <h5 class="modal-title" id="msg-{mid}-b">{konu}</h5>
                      <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Kapat"></button>
                    </div>
                    <div class="modal-body">
                      <div class="d-flex justify-content-between align-items-center mb-3">
                        <div>
                          <span class="fw-semibold">{ad}</span>
                          <small class="text-muted d-block">{eposta}</small>
                        </div>
                        <span class="badge rounded-pill {DURUM_BADGE[durum]} text-capitalize">{durum}</span>
                      </div>
                      <p>{metin}</p>
                    </div>
                    <div class="modal-footer">
                      <a href="mailto:{eposta}?subject=Re: {konu}&amp;body=Merhaba {ad.split()[0]},%0D%0A" class="btn btn-outline-primary btn-sm">
                        <i class='bx bx-envelope me-1'></i>E-posta ile Cevapla
                      </a>
                      <button type="button" class="btn btn-success btn-sm" data-msg-durum="cozuldu" data-msg-id="{mid}" data-bs-dismiss="modal">Çözüldü İşaretle</button>
                    </div>
                  </div>
                </div>
              </div>""")
    return "\n".join(modallar)


def mesajlar_body():
    return f"""{_page_head("Mesaj Kutusu", "İletişim sayfasındaki şikayet ve öneri formundan gelen mesajlar burada listelenir.",
                          '<span class="badge rounded-pill bg-label-danger">2 yeni mesaj</span>')}
{_mesaj_tablo()}
{_mesaj_modallar()}"""


# ---------------------------------------------------------------------------
# SİTE AYARLARI
# ---------------------------------------------------------------------------
def ayarlar_body():
    return f"""{_page_head("Site Ayarları", "Ön yüzün genel bilgileri (marka, iletişim, footer) buradan yönetilebilir.")}
              <div class="row g-4">
                <div class="col-lg-6">
                  <div class="card h-100">
                    <div class="card-header"><h5 class="mb-0"><i class='bx bx-user me-1'></i>Profil</h5></div>
                    <div class="card-body">
                      <form class="kt-admin-form" data-form-adi="Profil" novalidate>
                        <div class="mb-3 text-center">
                          <span class="avatar avatar-lg mb-2">
                            <span class="avatar-initial rounded-circle bg-label-primary" style="width:64px;height:64px;font-size:1.5rem">YÖ</span>
                          </span>
                        </div>
                        <div class="row g-3 mb-3">
                          <div class="col-md-6">
                            <label class="form-label" for="pAd">Ad Soyad</label>
                            <input type="text" class="form-control" id="pAd" value="Yönetici Adı" />
                          </div>
                          <div class="col-md-6">
                            <label class="form-label" for="pEposta">E-posta</label>
                            <input type="email" class="form-control" id="pEposta" value="admin@3dtys.com.tr" />
                          </div>
                        </div>
                        <div class="mb-3">
                          <label class="form-label" for="pRol">Rol</label>
                          <input type="text" class="form-control" id="pRol" value="Site Yöneticisi" disabled />
                        </div>
                        <button type="submit" class="btn btn-primary"><i class='bx bx-save me-1'></i>Profili Kaydet</button>
                      </form>
                    </div>
                  </div>
                </div>
                <div class="col-lg-6">
                  <div class="card h-100">
                    <div class="card-header"><h5 class="mb-0"><i class='bx bx-building-house me-1'></i>Site Bilgileri</h5></div>
                    <div class="card-body">
                      <form class="kt-admin-form" data-form-adi="Site bilgileri" novalidate>
                        <div class="row g-3 mb-3">
                          <div class="col-md-6">
                            <label class="form-label" for="sAd">Site / Marka Adı</label>
                            <input type="text" class="form-control" id="sAd" value="3DTYS" />
                          </div>
                          <div class="col-md-6">
                            <label class="form-label" for="sRenk">Marka Rengi</label>
                            <input type="color" class="form-control form-control-color w-100" id="sRenk" value="#6e56cf" />
                          </div>
                          <div class="col-12">
                            <label class="form-label" for="sTel">Telefon</label>
                            <input type="text" class="form-control" id="sTel" value="1234567890" />
                          </div>
                          <div class="col-12">
                            <label class="form-label" for="sAdres">Adres</label>
                            <textarea class="form-control" id="sAdres" rows="2">Kocaeli Üniversitesi Teknoloji Fakültesi</textarea>
                          </div>
                          <div class="col-md-6">
                            <label class="form-label" for="sInstagram">Instagram URL</label>
                            <input type="url" class="form-control" id="sInstagram" placeholder="https://instagram.com/..." />
                          </div>
                          <div class="col-md-6">
                            <label class="form-label" for="sYoutube">YouTube URL</label>
                            <input type="url" class="form-control" id="sYoutube" placeholder="https://youtube.com/..." />
                          </div>
                          <div class="col-12">
                            <label class="form-label" for="sFooter">Footer Tanıtım Metni</label>
                            <textarea class="form-control" id="sFooter" rows="2">2021'den bu yana Kocaeli'de kendi 3D yazıcılarımızı ve filamentlerimizi üretiyoruz.</textarea>
                          </div>
                        </div>
                        <button type="submit" class="btn btn-primary"><i class='bx bx-save me-1'></i>Ayarları Kaydet</button>
                      </form>
                    </div>
                  </div>
                </div>
              </div>"""


# ---------------------------------------------------------------------------
# GİRİŞ SAYFASI (bağımsız, Sneat auth stili)
# ---------------------------------------------------------------------------
def giris_page():
    logo = __import__("svggen").logo_file()
    return f"""<!doctype html>
<html lang="tr" class="light-style" data-template="vertical-menu-template-free">
  <head>
{P.admin_head("Yönetim Girişi | 3DTYS", extra_css=("../assets/vendor/css/pages/page-auth.css",))}
  </head>
  <body>
    <div class="container-fluid d-flex align-items-center justify-content-center" style="min-height:100vh">
      <div class="card w-px-400 kt-giris-kart">
        <div class="card-body p-4 p-lg-5">
          <div class="text-center mb-4">
            <img src="../assets/img/katman/logo.svg" alt="3DTYS logosu" class="mb-3" width="56" height="56" />
            <h4 class="mb-1">3DTYS Yönetim Paneli</h4>
            <p class="mb-0 text-muted">İçerik yönetimine giriş yapın</p>
          </div>
          <form id="ktGirisForm" class="mb-3" novalidate>
            <div class="mb-3">
              <label for="gEposta" class="form-label">E-posta veya Kullanıcı Adı</label>
              <input type="text" class="form-control" id="gEposta" value="admin@3dtys.com.tr" autofocus />
            </div>
            <div class="mb-3">
              <label for="gSifre" class="form-label">Şifre</label>
              <input type="password" class="form-control" id="gSifre" value="3dtys2026" />
            </div>
            <div class="form-check mb-3">
              <input class="form-check-input" type="checkbox" id="gBeni" checked />
              <label class="form-check-label" for="gBeni">Beni Hatırla</label>
            </div>
            <button type="submit" class="btn btn-primary w-100"><i class='bx bx-lock-open-alt me-1'></i>Giriş Yap</button>
          </form>
        </div>
      </div>
    </div>
{P.admin_scripts()}
    <script>
      document.getElementById('ktGirisForm').addEventListener('submit', function (e) {{
        e.preventDefault();
        window.location.href = 'index.html';
      }});
    </script>
  </body>
</html>
"""


# SAYFA HARİTASI: slug -> (dosya, title, active, apex, body)
def build_pages():
    pages = {
        "index": ("index.html", "Gösterge Paneli | 3DTYS Yönetim", "index", True, index_body()),
        "urunler": ("urunler.html", "Ürün Yönetimi | 3DTYS Yönetim", "urunler", False, urunler_body()),
        "duyurular": ("duyurular.html", "Duyuru Yönetimi | 3DTYS Yönetim", "duyurular", False, duyurular_body()),
        "mesajlar": ("mesajlar.html", "Mesaj Kutusu | 3DTYS Yönetim", "mesajlar", False, mesajlar_body()),
        "ayarlar": ("ayarlar.html", "Site Ayarları | 3DTYS Yönetim", "ayarlar", False, ayarlar_body()),
    }
    return pages
