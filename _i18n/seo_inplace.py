import sys, os, re
sys.path.insert(0, '/home/claude/i18n')
import build, seo
build.guard()   # sitemap.xml を古い内容で上書きするため、通常は止める
root, site = sys.argv[1], sys.argv[2]
cfg = build.SITES[site]
for page in cfg['pages']:
    for lang in build.LANGS:
        f = os.path.join(root, page) if lang == 'ja' else os.path.join(root, lang, page)
        t = open(f, encoding='utf-8').read()
        if 'og:title' in t: print('skip', f); continue
        t = build.apply_seo(t, site, lang, page, cfg['base'])
        open(f, 'w', encoding='utf-8').write(t)
open(os.path.join(root, 'sitemap.xml'), 'w').write(seo.sitemap(cfg['base'], cfg['pages'], build.LANGS, build.HTML_LANG))
open(os.path.join(root, 'robots.txt'), 'w').write(f"User-agent: *\nDisallow: /_i18n/\n\nSitemap: {cfg['base']}sitemap.xml\n")
