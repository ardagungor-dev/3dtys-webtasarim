# -*- coding: utf-8 -*-
"""Katman3D site derleyicisi: SVG görselleri + tüm HTML sayfaları üretir.

Kullanım:  python tools/build.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import svggen  # noqa: E402
import partials  # noqa: E402
import pages_public  # noqa: E402
import pages_admin  # noqa: E402


def main():
    # 1) Görseller
    img_dir = ROOT / "assets" / "img" / "katman"
    files = svggen.write_all(img_dir)
    print(f"[gorsel] {len(files)} SVG yazıldı -> {img_dir}")

    # 2) Ön yüz sayfaları (kök klasör)
    yazilan = 0
    for slug, page in pages_public.build_pages().items():
        fname, title, desc, active, body = page[:5]
        extra_js = page[5] if len(page) > 5 else ()
        html = partials.render_public_page(title, desc, active, body, extra_js=extra_js)
        (ROOT / fname).write_text(html, encoding="utf-8")
        yazilan += 1
    print(f"[on-yuz] {yazilan} sayfa yazıldı -> {ROOT}")

    # 3) Yönetim paneli (yonetim/)
    admin_dir = ROOT / "yonetim"
    admin_dir.mkdir(exist_ok=True)
    for slug, (fname, title, active, apex, body) in pages_admin.build_pages().items():
        html = partials.render_admin_page(title, active, body, apex=apex)
        (admin_dir / fname).write_text(html, encoding="utf-8")
    (admin_dir / "giris.html").write_text(pages_admin.giris_page(), encoding="utf-8")
    print(f"[yonetim] 6 sayfa yazıldı -> {admin_dir}")

    print("Derleme tamam.")


if __name__ == "__main__":
    main()
