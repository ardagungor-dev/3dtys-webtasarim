# -*- coding: utf-8 -*-
"""3DTYS özgün SVG ürün görselleri (kendi çizimimiz, telif sorunsuz) — Porima tarzı palet."""

INK = "#1e1f24"
P = "#1e1f24"      # birincil antrasit (Porima tarzı)
PL = "#4a4e57"     # grafit
CY = "#f2b90d"     # amber / Porima sarısı
BG = "#f1f2f6"
SPOOL_COLORS = ["#d64541", "#f2b90d", "#e8842c", "#4a4e57", "#2f8f5b", "#7a7e88"]


def _head():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" role="img">'
        '<defs>'
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#e6e7ec"/>'
        '</linearGradient>'
        '<linearGradient id="vi" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{P}"/><stop offset="1" stop-color="{CY}"/>'
        '</linearGradient>'
        '<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">'
        '<path d="M40 0H0V40" fill="none" stroke="#c9cee4" stroke-width="1" opacity="0.35"/>'
        '</pattern>'
        '</defs>'
        '<rect width="800" height="600" rx="24" fill="url(#bg)"/>'
        '<rect width="800" height="600" rx="24" fill="url(#grid)"/>'
    )


def _foot():
    return "</svg>"


def _shadow(x, y, w, h=18):
    return f'<ellipse cx="{x + w // 2}" cy="{y + h}" rx="{w // 2}" ry="{h}" fill="#9a9da6" opacity="0.25"/>'


def logo_inline(cls=""):
    """Gradientsiz, currentColor kullanan katman logosu (inline kullanım için)."""
    return (
        f'<svg class="{cls}" width="30" height="30" viewBox="0 0 40 40" aria-hidden="true">'
        '<g fill="currentColor">'
        '<path d="M20 3 L35 10.5 L20 18 L5 10.5 Z"/>'
        '<path d="M5 17 L20 24.5 L35 17 L35 21 L20 28.5 L5 21 Z" opacity="0.68"/>'
        '<path d="M5 24.5 L20 32 L35 24.5 L35 27.5 L20 35 L5 27.5 Z" opacity="0.4"/>'
        '</g></svg>'
    )


def logo_file():
    """Favicon / dosya logosu — Porima tarzı: koyu zemin + amber katmanlar."""
    body = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        '<rect width="64" height="64" rx="14" fill="#17181c"/>'
        '<g fill="#f2b90d">'
        '<path d="M32 10 L50 19 L32 28 L14 19 Z"/>'
        '<path d="M14 25 L32 34 L50 25 L50 30 L32 39 L14 30 Z" opacity="0.78"/>'
        '<path d="M14 36 L32 45 L50 36 L50 41 L32 50 L14 41 Z" opacity="0.55"/>'
        '</g></svg>'
    )
    return body


def _nozzle(x, y, s=1.0, color=INK):
    """Tek nozul: gövde + konum ucu."""
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        f'<rect x="-14" y="-46" width="28" height="30" rx="6" fill="{color}"/>'
        f'<rect x="-10" y="-18" width="20" height="10" rx="3" fill="{P}"/>'
        f'<path d="M-9 -8 L9 -8 L2 6 L-2 6 Z" fill="{CY}"/>'
        f'<circle cx="0" cy="7" r="1.6" fill="{INK}"/>'
        f'<rect x="-14" y="-46" width="28" height="8" rx="4" fill="#ffffff" opacity="0.25"/>'
        '</g>'
    )


def _spool(cx, cy, r, color, depth=True):
    """Filament spool'u: dış halka + katmanlı filament + göbek."""
    parts = []
    if depth:
        parts.append(f'<ellipse cx="{cx + 14}" cy="{cy}" rx="{r}" ry="{r}" fill="{INK}" opacity="0.18"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/>')
    # katmanlı filament halkaları
    for i, rr in enumerate(range(int(r * 0.92), int(r * 0.40), -7)):
        op = 0.55 + 0.45 * ((i % 2) == 0)
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{color}" opacity="{op:.2f}"/>')
    # göbek
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{int(r * 0.30)}" fill="{BG}"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{int(r * 0.30)}" fill="none" stroke="{INK}" stroke-width="3" opacity="0.35"/>')
    # etiket bandı
    parts.append(f'<rect x="{cx - int(r * 0.9)}" y="{cy - 8}" width="{int(r * 1.8)}" height="16" rx="8" fill="#ffffff" opacity="0.85"/>')
    return "".join(parts)


def fdm_printer():
    """FDM yazıcı — gantry, tabla, katmanlı baskı."""
    s = _head()
    s += _shadow(230, 520, 340)
    # dikey kuleler
    s += f'<rect x="230" y="150" width="26" height="370" rx="10" fill="{INK}"/>'
    s += f'<rect x="544" y="150" width="26" height="370" rx="10" fill="{INK}"/>'
    s += f'<rect x="230" y="150" width="10" height="370" rx="5" fill="#ffffff" opacity="0.18"/>'
    # üst gantry
    s += f'<rect x="222" y="128" width="356" height="34" rx="12" fill="{P}"/>'
    s += f'<rect x="222" y="128" width="356" height="12" rx="6" fill="#ffffff" opacity="0.22"/>'
    # carriage + nozul
    s += f'<rect x="368" y="168" width="64" height="70" rx="10" fill="{INK}"/>'
    s += f'<rect x="384" y="238" width="32" height="18" rx="4" fill="{P}"/>'
    s += f'<path d="M388 256 L412 256 L404 276 L396 276 Z" fill="{CY}"/>'
    # filament borusu
    s += f'<path d="M560 145 C 620 190, 470 200, 432 176" fill="none" stroke="{CY}" stroke-width="6" opacity="0.7" stroke-linecap="round"/>'
    # tabla
    s += f'<rect x="250" y="440" width="300" height="24" rx="8" fill="{INK}"/>'
    s += f'<rect x="250" y="440" width="300" height="8" rx="4" fill="#ffffff" opacity="0.2"/>'
    s += f'<rect x="282" y="464" width="236" height="16" rx="6" fill="#3a3d45"/>'
    # baskı: katmanlı vazo
    for i, (w, y) in enumerate([(56, 430), (64, 416), (72, 402), (64, 388), (52, 374), (40, 360), (28, 346)]):
        x = 400 - w // 2
        s += f'<rect x="{x}" y="{y}" width="{w}" height="12" rx="6" fill="url(#vi)" opacity="{1 - i * 0.06:.2f}"/>'
    # kontrol ekranı
    s += f'<rect x="120" y="380" width="90" height="60" rx="10" fill="{INK}"/>'
    s += f'<rect x="130" y="390" width="70" height="26" rx="5" fill="#d9dde6"/>'
    s += f'<circle cx="145" cy="428" r="6" fill="{CY}"/><circle cx="185" cy="428" r="6" fill="{P}"/>'
    s += _foot()
    return s


def resin_printer():
    """MSLA rezin yazıcı — kapalı hazne, kaldırılmış plaka, model."""
    s = _head()
    s += _shadow(280, 540, 240)
    # gövde
    s += f'<rect x="280" y="150" width="240" height="380" rx="20" fill="{INK}"/>'
    s += f'<rect x="280" y="150" width="240" height="380" rx="20" fill="url(#grid)" opacity="0.15"/>'
    s += f'<rect x="280" y="150" width="90" height="380" rx="20" fill="#ffffff" opacity="0.06"/>'
    # kapak
    s += f'<rect x="304" y="176" width="192" height="150" rx="12" fill="#1c1d22"/>'
    s += f'<rect x="312" y="184" width="176" height="134" rx="8" fill="#2b2d33" opacity="0.9"/>'
    s += f'<rect x="312" y="184" width="176" height="134" rx="8" fill="{P}" opacity="0.18"/>'
    # vat (rezin kabı)
    s += f'<rect x="316" y="360" width="168" height="60" rx="10" fill="#3a3d45"/>'
    s += f'<rect x="322" y="366" width="156" height="20" rx="8" fill="{CY}" opacity="0.75"/>'
    # kaldırılan build plaka
    s += f'<rect x="336" y="330" width="128" height="14" rx="6" fill="#9aa0ab"/>'
    s += f'<rect x="392" y="240" width="16" height="90" rx="5" fill="#9aa0ab"/>'
    # plakada asılı düşük poligonal model
    s += f'<path d="M400 262 L424 296 L400 328 L376 296 Z" fill="url(#vi)"/>'
    s += f'<path d="M400 262 L424 296 L400 306 Z" fill="#ffffff" opacity="0.25"/>'
    # panel
    s += f'<rect x="330" y="450" width="140" height="50" rx="10" fill="#2b2d33"/>'
    s += f'<rect x="342" y="462" width="70" height="24" rx="5" fill="#d9dde6" opacity="0.85"/>'
    s += f'<circle cx="446" cy="474" r="9" fill="{CY}"/>'
    # üst kapak
    s += f'<rect x="270" y="128" width="260" height="26" rx="10" fill="{P}"/>'
    s += _foot()
    return s


def spool_single(color="#f0963c"):
    s = _head()
    s += _shadow(290, 500, 220)
    s += _spool(400, 300, 190, color)
    # yan poşet + kutu
    s += f'<rect x="560" y="360" width="150" height="130" rx="12" fill="{INK}"/>'
    s += f'<rect x="560" y="360" width="150" height="34" rx="12" fill="{P}"/>'
    s += f'<rect x="584" y="416" width="102" height="10" rx="5" fill="#ffffff" opacity="0.5"/>'
    s += f'<rect x="584" y="436" width="70" height="10" rx="5" fill="#ffffff" opacity="0.3"/>'
    # nem göstergeli poşet
    s += f'<rect x="96" y="392" width="130" height="98" rx="10" fill="#dfe3f2"/>'
    s += f'<rect x="96" y="392" width="130" height="98" rx="10" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>'
    s += f'<circle cx="128" cy="424" r="10" fill="{CY}" opacity="0.8"/>'
    s += f'<rect x="150" y="416" width="56" height="12" rx="6" fill="{INK}" opacity="0.4"/>'
    s += _foot()
    return s


def spools_set():
    s = _head()
    s += _shadow(180, 512, 440)
    s += _spool(250, 340, 150, SPOOL_COLORS[0])
    s += _spool(480, 320, 165, SPOOL_COLORS[1])
    s += _spool(640, 370, 120, SPOOL_COLORS[2])
    s += f'<rect x="120" y="470" width="560" height="26" rx="10" fill="{INK}"/>'
    s += f'<rect x="120" y="470" width="560" height="8" rx="4" fill="#ffffff" opacity="0.2"/>'
    s += _foot()
    return s


def pei_plate():
    s = _head()
    s += _shadow(230, 530, 340)
    # manyetik taban + çelik tabla (hafif perspektif)
    s += f'<path d="M200 470 L430 500 L620 440 L400 410 Z" fill="{INK}"/>'
    s += f'<path d="M200 440 L430 470 L620 410 L400 380 Z" fill="#b9bcc4"/>'
    s += f'<path d="M200 440 L430 470 L430 500 L200 470 Z" fill="#989ea9"/>'
    s += f'<path d="M430 470 L620 410 L620 440 L430 500 Z" fill="#8b8f98"/>'
    # PEI yüzey dokusu
    s += f'<path d="M200 440 L430 470 L620 410 L400 380 Z" fill="{P}" opacity="0.25"/>'
    # tek katman test deseni
    s += f'<path d="M330 424 L390 443 L330 462 L270 443 Z" fill="url(#vi)"/>'
    s += f'<circle cx="480" cy="432" r="26" fill="{CY}"/>'
    s += f'<rect x="500" y="400" width="60" height="16" rx="8" fill="{CY}" opacity="0.7"/>'
    # köşe kulplar
    for cx, cy in [(210, 436), (420, 466), (610, 406)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="7" fill="#ffffff" opacity="0.7"/>'
    # küçük spool dekor
    s += _spool(160, 250, 70, SPOOL_COLORS[3])
    s += _foot()
    return s


def nozzle_set():
    s = _head()
    s += _shadow(200, 520, 400)
    # bölmeli kutu (arka)
    s += f'<rect x="470" y="250" width="260" height="230" rx="16" fill="{INK}"/>'
    s += f'<rect x="470" y="250" width="260" height="56" rx="16" fill="{P}"/>'
    for r in range(3):
        for c in range(4):
            s += f'<circle cx="{500 + c * 62}" cy="{340 + r * 44}" r="16" fill="#3a3d45"/>'
            s += f'<circle cx="{500 + c * 62}" cy="{340 + r * 44}" r="8" fill="{CY}" opacity="0.8"/>'
    # ön planda 3 nozul
    s += _nozzle(240, 470, 1.6)
    s += _nozzle(330, 490, 1.9)
    s += _nozzle(420, 470, 1.6, INK)
    # nozul anahtarı
    s += f'<rect x="120" y="440" width="70" height="16" rx="8" fill="{CY}" transform="rotate(-24 155 448)"/>'
    s += f'<circle cx="128" cy="466" r="14" fill="none" stroke="{CY}" stroke-width="10"/>'
    s += _foot()
    return s


def filter_kit():
    s = _head()
    s += _shadow(250, 520, 300)
    # modül gövdesi
    s += f'<rect x="250" y="160" width="300" height="340" rx="26" fill="{INK}"/>'
    s += f'<rect x="250" y="160" width="300" height="340" rx="26" fill="#ffffff" opacity="0.04"/>'
    # fan
    s += f'<circle cx="400" cy="300" r="96" fill="#2b2d33"/>'
    s += f'<circle cx="400" cy="300" r="96" fill="none" stroke="#3a3d45" stroke-width="8"/>'
    import math
    for i in range(7):
        ang = i * (360 / 7)
        s += (f'<path d="M400 300 m 0 -14 q 46 -26 66 6 q -20 30 -66 8 Z" fill="{CY}" '
              f'transform="rotate({ang} 400 300)" opacity="0.85"/>')
    s += f'<circle cx="400" cy="300" r="22" fill="{BG}"/>'
    # karbon dolgu bölmesi
    s += f'<rect x="286" y="420" width="228" height="46" rx="12" fill="#2b2d33"/>'
    for i in range(9):
        s += f'<circle cx="{304 + i * 24}" cy="443" r="8" fill="#141519"/>'
    # kademeler etiketi
    s += f'<rect x="286" y="196" width="110" height="30" rx="8" fill="{P}"/>'
    s += f'<rect x="286" y="238" width="76" height="26" rx="8" fill="{CY}" opacity="0.9"/>'
    s += _foot()
    return s


def maint_kit():
    s = _head()
    s += _shadow(210, 520, 380)
    # açık kapağı kutu
    s += f'<rect x="220" y="330" width="360" height="170" rx="16" fill="{INK}"/>'
    s += f'<path d="M220 330 L200 250 L560 250 L580 330 Z" fill="#3a3d45"/>'
    s += f'<rect x="220" y="330" width="360" height="24" rx="10" fill="{P}"/>'
    s += f'<rect x="220" y="330" width="360" height="8" rx="4" fill="#ffffff" opacity="0.2"/>'
    # içinden çıkan aletler
    s += f'<rect x="258" y="200" width="12" height="90" rx="6" fill="{CY}"/>'           # allen
    s += f'<rect x="258" y="278" width="40" height="12" rx="6" fill="{CY}"/>'
    s += f'<rect x="330" y="190" width="14" height="100" rx="7" fill="{PL}"/>'          # tornavida
    s += f'<rect x="330" y="190" width="14" height="18" rx="5" fill="{INK}"/>'
    s += f'<rect x="396" y="206" width="26" height="84" rx="10" fill="{CY}" opacity="0.9"/>'  # yağ
    s += f'<rect x="402" y="188" width="14" height="20" rx="5" fill="#f0963c"/>'
    s += f'<rect x="470" y="212" width="16" height="78" rx="8" fill="#989ea9" transform="rotate(18 478 251)"/>'  # fırça sapı
    # yataklar
    for i in range(3):
        s += f'<circle cx="{300 + i * 56}" cy="440" r="17" fill="#d9dae0"/>'
        s += f'<circle cx="{300 + i * 56}" cy="440" r="8" fill="{INK}"/>'
    s += _foot()
    return s


def samples(cat):
    """Kategori 'örnek baskılar' görseli."""
    s = _head()
    if cat == "yazici":
        s += _shadow(230, 510, 340)
        # masada yazıcı + vazo + kavanoz
        s += f'<rect x="160" y="430" width="480" height="20" rx="8" fill="{INK}"/>'
        # küçük yazıcı
        s += f'<rect x="220" y="300" width="150" height="130" rx="12" fill="{P}"/>'
        s += f'<rect x="244" y="330" width="102" height="10" rx="5" fill="#ffffff" opacity="0.6"/>'
        s += f'<rect x="244" y="356" width="102" height="52" rx="8" fill="{INK}"/>'
        # vazo (katmanlı)
        for i, w in enumerate([34, 44, 52, 58, 52, 40]):
            s += f'<rect x="{560 - w // 2}" y="{410 - i * 22}" width="{w}" height="20" rx="10" fill="url(#vi)" opacity="{1 - i * 0.08:.2f}"/>'
        # küp
        s += f'<rect x="430" y="380" width="50" height="50" rx="8" fill="{CY}"/>'
        s += f'<rect x="430" y="380" width="50" height="18" rx="8" fill="#ffffff" opacity="0.3"/>'
    elif cat == "filament":
        s += _shadow(180, 512, 440)
        s += _spool(280, 340, 140, SPOOL_COLORS[1])
        s += _spool(520, 360, 120, SPOOL_COLORS[0])
        # basılmış nesneler
        s += f'<rect x="150" y="440" width="70" height="56" rx="10" fill="{P}"/>'
        s += f'<circle cx="420" cy="470" r="34" fill="none" stroke="{INK}" stroke-width="10"/>'
        for i in range(6):
            import math
            ang = math.radians(i * 60)
            x, y = 420 + 46 * math.cos(ang), 470 + 46 * math.sin(ang)
            s += f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" rx="4" fill="{INK}"/>'
        s += f'<rect x="600" y="430" width="46" height="66" rx="10" fill="{SPOOL_COLORS[3]}"/>'
    else:
        s += _shadow(220, 520, 360)
        s += f'<path d="M250 480 L440 505 L630 450 L440 425 Z" fill="{INK}"/>'
        s += f'<path d="M250 450 L440 475 L630 420 L440 395 Z" fill="{P}" opacity="0.6"/>'
        s += _nozzle(330, 420, 1.4)
        s += _nozzle(430, 400, 1.2, CY)
        s += f'<circle cx="540" cy="392" r="26" fill="url(#vi)"/>'
    s += _foot()
    return s


def favicon():
    return logo_file()


def hero_slide(cat_or_id):
    """Slider için geniş ürün görseli (mevcut fonksiyonlara yönlendirir)."""
    mapping = {
        "k40-pro": fdm_printer,
        "photon-d2": resin_printer,
        "pla-set-10": spools_set,
    }
    fn = mapping.get(cat_or_id, spool_single)
    return fn()


def write_all(outdir):
    """Tüm görselleri diske yazar. (id -> dosya adı)"""
    import pathlib
    out = pathlib.Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "logo.svg": logo_file(),
        "favicon.svg": logo_file(),
        "urun-k40-pro.svg": fdm_printer(),
        "urun-photon-d2.svg": resin_printer(),
        "urun-k20-mini.svg": fdm_printer(),
        "urun-p1-duo.svg": fdm_printer(),
        "urun-pla-set-10.svg": spools_set(),
        "urun-petg-set.svg": spool_single(SPOOL_COLORS[1]),
        "urun-abs-pro.svg": spool_single(SPOOL_COLORS[5]),
        "urun-tpu-flex.svg": spool_single(SPOOL_COLORS[3]),
        "urun-pei-plaka.svg": pei_plate(),
        "urun-nozul-set.svg": nozzle_set(),
        "urun-filtre-kit.svg": filter_kit(),
        "urun-bakim-kiti.svg": maint_kit(),
        "ornek-yazici.svg": samples("yazici"),
        "ornek-filament.svg": samples("filament"),
        "ornek-aksesuar.svg": samples("aksesuar"),
    }
    for name, content in files.items():
        (out / name).write_text(content, encoding="utf-8")
    return list(files.keys())
