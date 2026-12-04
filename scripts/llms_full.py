#!/usr/bin/env python3
"""llms-full.txt üretir: sitemap.xml'deki her sayfanın <main> metnini düz metin/Markdown olarak birleştirir.

Kullanım (depo kökünde): python3 scripts/llms_full.py
Sayfa eklendiğinde ya da metni değiştiğinde yeniden çalıştırın ve llms-full.txt'yi commit edin.
"""
import html, os, re
from html.parser import HTMLParser

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://edenfloralart.com'
ATLA = {'script', 'style', 'noscript', 'svg', 'button'}
BOS = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'wbr'}
BLOK = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'summary', 'figcaption', 'tr', 'blockquote', 'dt', 'dd'}


class Metin(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.main = 0
        self.atla = 0
        self.nav = 0
        self.satirlar = []
        self.buf = []
        self.etiket = None
        self.gizli = []  # aria-hidden="true" ögelerinin etiket yığını

    def bosalt(self):
        t = re.sub(r'\s+', ' ', ''.join(self.buf)).strip()
        if t:
            on = {'h1': '# ', 'h2': '## ', 'h3': '### ', 'h4': '#### ', 'summary': '### ', 'li': '- '}.get(self.etiket, '')
            self.satirlar.append(on + t)
        self.buf = []
        self.etiket = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'main':
            self.main += 1
        if not self.main:
            return
        if self.gizli and tag not in BOS:
            self.gizli.append(tag)
        elif a.get('aria-hidden') == 'true' and tag not in BOS:
            self.gizli.append(tag)
        if tag in ATLA:
            self.atla += 1
        if tag == 'nav':
            self.nav += 1
        if tag in BLOK:
            self.bosalt()
            self.etiket = tag
        if tag in ('td', 'th') and self.buf:
            self.buf.append(' | ')

    def handle_endtag(self, tag):
        if not self.main:
            return
        if self.gizli:
            while self.gizli and self.gizli.pop() != tag:
                pass
        if tag in BLOK:
            self.bosalt()
        if tag in ATLA and self.atla:
            self.atla -= 1
        if tag == 'nav' and self.nav:
            self.nav -= 1
        if tag == 'main':
            self.bosalt()
            self.main -= 1

    def handle_data(self, data):
        if self.main and not self.atla and not self.nav and not self.gizli:
            self.buf.append(data)


def sayfa(url):
    yol = url[len(SITE):].strip('/')
    dosya = os.path.join(KOK, yol, 'index.html') if yol else os.path.join(KOK, 'index.html')
    h = open(dosya, encoding='utf-8').read()
    baslik = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)).strip()
    aciklama = re.search(r'<meta name="description" content="(.*?)"', h)
    p = Metin()
    p.feed(h)
    satirlar, onceki = [], None
    for s in p.satirlar:
        if s != onceki:
            satirlar.append(s)
        onceki = s
    govde = '\n'.join(satirlar)
    ust = f'URL: {url}\nBaşlık: {baslik}\n'
    if aciklama:
        ust += f'Açıklama: {html.unescape(aciklama.group(1))}\n'
    return ust + '\n' + govde


def main():
    sm = open(os.path.join(KOK, 'sitemap.xml'), encoding='utf-8').read()
    urls = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', sm)
    ozet = open(os.path.join(KOK, 'llms.txt'), encoding='utf-8').read().split('\n## ')[0].strip()
    parcalar = [ozet.replace('# Eden Floral Art', '# Eden Floral Art: tüm sayfaların metni', 1),
                f'Bu dosya {len(urls)} sayfanın görünür metnini içerir (menü, form ve betikler hariç). Kısa özet: {SITE}/llms.txt']
    for u in urls:
        parcalar.append('---\n\n' + sayfa(u))
    open(os.path.join(KOK, 'llms-full.txt'), 'w', encoding='utf-8').write('\n\n'.join(parcalar).rstrip() + '\n')
    print(f'llms-full.txt: {len(urls)} sayfa')


if __name__ == '__main__':
    main()
