"""Search-engine metadata for both sites: titles, descriptions, Open Graph, JSON-LD, sitemap."""
import json

REVE_BASE = 'https://revedojo.net/'
BST_BASE = 'https://backspin-tokyo.com/'

# (title, description) per page and language
META = {
 'reve': {
  'index.html': {
   'ja': ('葛西の卓球教室・卓球道場｜RÊVE DOJO 礼武道場（東京都江戸川区）',
          '東京都江戸川区・葛西駅徒歩7分の卓球教室「RÊVE DOJO（礼武道場）」。小・中学生のジュニア育成から大人の初心者・テーマ別教室、個人レッスンまで。全国大会出場のべ304名。ジュニア体験1時間1,100円、大人は見学自由。'),
   'en': ('Table Tennis School in Kasai, Tokyo | RÊVE DOJO',
          'RÊVE DOJO is a table tennis dojo 7 minutes from Kasai Station, Edogawa, Tokyo. Junior development, adult classes for beginners and private lessons. 304 national-level entries since 2010. Junior trial ¥1,100.'),
   'zh': ('东京葛西乒乓球教室·道场｜RÊVE DOJO 礼武道场',
          'RÊVE DOJO（礼武道场）位于东京都江户川区，距葛西站步行7分钟。提供青少年培养、成人初学者主题课程及私教课。创立以来累计304人次参加全国大赛。青少年体验1小时1,100日元。'),
   'ko': ('도쿄 가사이 탁구 교실·탁구 도장｜RÊVE DOJO 레이부 도장',
          '도쿄도 에도가와구 가사이역 도보 7분의 탁구 교실 RÊVE DOJO(레이부 도장). 초·중학생 주니어 육성부터 성인 초보자 테마별 교실, 개인 레슨까지. 전국대회 출전 연인원 304명. 주니어 체험 1시간 1,100엔.'),
  },
  'results.html': {
   'ja': ('大会実績｜葛西の卓球道場 RÊVE DOJO 礼武道場', None),
   'en': ('Results | RÊVE DOJO, Table Tennis in Kasai, Tokyo', None),
   'zh': ('比赛成绩｜东京葛西乒乓球道场 RÊVE DOJO 礼武道场', None),
   'ko': ('대회 실적｜도쿄 가사이 탁구 도장 RÊVE DOJO', None),
  },
  'shop.html': {
   'ja': ('オンラインショップ｜RÊVE DOJO 礼武道場', None),
   'en': ('Online Shop | RÊVE DOJO', None),
   'zh': ('网上商店｜RÊVE DOJO 礼武道场', None),
   'ko': ('온라인 숍｜RÊVE DOJO 레이부 도장', None),
  },
  'supporters.html': {
   'ja': ('サポーターズクラブ｜RÊVE DOJO 礼武道場（江戸川区の少年卓球クラブ）', None),
   'en': ('Supporters Club | RÊVE DOJO', None),
   'zh': ('支持者俱乐部｜RÊVE DOJO 礼武道场', None),
   'ko': ('서포터즈 클럽｜RÊVE DOJO 레이부 도장', None),
  },
  'tokushoho.html': {
   'ja': ('特定商取引法に基づく表記｜RÊVE DOJO 礼武道場', None),
   'en': ('Legal Notice | RÊVE DOJO', None),
   'zh': ('基于特定商业交易法的标示｜RÊVE DOJO 礼武道场', None),
   'ko': ('특정상거래법에 따른 표기｜RÊVE DOJO', None),
  },
 },
 'bst': {
  'index.html': {
   'ja': ('西船橋の卓球スクール＆卓球バー｜バックスピントーキョー Backspin Tokyo',
          '西船橋駅徒歩5分・京成西船駅徒歩2〜3分の卓球スペース「バックスピントーキョー」。昼は大人・シニア・初心者向けの卓球レッスンと健康サークル、夜はお酒と光る卓球を楽しめる卓球BAR。貸切・パーティー最大30名。'),
   'en': ('Table Tennis School and Ping Pong Bar in Nishi-Funabashi | Backspin Tokyo',
          'Backspin Tokyo, 5 minutes from Nishi-Funabashi Station. Table tennis lessons for adults, seniors and beginners by day; a ping pong bar with drinks and glow-in-the-dark table tennis by night. Private hire for up to 30.'),
   'zh': ('西船桥乒乓球学校＆乒乓球吧｜Backspin Tokyo',
          'Backspin Tokyo 距西船桥站步行5分钟。白天提供面向成人、长者与初学者的乒乓球课程和健康社团，晚上是可边喝酒边打“发光乒乓球”的乒乓球吧。最多30人可包场。'),
   'ko': ('니시후나바시 탁구 스쿨 & 탁구 바｜백스핀 도쿄 Backspin Tokyo',
          '니시후나바시역 도보 5분의 탁구 공간 백스핀 도쿄. 낮에는 성인·시니어·초보자를 위한 탁구 레슨과 건강 서클, 밤에는 술과 빛나는 탁구를 즐기는 탁구 BAR. 최대 30명 대관 가능.'),
  },
 },
}

OG_IMAGE = {'reve': REVE_BASE + 'images/hero.jpg',
            'bst': BST_BASE + 'images/watermarked_img_4039250489618907861.jpg'}
SITE_NAME = {'reve': 'RÊVE DOJO 礼武道場', 'bst': 'Backspin Tokyo'}
OG_LOCALE = {'ja': 'ja_JP', 'en': 'en_US', 'zh': 'zh_CN', 'ko': 'ko_KR'}

LD = {
 'reve': {
  "@context": "https://schema.org",
  "@type": "SportsActivityLocation",
  "@id": REVE_BASE + "#dojo",
  "name": "RÊVE DOJO 礼武道場",
  "alternateName": ["礼武道場", "礼武卓球道場", "レイブ道場", "RÊVE DOJO"],
  "description": "東京都江戸川区・葛西駅徒歩7分の卓球教室・卓球道場。ジュニア育成、大人のテーマ別教室、個人レッスン。",
  "url": REVE_BASE,
  "image": OG_IMAGE['reve'],
  "logo": REVE_BASE + "images/kamon.svg",
  "telephone": "+81-70-8958-5090",
  "email": "revedojo@gmail.com",
  "foundingDate": "2010",
  "address": {"@type": "PostalAddress", "postalCode": "134-0083", "addressRegion": "東京都",
              "addressLocality": "江戸川区", "streetAddress": "中葛西2丁目24-12 丸栄輸送3F", "addressCountry": "JP"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
      "opens": "10:00", "closes": "18:00"}],
  "founder": {"@type": "Person", "name": "原田隆雅"},
  "parentOrganization": {"@type": "Organization", "name": "株式会社 礼武道場"},
  "priceRange": "¥1,100〜¥38,000",
  "sameAs": ["https://www.youtube.com/channel/UCk8QfenYyQkn_2rV78OgtzA", "https://lin.ee/5Swec1q", BST_BASE],
 },
 'bst': {
  "@context": "https://schema.org",
  "@type": ["SportsActivityLocation", "BarOrPub"],
  "@id": BST_BASE + "#venue",
  "name": "Backspin Tokyo バックスピントーキョー",
  "alternateName": ["バックスピントーキョー", "バックスピン東京", "Backspin Tokyo"],
  "description": "西船橋駅徒歩5分の卓球スクール＆卓球BAR。大人・シニア・初心者の卓球レッスン、光る卓球、貸切パーティー。",
  "url": BST_BASE,
  "image": OG_IMAGE['bst'],
  "telephone": "+81-70-8386-4007",
  "email": "backspin.tokyo@gmail.com",
  "address": {"@type": "PostalAddress", "postalCode": "273-0031", "addressRegion": "千葉県",
              "addressLocality": "船橋市", "streetAddress": "西船4-16-1 幸伸ビル1F", "addressCountry": "JP"},
  "priceRange": "¥1,100〜¥6,600",
  "sameAs": [REVE_BASE, "https://lin.ee/5Swec1q", "https://www.youtube.com/channel/UCk8QfenYyQkn_2rV78OgtzA"],
 },
}

def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')

def page_url(base, lang, page):
    name = '' if page == 'index.html' else page
    return base + ('' if lang == 'ja' else lang + '/') + name

def head(site, lang, page, base, existing_desc):
    title, desc = META[site][page][lang]
    desc = desc or existing_desc
    url = page_url(base, lang, page)
    tags = [f'<link rel="canonical" href="{url}">',
            f'<meta property="og:type" content="website">',
            f'<meta property="og:site_name" content="{esc(SITE_NAME[site])}">',
            f'<meta property="og:title" content="{esc(title)}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{OG_IMAGE[site]}">',
            f'<meta property="og:locale" content="{OG_LOCALE[lang]}">',
            '<meta name="twitter:card" content="summary_large_image">']
    if desc:
        tags.append(f'<meta property="og:description" content="{esc(desc)}">')
    if page == 'index.html':
        tags.append('<script type="application/ld+json">' + json.dumps(LD[site], ensure_ascii=False) + '</script>')
    return title, desc, ''.join(tags)

def sitemap(base, pages, langs, html_lang):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in pages:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{html_lang[l]}" href="{page_url(base, l, page)}"/>' for l in langs)
        for l in langs:
            out.append(f'<url><loc>{page_url(base, l, page)}</loc>{alts}</url>')
    out.append('</urlset>')
    return '\n'.join(out) + '\n'
