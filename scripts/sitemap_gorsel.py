#!/usr/bin/env python3
"""sitemap.xml'deki her sayfanın <main> içindeki yerel görsellerini <image:image> olarak ekler (görsel site haritası).

Sayfa eklenince ya da sayfanın görselleri değişince yeniden çalıştırın:  python3 scripts/sitemap_gorsel.py
Var olan <image:image> blokları silinip yeniden üretilir; loc/lastmod/changefreq/priority'ye dokunulmaz.
Instagram ızgarası (images/ig/) ve mağaza ürün görselleri (images/shop/) dahil edilmez: onlar sayfaya ait iş
görseli değil, akış/ürün kopyası."""
import os, re, sys
from urllib.parse import urljoin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://edenfloralart.com/"
NS = 'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"'

sm_path = os.path.join(ROOT, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
sm = re.sub(r"\s*<image:image>.*?</image:image>", "", sm, flags=re.S)
if NS not in sm:
    sm = sm.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
                    f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" {NS}>')

def gorseller(url):
    rel = url[len(SITE):]
    f = os.path.join(ROOT, rel, "index.html")
    if not os.path.exists(f):
        return []
    s = open(f, encoding="utf-8").read()
    m = re.search(r"<main.*?</main>", s, re.S)
    s = m.group(0) if m else s
    out = []
    for src in re.findall(r'<img[^>]+src="([^"]+)"', s):
        if src.startswith("http"):
            continue
        u = urljoin(url, src)
        if "/images/ig/" in u or "/images/shop/" in u:
            continue
        if u not in out:
            out.append(u)
    return out[:20]

toplam = 0
def ekle(m):
    global toplam
    blok = m.group(0)
    loc = re.search(r"<loc>(.*?)</loc>", blok).group(1)
    g = gorseller(loc)
    toplam += len(g)
    if not g:
        return blok
    ek = "".join(f"\n    <image:image><image:loc>{u}</image:loc></image:image>" for u in g)
    return blok.replace("\n  </url>", ek + "\n  </url>")

sm = re.sub(r"  <url>.*?\n  </url>", ekle, sm, flags=re.S)
open(sm_path, "w", encoding="utf-8").write(sm)
print(f"{toplam} görsel eklendi")
