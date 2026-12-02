"""Builds the installable web app in docs/ from src/page.html.

src/page.html is the page body (the same file published as the claude.ai artifact).
This wraps it in a full HTML document, points it at the local copy of JSZip,
links the web app manifest and icons, and stamps the version from package.json
into the offline worker so installed copies pick up the update.

Run: python3 tools/make_web.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN_TAG = '<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>'

HEAD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Price 3D prints from every real cost: filament, power, printer wear, failed prints, your time, design, packaging, shipping, overhead and selling fees.">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#192026" media="(prefers-color-scheme: dark)">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icons/favicon.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Price Bench">
<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head><body>
"""


def main():
    with open(os.path.join(ROOT, 'package.json')) as f:
        version = json.load(f)['version']
    with open(os.path.join(ROOT, 'src', 'page.html')) as f:
        body = f.read()
    if CDN_TAG not in body:
        raise SystemExit('src/page.html no longer loads JSZip from the CDN tag this script expects')
    body = body.replace(CDN_TAG, '<script src="jszip.min.js"></script>')
    with open(os.path.join(ROOT, 'docs', 'index.html'), 'w') as f:
        f.write(HEAD + body + '\n</body></html>\n')
    with open(os.path.join(ROOT, 'tools', 'sw.template.js')) as f:
        sw = f.read().replace('__VERSION__', version)
    with open(os.path.join(ROOT, 'docs', 'sw.js'), 'w') as f:
        f.write(sw)
    print('docs/ built for version', version)


if __name__ == '__main__':
    main()
