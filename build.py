#!/usr/bin/env python3
"""
かなえデンタルクリニック  static site builder
Generates every page from shared header / footer / card markup so that the
card interaction, fixed menu and credit stay identical on all pages.

  python3 build.py            -> writes *.html, sitemap.xml, robots.txt into this folder

Set PREVIEW = False before the site goes live on kanaedental.com (removes noindex).
Website designed by Silver Fox Production ATL, Inc.
"""
import hashlib, html, json, pathlib

ROOT = pathlib.Path(__file__).parent
PREVIEW = True                       # proposal site: keep out of search engines
SITE_URL = "https://kanaedental.com/"  # official domain (used for canonical / OGP / sitemap at launch)

def ver(p):
    return hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:8]

CSS_V, JS_V = ver("assets/css/site.css"), ver("assets/js/site.js")
e = html.escape

CLINIC = "かなえデンタルクリニック"
TEL, TEL_LINK = "06-6608-6480", "tel:0666086480"
LINE = "https://lin.ee/Xxc0RIG"
LINE_ART = "https://lin.ee/fnCpK9g"
MAP = "https://goo.gl/maps/kgC6dXLPrkuXsbDM7"
ADDR = "大阪市住吉区長居西2-11-14"
BLOG = "https://ameblo.jp/kanaedental/"
SNS = {
    "instagram": "https://www.instagram.com/kanaedental/",
    "facebook": "https://www.facebook.com/%E3%81%8B%E3%81%AA%E3%81%88%E3%83%87%E3%83%B3%E3%82%BF%E3%83%AB%E3%82%AF%E3%83%AA%E3%83%8B%E3%83%83%E3%82%AF-279005318820159/",
    "report": "https://report.clinic/detail/L_3020732",
    "x": "https://twitter.com/hashtag/%E3%81%8B%E3%81%AA%E3%81%88%E3%83%87%E3%83%B3%E3%82%BF%E3%83%AB%E3%82%AF%E3%83%AA%E3%83%8B%E3%83%83%E3%82%AF",
}

ICON = {
 "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "line": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3.1.7 0 1l-.1.9c0 .3-.2 1 .9.5s6-3.5 8.2-6C21.5 14.2 22 12.7 22 11c0-4.4-4.5-8-10-8Zm-3.6 10.4H6.5a.5.5 0 0 1-.5-.5V9.1a.5.5 0 0 1 1 0v3.3h1.4a.5.5 0 0 1 0 1Zm2-.5a.5.5 0 0 1-1 0V9.1a.5.5 0 0 1 1 0Zm4.6 0a.5.5 0 0 1-.9.3l-2-2.7v2.4a.5.5 0 0 1-1 0V9.1a.5.5 0 0 1 .9-.3l2 2.7V9.1a.5.5 0 0 1 1 0Zm3.1-2.4a.5.5 0 0 1 0 1h-1.4v.9h1.4a.5.5 0 0 1 0 1h-1.9a.5.5 0 0 1-.5-.5V9.1a.5.5 0 0 1 .5-.5h1.9a.5.5 0 0 1 0 1h-1.4v.9Z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "train": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="3" width="14" height="13" rx="3"/><path d="M5 10h14M8 20l2-4M16 20l-2-4"/></svg>',
 "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "facebook": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8.5c0-.3.2-.5.5-.5Z"/></svg>',
 "report": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/></svg>',
 "x": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.7 3h3.1l-6.8 7.8L22 21h-6.3l-4.9-6.4L5.2 21H2.1l7.3-8.3L1.8 3h6.4l4.4 5.9L17.7 3Zm-1.1 16.2h1.7L7.5 4.7H5.7l10.9 14.5Z"/></svg>',
 "blog": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20h4L19 9l-4-4L4 16v4Z"/><path d="M13.5 6.5l4 4"/></svg>',
}

NAV = [
    ("index.html", "HOME"),
    ("dental.html", "歯科診療"),
    ("artmakeup.html", "アートメイク"),
    ("beauty-injections.html", "美容注射と点滴"),
    ("staff.html", "スタッフ紹介"),
    ("testimonials.html", "患者さんの声"),
    ("contacts.html", "ご予約とお問い合わせ"),
]

HOURS_JSON = [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Thursday", "Friday"], "opens": "10:00", "closes": "13:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Thursday", "Friday"], "opens": "15:00", "closes": "19:30"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Wednesday", "opens": "10:00", "closes": "13:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:30", "closes": "13:00"},
]
ORG = {
    "@context": "https://schema.org", "@type": "Dentist", "name": CLINIC, "alternateName": "医療法人美戸会 かなえデンタルクリニック",
    "url": SITE_URL, "telephone": "+81-6-6608-6480", "image": SITE_URL + "assets/img/og.jpg", "logo": SITE_URL + "assets/img/logo.png",
    "address": {"@type": "PostalAddress", "streetAddress": "長居西2-11-14", "addressLocality": "大阪市住吉区", "addressRegion": "大阪府", "addressCountry": "JP"},
    "openingHoursSpecification": HOURS_JSON, "sameAs": [SNS["instagram"], SNS["facebook"], SNS["report"], BLOG],
    "medicalSpecialty": ["Dentistry", "PediatricDentistry", "Orthodontics"],
}

def ext(url, label, cls="", icon=None):
    i = ICON.get(icon, "") if icon else ""
    return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{i}{label}</a>'

# ------------------------------------------------------------------ shell
def head(page, title, desc, crumbs=None, extra_ld=None):
    robots = '<meta name="robots" content="noindex, nofollow">' if PREVIEW else ""
    canon = "" if PREVIEW else f'<link rel="canonical" href="{SITE_URL}{"" if page == "index.html" else page}">'
    lds = [ORG]
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + ("" if p == "index.html" else p)} for i, (p, n) in enumerate(crumbs)]})
    if extra_ld:
        lds.append(extra_ld)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f'''<!DOCTYPE html>
<html lang="ja" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="claude:search" content="Renewal proposal website for a dental and lip art make clinic in Nagai, Osaka. Visitors browse treatments, art make, beauty injections, staff, voices and booking through rounded photo cards that open, swipe and close. Soft pastel gradient pages with a pink brand menu bar, split photo hero and editorial layout.">
<meta name="description" content="{e(desc)}">
{robots}{canon}
<meta name="theme-color" content="#b83a78">
<meta property="og:type" content="{"website" if page == "index.html" else "article"}">
<meta property="og:site_name" content="{CLINIC}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE_URL}{"" if page == "index.html" else page}">
<meta property="og:image" content="{SITE_URL}assets/img/og.jpg">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/icons/favicon.ico" sizes="any">
<link rel="icon" href="assets/icons/favicon-32.png" type="image/png">
<link rel="apple-touch-icon" href="assets/icons/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap">
<link rel="stylesheet" href="assets/css/site.css?v={CSS_V}">
{ld}
</head>
<body>
<a class="skip" href="#main">本文へスキップ</a>
'''

def header(page):
    links = "".join(
        f'<a href="{p}"{" aria-current=\"page\"" if p == page else ""}>{n}</a>' for p, n in NAV)
    links += f'<a href="{BLOG}" target="_blank" rel="noopener">ブログ</a>'
    return f'''<header class="site-header">
  <div class="bar">
    <a class="brand" href="index.html" aria-label="{CLINIC} トップページ"><img src="assets/img/logo.png" alt="{CLINIC} 医療法人 美戸会" width="397" height="179"></a>
    <nav class="gnav" id="gnav" aria-label="メインメニュー">{links}</nav>
    <div class="hd-cta">
      <a class="btn btn-ghost" href="{TEL_LINK}">{ICON["tel"]}{TEL}</a>
      <a class="btn btn-white" href="{LINE}" target="_blank" rel="noopener">{ICON["line"]}<span>LINE<span class="lbl-long">で</span>予約</span></a>
    </div>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="gnav" aria-label="メニューを開く"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
'''

def footer():
    nav = "".join(f'<li><a href="{p}">{n}</a></li>' for p, n in NAV)
    soc = "".join(f'<a href="{SNS[k]}" target="_blank" rel="noopener" aria-label="{lbl}">{ICON[k]}</a>' for k, lbl in
                  [("instagram", "Instagram"), ("facebook", "Facebook"), ("report", "美容医療の口コミ広場"), ("x", "X（旧Twitter）")])
    return f'''</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="ft-grid">
      <div class="ft-about">
        <img class="ft-logo" src="assets/img/logo.png" alt="{CLINIC}" width="397" height="179" loading="lazy">
        <p class="ft-addr">{ADDR}<br>JR長居駅・地下鉄御堂筋線 長居駅より徒歩5分<br>TEL <a href="{TEL_LINK}">{TEL}</a>（ムシバゼロ）</p>
        <div class="socials">{soc}</div>
      </div>
      <div>
        <h2>MENU</h2>
        <ul>{nav}<li><a href="{BLOG}" target="_blank" rel="noopener">ブログ（Ameba）</a></li></ul>
      </div>
      <div>
        <h2>RESERVATION</h2>
        <ul>
          <li><a href="{LINE}" target="_blank" rel="noopener">ご予約・お問い合わせ LINE@</a></li>
          <li><a href="{LINE_ART}" target="_blank" rel="noopener">アートメイク専用 LINE@</a></li>
          <li><a href="{TEL_LINK}">お電話 {TEL}</a></li>
          <li><a href="{MAP}" target="_blank" rel="noopener">Googleマップで見る</a></li>
        </ul>
        <p class="note" style="margin-top:14px">休診日：日曜日・祝日</p>
      </div>
    </div>
    <div class="ft-bottom">
      <small>© 2026 大阪市住吉区長居の歯科・アートメイクのかなえデンタルクリニック</small>
      <p class="credit">Website designed by <b><a href="https://silverfoxpro.com/jap/" target="_blank" rel="noopener">Silver Fox Production ATL, Inc.</a></b></p>
    </div>
  </div>
</footer>
<script src="assets/js/site.js?v={JS_V}" defer></script>
</body>
</html>
'''

# ------------------------------------------------------------------ parts
def card(cid, title, summary, detail, photo=None, pos="50% 50%", alt="", tag="", more="詳しく見る", ar=None, extra_ph=None):
    ph = ""
    if photo:
        style = f' style="--ar:{ar}"' if ar else ""
        ph = f'<div class="ph"{style}><img src="{photo}" alt="{e(alt)}" loading="lazy" decoding="async" style="object-position:{pos}"></div>'
    elif extra_ph:
        ph = extra_ph
    data_photo = f' data-photo="{photo}" data-pos="{pos}" data-alt="{e(alt)}"' if photo else ""
    tg = f'<span class="tag">{tag}</span>' if tag else ""
    return f'''<article class="card rv" id="{cid}" data-card{data_photo}>
  {ph}<div class="tx">{tg}<h3><button type="button" class="stretch" aria-haspopup="dialog">{title}</button></h3><p class="sum">{summary}</p><span class="more" aria-hidden="true">{more}</span></div>
  <div class="detail">{detail}</div>
</article>'''

def deck(name, cards, cols=3, size="large", vw=720, vh=760, mar="2.2/1", fit="cover", extra=""):
    return f'<div class="deck cols-{cols} {size}" data-deck="{e(name)}" data-vw="{vw}" data-vh="{vh}" data-mar="{mar}" data-fit="{fit}" {extra}>' + "\n".join(cards) + "</div>"

def price_block(title, rows, open_=False):
    trs = []
    for r in rows:
        if isinstance(r, str):
            trs.append(f'<tr class="row-note"><td colspan="2">{r}</td></tr>')
        else:
            trs.append(f"<tr><td>{r[0]}</td><td>{r[1]}</td></tr>")
    return f'<details{" open" if open_ else ""}><summary>{title}</summary><table>{"".join(trs)}</table></details>'

def cta_band(art=False):
    line2 = f'<a class="btn btn-soft" href="{LINE_ART}" target="_blank" rel="noopener">{ICON["line"]}アートメイク専用 LINE@</a>'
    return f'''<section class="section tight-top"><div class="wrap">
<div class="cta-band rv">
  <div>
    <span class="kicker">RESERVATION</span>
    <h2>ご予約・ご相談はお気軽に</h2>
    <p>ご予約・お問い合わせはLINE@またはお電話で承ります。LINEでは①お名前（フリガナ）②電話番号③ご希望のお日にち（候補日3つ）をお送りください。</p>
  </div>
  <div class="acts">
    <a class="btn btn-line" href="{LINE}" target="_blank" rel="noopener">{ICON["line"]}LINE@で予約・お問い合わせ</a>
    {line2}
    <a class="tel-big" href="{TEL_LINK}">{TEL}<small style="font-size:13px;font-family:var(--jp);font-weight:500;margin-left:8px;color:var(--ink-soft)">（ムシバゼロ）</small></a>
  </div>
</div></div></section>'''

HOURS_TABLE = '''<table class="hours">
<thead><tr><th scope="col">診療時間</th><th scope="col">月</th><th scope="col">火</th><th scope="col">水</th><th scope="col">木</th><th scope="col">金</th><th scope="col">土</th><th scope="col">日・祝</th></tr></thead>
<tbody>
<tr><th scope="row">10:00〜13:00</th><td class="on">●</td><td class="on">●</td><td class="on">●</td><td class="on">●</td><td class="on">●</td><td class="on">▲</td><td class="off">休</td></tr>
<tr><th scope="row">15:00〜19:30</th><td class="on">●</td><td class="on">●</td><td class="off">—</td><td class="on">●</td><td class="on">●</td><td class="off">—</td><td class="off">休</td></tr>
</tbody></table>
<p class="note" style="margin-top:10px">▲ 土曜日は9:30〜13:00　／　水曜日は午前のみ（10:00〜13:00）<br>午後の最終受付は19:00まで　／　休診日：日曜日・祝日</p>'''

def page_hero(page, h1, lead, photo=None, pos="50% 50%", alt="", chips=None):
    crumbs = f'<nav class="crumbs" aria-label="パンくずリスト"><a href="index.html">HOME</a><span aria-hidden="true">›</span><span aria-current="page">{h1}</span></nav>'
    ch = ""
    if chips:
        ch = '<div class="chips">' + "".join(f'<a href="#{a}">{t}</a>' for a, t in chips) + "</div>"
    ph = f'<div class="ph-photo rv d1"><img src="{photo}" alt="{e(alt)}" style="object-position:{pos}" fetchpriority="high"></div>' if photo else ""
    style = '' if photo else ' style="grid-template-columns:1fr"'
    return f'''<section class="page-hero"><div class="wrap"><div class="inner"{style}>
  <div class="rv">{crumbs}<h1>{h1}</h1><p class="lead">{lead}</p>{ch}</div>
  {ph}
</div></div></section>'''

def write(name, content):
    (ROOT / name).write_text(content, encoding="utf-8")
    print("wrote", name)

def act_reserve(art=False):
    a = f'<a class="btn btn-line" href="{LINE}" target="_blank" rel="noopener">{ICON["line"]}LINE@で予約</a>'
    if art:
        a = f'<a class="btn btn-line" href="{LINE_ART}" target="_blank" rel="noopener">{ICON["line"]}アートメイク専用LINE@</a>'
    return f'<div class="actions">{a}<a class="btn btn-soft" href="{TEL_LINK}">{ICON["tel"]}{TEL}</a></div>'

import content  # page bodies live in content.py
content.build(globals())
