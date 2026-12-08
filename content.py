"""Page bodies for かなえデンタルクリニック. Text is carried over from kanaedental.com (2026-12 snapshot)."""

def build(g):
    card, deck, price_block, cta_band, page_hero, head, header, footer, write = (
        g["card"], g["deck"], g["price_block"], g["cta_band"], g["page_hero"], g["head"], g["header"], g["footer"], g["write"])
    ICON, LINE, LINE_ART, TEL, TEL_LINK, MAP, ADDR, HOURS_TABLE, act = (
        g["ICON"], g["LINE"], g["LINE_ART"], g["TEL"], g["TEL_LINK"], g["MAP"], g["ADDR"], g["HOURS_TABLE"], g["act_reserve"])
    IMG = "assets/img/"

    TAX_NOTE = "上記価格には消費税が加算されます。"
    CHANGE_NOTE = "料金は変更になることがあり、この料金表に反映されていない場合もあります。"

    # ================================================================ INDEX
    slides = [
        ("hero-family.webp", "60% 40%", "笑顔で寝そべる家族", "一生使える美しい歯", "むし歯・歯周病の治療から予防まで", "dental.html"),
        ("hero-smile.webp", "62% 30%", "頬に手をあてて微笑む女性", "お口周りを美しく", "歯が綺麗になったら、アートメイクでお口周りをさらに美しく", "artmakeup.html"),
        ("hero-beauty.webp", "40% 30%", "目を閉じて頬に手をそえる女性", "歯科医による美容治療", "お口周りはもちろん、お顔の各種美容注射や点滴も", "beauty-injections.html"),
    ]
    sl = "".join(
        f'<div class="slide{" on" if i == 0 else ""}"><img src="{IMG}{f}" alt="{a}" style="object-position:{p}" {"fetchpriority=\"high\"" if i == 0 else "loading=\"lazy\""} width="1200" height="639">'
        f'<div class="caption"><a class="pill" href="{h}" style="text-decoration:none;color:inherit"><b>{t}</b>{s}</a></div></div>'
        for i, (f, p, a, t, s, h) in enumerate(slides))
    dots = "".join(f'<button type="button" aria-label="{t}を表示"></button>' for (_, _, _, t, _, _) in slides)

    svc_cards = [
        card("svc-dental", "歯科診療", "むし歯や歯周病の治療、予防歯科、審美歯科、ホワイトニング、小児矯正まで。",
             f'''<p>一般的な歯科治療である虫歯や歯周病等の治療、ホワイトニング、矯正治療などのお悩みを解決いたします。乳幼児からお年寄りまで、歯とお口に関する病気の治療全般を行っています。</p>
<ul><li>一般歯科</li><li>予防歯科</li><li>審美歯科</li><li>ホワイトニング</li><li>小児矯正歯科</li></ul>
<div class="actions"><a class="btn btn-brand" href="dental.html">歯科診療の詳細を見る</a></div>''',
             photo=IMG + "shinbi.webp", pos="52% 50%", alt="白く整った歯で微笑む口元", tag="DENTAL"),
        card("svc-artmakeup", "アートメイク", "すっぴんでも続く、ナチュラルで立体感のあるリップアートメイク。",
             f'''<p>アートメイクによる口元の美しさ、すっぴんでも続くナチュラルで立体感のあるリップアートメイクを専門の医師が行っております。</p>
<p>当院のアートメイクは全て院長が行なっています。院長はアートメイク世界大会のリップ部門で日本人初の銅賞を受賞しています。</p>
<div class="actions"><a class="btn btn-brand" href="artmakeup.html">アートメイクの詳細を見る</a></div>''',
             photo=IMG + "artmakeup.webp", pos="50% 50%", alt="リップアートメイクの施術前と施術後", tag="ART MAKE"),
        card("svc-beauty", "美容注射と点滴", "お口周りはもちろん、お顔の各種美容注射や点滴も歯科医院だから安全安心です。",
             f'''<p>美容注射と点滴は、サプリなどでは摂取不可能な量の有効成分を体の内側から取り込むことができるインナービューティー療法です。肌のトラブルや身体の不調など、目的や症状に合わせて最適な有効成分をご提案いたします。</p>
<ul><li>ボツリヌス治療</li><li>ヒアルロン酸注射</li><li>ビタミン・ミネラル点滴</li><li>ダーマペン、メソセラピー、美白注射、にんにく注射、プラセンタ注射など</li></ul>
<div class="actions"><a class="btn btn-brand" href="beauty-injections.html">美容注射と点滴の詳細を見る</a></div>''',
             photo=IMG + "others.webp", pos="50% 40%", alt="両手で頬をつつむ女性の口元", tag="BEAUTY"),
    ]

    director_detail = f'''<p class="role" style="color:var(--ink-soft)">医療法人美戸会 理事長、歯科医師</p>
<p>北海道医療大学歯学部を卒業後、大阪歯科大学附属病院での研修、アメリカ・アトランタでの研修などを経て、平成24年3月にかなえデンタルクリニックを開業。</p>
<p>アートメイクにおいても繊細な技術を持ち、世界的に評価されています。当院のアートメイクは全て院長が行なっています。</p>
<div class="actions"><a class="btn btn-brand" href="staff.html">経歴・所属学会を見る</a></div>'''

    news_ph = lambda d, c: f'<div class="ph" style="--ar:16/7;background:linear-gradient(120deg,{c});display:grid;place-items:center"><span style="font-family:var(--en);font-weight:800;font-size:clamp(20px,2.4vw,30px);letter-spacing:.06em;color:#9c2e65">{d}</span></div>'
    news_cards = [
        card("news-11th", "開業11周年を迎えました", "地域の皆さまのお陰をもちまして、クリニック開業11周年を迎えることができました。",
             '''<p class="news-date">2023.09.26</p>
<p>大阪市住吉区長居の歯科 かなえデンタルクリニックでは、地域の皆さまのお陰をもちまして、クリニック開業11周年を迎えることができました。誠にありがとうございます。</p>''',
             extra_ph=news_ph("2023.09.26", "#fbe1ee,#f1ecfb"), tag="NEWS", more="お知らせを読む"),
        card("news-halloween", "ハロウィンキャンペーン", "ダーマペン StemC'rum SR（GF＋幹細胞）、メソガンを特別価格でご提供（2023年10月末までにご来院の方限定）。",
             f'''<p class="news-date">2023.09.26</p>
<p>ハロウィンキャンペーンをします！</p>
<h4>ダーマペン StemC'rum SR（GF＋幹細胞）</h4>
<p>通常価格 ¥38,500 のところ <b>¥26,950</b></p>
<h4>メソガン</h4>
<p><b>¥32,450</b> にてご提供させていただきます。</p>
<p>10月末までにご来院いただける方限定となっております。お安くできる時に、是非皆様のご来院をお待ちしております。</p>
<p>施術ご希望の方は、かなえデンタルのLINE@までご連絡をお願いいたします。</p>
<h4>メッセージ内容</h4>
<ul><li>お名前（フリガナ）</li><li>電話番号</li><li>ご希望のお日にち（候補日3つ）</li></ul>
<div class="actions"><a class="btn btn-line" href="{LINE}" target="_blank" rel="noopener">{ICON["line"]}LINE@</a><a class="btn btn-soft" href="{LINE_ART}" target="_blank" rel="noopener">{ICON["line"]}アートメイク専用LINE@</a></div>''',
             extra_ph=news_ph("HALLOWEEN", "#fff1d6,#fbe1ee"), tag="CAMPAIGN", more="お知らせを読む"),
    ]

    index = head("index.html", "大阪市住吉区長居の歯科・アートメイクのかなえデンタルクリニック",
                 "大阪市住吉区長居のかなえデンタルクリニックでは、一般的な歯科治療である虫歯や歯周病等の治療、ホワイトニング、矯正治療などのお悩みを解決いたします。また、アートメイクによる口元の美しさ、すっぴんでも続くナチュラルで立体感のあるリップアートメイクも専門の医師が行っております。")
    index += header("index.html")
    index += f'''
<section class="hero"><div class="wrap"><div class="split">
  <div class="copy rv">
    <span class="kicker">KANAE DENTAL CLINIC · NAGAI, OSAKA</span>
    <h1>一生使える<br><span class="accent">美しい歯</span></h1>
    <p class="lead">大阪市住吉区長居のかなえデンタルクリニックでは、虫歯や歯周病等の治療、ホワイトニング、矯正治療などのお悩みを解決いたします。口元を美しく整えるリップアートメイクも、専門の医師が行っております。</p>
    <div class="cta">
      <a class="btn btn-line" href="{LINE}" target="_blank" rel="noopener">{ICON["line"]}LINE@で予約</a>
      <a class="btn btn-soft" href="{TEL_LINK}">{ICON["tel"]}{TEL}</a>
    </div>
    <div class="facts">
      <span>{ICON["train"]}JR・地下鉄御堂筋線 長居駅より徒歩5分</span>
      <span>{ICON["clock"]}日曜日・祝日休診</span>
    </div>
  </div>
  <div class="visual rv d1" aria-roledescription="スライドショー">
    {sl}
    <div class="caption" style="pointer-events:none;justify-content:flex-end;top:18px;bottom:auto"><div class="dots" style="pointer-events:auto">{dots}</div></div>
  </div>
</div></div></section>

<section class="section tight-top"><div class="wrap intro">
  <p class="big rv">歯の治療から、<br><em>口元の美しさ</em>まで。<br>専門医・専門スタッフに<br>いつでもご相談ください。</p>
  <div class="body rv d1">
    <p>かなえデンタルクリニックは、一般的な歯科治療である虫歯や歯周病等の治療、ホワイトニング、矯正治療などに対応する、大阪市住吉区長居の歯科医院です。</p>
    <p>歯が綺麗になったら、アートメイクでお口周りをさらに美しく。すっぴんでも続くナチュラルで立体感のあるリップアートメイクも、専門の医師が行っております。お口周りはもちろん、お顔の各種美容注射や点滴も、歯科医院だから安全安心です。</p>
    <p class="note">一般歯科、予防歯科、審美歯科、ホワイトニング、小児矯正歯科、アートメイク（リップ）、美容注射・点滴（ボツリヌス治療、ヒアルロン酸注射、ビタミン・ミネラル点滴）</p>
  </div>
</div></section>

<section class="section" id="services" style="padding-top:0"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">TREATMENTS</span><h2>診療のご案内</h2></div><p>カードをタップすると概要をご覧いただけます。左右のスワイプで次の診療内容へ切り替えられます。</p></div>
  {deck("診療のご案内", svc_cards, cols=3, size="small", vw=680, vh=720, mar="2.4/1")}
</div></section>

<section class="section tight-top"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">DOCTOR</span><h2>院長紹介</h2></div><p>アートメイクも含め、院長自らが施術を担当します。</p></div>
  <div data-deck="院長紹介" data-vw="640" data-vh="720" data-mar="16/10">
    <article class="director rv" id="doctor-kanae" data-card data-photo="{IMG}dr-kanae.webp" data-pos="50% 30%" data-alt="院長 倉岡香苗">
      <span class="ph"><img src="{IMG}dr-kanae.webp" alt="院長 倉岡香苗" loading="lazy" width="320" height="320"></span>
      <span class="tx">
        <span class="role">医療法人美戸会 理事長、歯科医師</span>
        <h3><button type="button" class="stretch" aria-haspopup="dialog">倉岡 香苗</button></h3>
        <span style="display:block;color:var(--ink-soft);font-size:15px">北海道医療大学歯学部卒業。大阪歯科大学附属病院、アメリカ・アトランタでの研修を経て、平成24年3月にかなえデンタルクリニックを開業。</span>
        <span class="badges"><span>アートメイク世界大会 2018 リップ部門 日本人初銅賞</span><span>国際 BEAUTY ART MAKE UP オリンピック大会 2019 金賞</span></span>
        <span class="more" aria-hidden="true" style="font-size:13px;font-weight:700;color:var(--brand-ink);display:inline-flex;margin-top:8px">プロフィールを見る</span>
      </span>
      <div class="detail">{director_detail}</div>
    </article>
  </div>
</div></section>

<section class="section tight-top" id="news"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">NEWS</span><h2>お知らせ</h2></div><p>最新情報はブログ・Instagramでもお知らせしています。</p></div>
  {deck("お知らせ", news_cards, cols=2, size="large", vw=640, vh=720)}
</div></section>

<section class="section tight-top" id="access"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">HOURS &amp; ACCESS</span><h2>診療時間・アクセス</h2></div><p>JR長居駅、地下鉄御堂筋線 長居駅より徒歩5分です。</p></div>
  <div class="two">
    <div class="panel rv">
      {HOURS_TABLE}
      <dl class="info-list" style="margin-top:22px">
        <dt>住所</dt><dd>{ADDR}</dd>
        <dt>電話</dt><dd><a href="{TEL_LINK}">{TEL}</a>（ムシバゼロ）</dd>
        <dt>アクセス</dt><dd>JR長居駅、地下鉄御堂筋線 長居駅より徒歩5分</dd>
      </dl>
      <div class="actions" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-soft" href="{MAP}" target="_blank" rel="noopener">{ICON["pin"]}Googleマップで開く</a></div>
    </div>
    <div class="map rv d1"><iframe title="かなえデンタルクリニックの地図" src="https://www.google.com/maps?q=%E5%A4%A7%E9%98%AA%E5%B8%82%E4%BD%8F%E5%90%89%E5%8C%BA%E9%95%B7%E5%B1%85%E8%A5%BF2-11-14&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</div></section>
{cta_band()}
'''
    index += footer()
    write("index.html", index)

    # ================================================================ DENTAL
    dental_cards = [
        card("dental-general", "一般歯科", "虫歯や歯の根、歯周病等の治療、さし歯、入れ歯など。乳幼児からお年寄りまで、訪問診察も。",
             f'''<p>一般的な歯科治療には、虫歯や歯の根、歯周病等の治療、さし歯、入れ歯などが含まれます。乳幼児からお年寄りまで、歯とお口に関する病気の治療全般を行っています。</p>
<p>また、加齢や障害のために歯医者に通うのが困難な方や、施設に入っている方の訪問診察や治療も行っています。</p>{act()}''',
             photo=IMG + "dental.webp", pos="72% 50%", alt="頬に手をあてる女性", tag="GENERAL"),
        card("dental-prevent", "予防歯科", "お口のトラブルが発生する前に。定期的なクリーニングで虫歯・歯周病の予防と早期発見を。",
             f'''<p>体の病気だけでなく、歯も虫歯や歯肉炎・歯周病などお口のトラブルが発生する前に原因を作らないように予防することが大切です。かなえデンタルクリニックでは、この予防歯科に力を入れています。</p>
<p>クリーニングを定期的に行うことにより、虫歯や歯周病の予防や早期発見に高い効果が得られます。日頃のセルフケアだけでは不十分になりがちな歯の汚れや歯垢・歯石をきれいに取り除きます。</p>{act()}''',
             photo=IMG + "yobo.webp", pos="66% 50%", alt="歯科検診を受ける口元", tag="PREVENTIVE"),
        card("dental-esthetic", "審美歯科", "銀歯を白くしたり、セラミック治療等で、歯を綺麗に美しく。自信を持って笑えるように。",
             f'''<p>見た目を良くすることを目的とする治療です。銀歯を白くしたり、セラミック治療等で、歯を綺麗に美しくします。</p>
<p>口元に自信がなくて歯を見せて笑えない、笑う時に口元に手を当ててしまうという人が、自信を持って笑えるようになり、精神面でも良好な効果をもたらします。</p>{act()}''',
             photo=IMG + "shinbi.webp", pos="52% 50%", alt="白い歯で微笑む口元", tag="ESTHETIC"),
        card("dental-whitening", "ホワイトニング", "当院で行う「オフィスホワイトニング」と、ご自宅でできる「ホームホワイトニング」。",
             f'''<p>薬剤により歯を白くするための施術のことです。ホワイトニングには2種類あります。</p>
<h4>オフィスホワイトニング</h4><p>当院で専用の薬剤とレーザーを使用して歯を白くします。</p>
<h4>ホームホワイトニング</h4><p>当院で歯型をとり、患者さんの歯並びに合ったマウストレーを作製。ご自宅でホワイトニング用の薬剤をマウストレーに入れて装着します。</p>
<p>オフィスホワイトニングとホームホワイトニングを併用することもできます。</p>{act()}''',
             photo=IMG + "whitening.webp", pos="62% 40%", alt="白い歯とシェードガイド", tag="WHITENING"),
        card("dental-kids", "小児矯正歯科", "プレオルソのマウスピース式矯正装置。家にいるときと寝ているときに装着するだけ。",
             f'''<p>プレオルソのマウスピース式矯正装置は、永久歯に生え替わる前に使うと効果が高く、「家にいるとき」と「寝ているとき」に装着するだけ。柔らかく取り外し可能なので、安心・安全に治療に取り組める子ども歯ならび矯正法です。</p>
<p>歯ならびだけでなく、口周りの筋肉機能を改善する訓練を同時に行うことができるため、歯並びが悪くなる原因の口呼吸や低位舌などの改善に効果があります。</p>{act()}''',
             photo=IMG + "kids.webp", pos="68% 35%", alt="歯を指さして笑う女の子", tag="KIDS"),
    ]
    dental_price = "".join([
        price_block("インレー（詰め物）", [("ハイブリット インレー", "¥20,000"), ("セラミック インレー", "¥40,000"), ("ゴールド インレー", "¥50,000")], True),
        price_block("クラウン（冠・差し歯）", [("ハイブリット クラウン", "¥60,000"), ("メタルボンド", "¥80,000"), ("メタルボンド カラーレス", "¥90,000"), ("ゴールド クラウン", "¥90,000"),
                                     ("オールセラミック（前歯）", "¥100,000"), ("オールセラミック（臼歯）", "¥80,000"), ("ファイバーコア", "¥15,000"),
                                     ("人工骨保填剤（セラソルプ）", "¥10,000"), ("診断用模型（ワックスアップ）", "¥10,000"), ("仮歯", "1本 ¥1,000")]),
        price_block("ホワイトニング", [("オフィス ホワイトニング 上下 3〜3", "各 ¥15,000"), ("1ヶ月以内 2回目以降 上下セット", "¥15,000"), ("ホーム ホワイトニング 上下", "各 ¥15,000"), ("ジェル代", "¥5,000")]),
        price_block("金属のばねを利用しない入れ歯", [("ノンクラスプ デンチャー", "1歯 ¥50,000")]),
        price_block("その他", [("フッ素塗布", "¥500"), ("ヤニ取り", "¥2,000"), ("ガムブリーチング 上下", "各 ¥3,000")]),
    ])
    p = head("dental.html", "歯科診療案内｜大阪市住吉区の歯科・アートメイクのかなえデンタルクリニック",
             "大阪住吉区のかなえデンタルクリニックでは、虫歯や歯の根を治療する根管治療、差し歯、歯周病等の歯科治療を行っております。乳幼児からご年配の方まで、私たち専門スタッフにお気軽にご相談ください。また、加齢や障害のために歯医者に通うのが困難な方や、施設に入っている方の訪問診察や治療も行っております。",
             crumbs=[("index.html", "HOME"), ("dental.html", "歯科診療")])
    p += header("dental.html")
    p += page_hero("dental.html", "歯科診療",
                   "虫歯や歯の根を治療する根管治療、差し歯、歯周病等の歯科治療を行っております。乳幼児からご年配の方まで、専門スタッフにお気軽にご相談ください。通院が困難な方や施設に入っている方の訪問診察・治療も行っております。",
                   IMG + "yobo.webp", "62% 50%", "歯科検診を受ける口元", chips=[("treatments", "診療内容"), ("price", "診療内容と料金")])
    p += f'''<section class="section tight-top" id="treatments"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">TREATMENTS</span><h2>診療内容</h2></div><p>一般歯科・予防歯科・審美歯科・ホワイトニング・小児矯正歯科。カードを開くと、左右のスワイプで順にご覧いただけます。</p></div>
  {deck("歯科診療の内容", dental_cards, cols=3, size="large", vw=720, vh=740, mar="2.4/1")}
</div></section>
<section class="section tight-top" id="price"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">PRICE</span><h2>診療内容と料金（自費診療）</h2></div><p>自費診療は、初診料 ¥2,000、再診料 ¥1,000です。自費診療のみ、クレジットカードでのお支払いが可能です。</p></div>
  <div class="price rv">{dental_price}
    <div class="fine"><p>＊自費診療は、初診料￥2,000、再診料￥1,000です。</p><p>＊自費診療のみ、クレジットカードでのお支払が可能です。</p><p>＊その他の料金はお問い合わせください。</p><p>＊{TAX_NOTE}</p><p>＊{CHANGE_NOTE}</p></div>
  </div>
</div></section>
{cta_band()}
'''
    p += footer()
    write("dental.html", p)

    # ================================================================ ARTMAKEUP
    art_cards = [
        card("art-medical", "医療アートメイクとは", "医療従事者が行う、持続性のある落ちにくいメイク。FDA認可の器具のみを使用しています。",
             f'''<p>アートメイクは医療行為であり、必ず医療従事者によって施術する事が義務づけられています。FDA認可を受けている器具のみを使用しているので、安心・安全な施術をご提供できます。施術のニードルは全て使い捨て、マシーン及びマシーンコードは、施術1回ごとに消毒を行っています。</p>
<p>医療アートメイクとは、持続性のある落ちにくいメイクの事をいい、刺青とは違います。皮膚の浅い部分に医療用のニードル（針）で微細な穴を開け、同時に専用の色素を入れて施術します。刺青は、色素を皮膚の深層に注入するので、半永久的に色が残りますが、医療アートメイクは、表皮と真皮のほぼ境目の皮膚のごく浅い部分に色を注入するため、定着年数は1〜3年。数年をかけて、少しずつ周りの皮膚に近づいていきますので、年齢に伴う皮膚の色の変化に対応できます。ですので、お化粧の流行、廃りに後悔することはありません。また、専用の麻酔を使用するため、痛みも感じにくいです。</p>
<p>自然な仕上がりにするために1度の施術だけでなく、3週間程の間隔を空けて2〜3回程度お越し頂くことをお勧めします。回数を重ね、少しずつ色を入れて定着させることで、他人に気づかれないようなクオリティーの高い仕上がりになります。水や汗などで落ちる事もなく、プールやスパ、スポーツ、寝起きの状態など素顔では少し困ってしまうような場所でも、美しい状態を保つことができるのが医療アートメイクです。</p>
<h4>施術後について</h4>
<ul><li>直後当日は腫れます。2〜3日で皮が剥けてきます。</li><li>色素沈着する可能性もありますが1ヶ月くらいで落ち着きます。</li><li>1〜2年くらいで代謝やライフスタイルにより徐々に薄くなりますが完全に消えることはありません。</li><li>極端なオーバーリップライン等はおススメしません。</li><li>ご相談しながらデザインを決めていきます。</li></ul>{act(True)}''',
             photo=IMG + "artmakeup.webp", pos="50% 50%", alt="リップアートメイクの施術前と施術後", tag="ART MAKE"),
        card("art-paramedical", "パラメディカルピグメンテーション", "傷跡などを色によって目立たなくさせる、医療補助的なアートメイクの技術です。",
             f'''<p>予期せぬ事故や手術により健常な皮膚の状態ではなくなった場合や、元々ある傷に色素沈着を施術することにより、元の状態に近づけるための『医療補助』的な役割を持つ行為です。パラメディカルピグメンテーションはアートメイクの技術の1つで、アメリカでは1970年代から行われている技術で、広く浸透しています。</p>
<p>アートメイクの目的が、既存の眉や目、リップをより美しくさせる事に視点を置いているのに対し、パラメディカルピグメンテーションは、無毛症などの先天的な皮膚疾患や、後天的な外傷、火傷、手術の傷跡などを、色によってその傷を目立たなくさせる医療補助的な視点から、色素沈着の施術をすることを目的とします。実際には人目に付く部位の皮膚へ専用の色素染料を用いて色の調整を行うことでカモフラージュを行います。</p>{act(True)}''',
             photo=IMG + "artmakeup.webp", pos="12% 50%", alt="アートメイクの施術例", tag="PARAMEDICAL"),
        card("art-award", "アートメイク世界大会で受賞", "倉岡香苗院長はアートメイクにおいても繊細な技術を持ち、世界的に評価されています。",
             f'''<p>倉岡香苗院長はアートメイクにおいても繊細な技術を持ち、世界的に評価されています。当院のアートメイクは全て院長が行なっています。</p>
<ul><li>『アートメイク世界大会 2018 in 中国』総合 美学銀賞、リップ部門 日本人初銅賞受賞</li><li>『国際 BEAUTY ART MAKE UP オリンピック大会 2019 in 韓国』金賞受賞</li></ul>
<p class="note">参加国：韓国、中国、台湾、マレーシア、タイ、ベトナム、香港、マカオ、メキシコ、日本、アルゼンチン、ミャンマー、ブラジル、セルビア、ペルー、フランス</p>{act(True)}''',
             photo=IMG + "artmakeup-award.webp", pos="50% 30%", alt="アートメイク国際大会での受賞の様子", tag="AWARD"),
    ]
    faqs = [
        ("施術に関するご質問", [
            ("施術に年齢制限はありますか？", "アートメイク・パラメディカルピグメンテーションに年齢制限はありません。施術を希望されて施術中の安静が保てる方であれば、お若いかたからご年配のかたまで施術可能です。"),
            ("施術にかかる時間はどのくらいですか？", "所要時間は、範囲、部位にもよりますが、1時間から1時間半です。初診はカウンセリング30分を施術時間以外にプラスさせてご予約頂いております。"),
            ("普段コンタクトを使用していますが、施術時はつけていいですか？", "アイラインの場合、コンタクトレンズは必ず外した状態で施術を行います。普段コンタクトレンズをしている方は、眼鏡でご来院いただくか、レンズケースを持参していただき施術前にはずしていただく必要があります。"),
            ("まつ毛のエクステをしていますが、アイラインのアートメイクは可能ですか？", "エクステをしている方は、施術の前日には外しておいてください。また、施術後、1週間後以降からエクステの施術が可能です。"),
            ("妊娠中ですが、施術は可能ですか？", "妊娠中でも施術は可能ですが、あまりお勧めしておりません。ご希望される方は個別にカウンセリングさせていただき、医師・施術担当者が安全に施術可能と判断させていただいた方のみご対応させていただきます。"),
            ("アートメイク・パラメディカルピグメンテーションができない人はいますか？", "使用する色素にアレルギーのある方や、施術中の安静が保てない可能性の高いコントロール不良のてんかんをお持ちの方などです。"),
        ]),
        ("料金について", [
            ("麻酔クリームは有料ですか？", "麻酔クリームは施術金額内に含まれております。"),
            ("以前にアートメイクをしていましたが、1回目の料金ですか？", "申し訳ございません。他施設でアートメイクを行っておられた方であっても、当院が初めての場合は初回のご料金をいただいております。"),
        ]),
        ("施術後について", [
            ("ダウンタイムはありますか？", "ダウンタイムはあります。特にアイライン・リップの施術後は、個人差がありますが、施術当日は腫れます。アイラインは2・3日経つと落ち着きます。リップの施術後は粘膜が何度も剥離修復を繰り返し、元の状態になるまで2週間ほどかかります。それまでの間は、薬用リップやワセリンで保護して頂きます。そのためアートメイクの予約は、出来れば次の日が休みの日を選んでもらう事をお勧めします。"),
            ("施術後から普通のメイクはできますか？", "眉、アイラインは翌日から、通常通りのメイクが出来ます。施術を行った部位（皮膚）に直接化粧品が付着したり、刺激を与えることは避けて下さい。眉の場合、施術直後は濃く目立ちますが、2・3日で落ち着きます。1週間で色は約半分になります。"),
            ("MRI検査は可能ですか？", "可能です。日本でのアートメイク・パラメディカルピグメンテーションを行っている方がMRIで熱傷を起こした例は、1例もありません。しかし、使用する色素には非常に微量な酸化鉄が含まれており、火傷をする可能性も完全には否定できません。そのためMRI検査と施術は、2ヶ月ほど空けての実施をお勧めしています。心配な方は、まずはご相談下さい。"),
        ]),
    ]
    faq_html = "".join(f'<h3>{grp}</h3>' + "".join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in qs) for grp, qs in faqs)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, qs in faqs for q, a in qs]}
    art_price = "".join([
        price_block("フルリップ", [("1回の施術", "¥129,800（税込）"), ("2回セット（3ヶ月以内）", "¥217,800（税込）"), ("追加（前回施術より2年以内）", "¥107,800（税込）"),
                              "＊ヘルペス予防のお薬は別途 ¥4,400（税込）です。"], True),
        price_block("リップライン", [("1回の施術", "¥66,000（税込）"), ("追加（前回施術より2年以内）", "¥55,000（税込）")]),
        price_block("その他", [("初診料", "¥2,200（税込）"), ("再診料", "¥1,100（税込）"), ("ヘルペス予防薬", "¥4,400（税込）"),
                            ("くすみを抑える ※一度診断させていただきます。", "¥11,000（税込）"), ("オーバーリップ", "¥22,000（税込）")]),
    ])
    p = head("artmakeup.html", "医療アートメイク（リップアートメイク）｜大阪市住吉区の歯科・アートメイクのかなえデンタルクリニック",
             "大阪住吉区のかなえデンタルクリニックでは、アートメイクによる口元の美しさ、すっぴんでも続くナチュラルで立体感のあるリップアートメイクを専門の医師が行っております。",
             crumbs=[("index.html", "HOME"), ("artmakeup.html", "アートメイク")], extra_ld=faq_ld)
    p += header("artmakeup.html")
    p += page_hero("artmakeup.html", "アートメイク",
                   "アートメイクによる口元の美しさ、すっぴんでも続くナチュラルで立体感のあるリップアートメイクを、専門の医師が行っております。当院のアートメイクは全て院長が行なっています。",
                   IMG + "artmakeup.webp", "50% 50%", "リップアートメイクの施術前と施術後",
                   chips=[("about", "医療アートメイクとは"), ("faq", "良くあるご質問"), ("price", "内容と料金")])
    p += f'''<section class="section tight-top" id="about"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">ART MAKE</span><h2>医療アートメイク</h2></div><p>医療アートメイク、パラメディカルピグメンテーション、院長の受賞歴をご紹介します。</p></div>
  {deck("アートメイク", art_cards, cols=3, size="large", vw=720, vh=760, mar="2.4/1")}
</div></section>
<section class="section tight-top" id="faq"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">FAQ</span><h2>医療アートメイクについて<br>良くあるご質問</h2></div><p>施術・料金・施術後について、よくいただくご質問をまとめました。</p></div>
  <div class="panel faq rv">{faq_html}</div>
</div></section>
<section class="section tight-top" id="price"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">PRICE</span><h2>アートメイク内容と料金</h2></div><p>ご予約の1週間前からの変更及びキャンセルは、キャンセル料として ¥10,000 を申し受けます。</p></div>
  <div class="price rv">{art_price}
    <div class="fine"><p>＊ご予約の1週間前からの変更及びキャンセルはキャンセル料として￥10,000を申し受けます。</p><p>＊初回は、別途初診料￥2,000を頂戴します。</p><p>＊2回目以降は、再診料￥1,000となります。</p><p>＊{TAX_NOTE}</p><p>＊{CHANGE_NOTE}</p></div>
  </div>
</div></section>
{cta_band(art=True)}
'''
    p += footer()
    write("artmakeup.html", p)

    # ================================================================ BEAUTY
    beauty_cards = [
        card("beauty-hyaluronic", "ヒアルロン酸注射", "メスを使わないプチ整形。しわやほうれい線、目の下のくま、こけた頬などに。",
             f'''<p>かなえクリニックでは、メスを使わないプチ整形、ヒアルロン酸注射も行なっています。目尻のしわやほうれい線などの「線」を目立たなくするだけでなく、目の下のくま、こけた頬など皮膚を面で持ち上げます。</p>
<p>「ヒアルロン酸注入」とは、粘調性のある物質をシワに沿って注射することにより、肌に刻まれてしまったシワを目立ちにくくする治療です。保水性が高いため、肌のハリや弾力を保つのにすぐれています。また、ヒアルロン酸はそもそも人体に存在する成分のため親和性が高く、アレルギーなどの心配が少ないのも特長です。</p>
<p>10分程度の治療時間で、治療直後からメイク可能。麻酔クリームなどを用い、できる限り無痛治療を目指しています。また、注入した残りは同じ個所にさらに注入したり、別の場所に注入することも可能です。（保管期間は半年）</p>{act()}''',
             photo=IMG + "filler.webp", pos="60% 50%", alt="口元へのヒアルロン酸注射", tag="HYALURONIC"),
        card("beauty-botulinum", "ボツリヌス治療", "咬む力を低減させ、歯ぎしりの沈静化、顎関節症の緩和、エラ張りの改善に。",
             f'''<p>強すぎる咬合力は、歯周病、虫歯、歯の破折、治療した補綴物、さらに顎関節症の破損を誘発します。ボツリヌス治療を用い咬む力を低減させることにより、これらのリスクを減少させることができます。付随する効果としては、下記の3つがあります。</p>
<h4>メリット1：歯ぎしりの沈静化</h4><p>歯ぎしりは咬み合わせやストレスによって生じるため、完全に抑制するのは難しいといわれています。ただし、口を動かす筋肉にボトックス注射を注入することで、筋肉の動きが抑制されるので歯ぎしりを軽減することは可能です。</p>
<h4>メリット2：顎関節症の緩和</h4><p>以前までは、顎関節症の緩和治療にはマウスピースを使用するのが一般的でしたが、日常生活が多少不便になるのがデメリットでした。ボトックスを使用し、顎周りの筋肉を弛緩することで簡単で楽に治療できます。</p>
<h4>メリット3：エラ張りの改善で小顔効果</h4><p>物を咬む際に使用するエラ付近の筋肉の部分にボトックスを注入します。筋肉がリラックスして顎の関節が楽になり、歯ぎしりや食いしばりによるあごの疲労感や歯へのダメージを軽減。エラ部分の張りが取れ、小顔ですっきりとした顔つきになります。</p>{act()}''',
             photo=IMG + "hero-beauty.webp", pos="50% 45%", alt="頬に手をそえる女性", tag="BOTULINUM"),
        card("beauty-iv", "ビタミン・ミネラル点滴", "高濃度ビタミンC点滴とマイヤーズ・カクテル。体の内側から有効成分を。",
             f'''<h4>高濃度ビタミンC点滴</h4>
<p>経口摂取の場合、ビタミンCは大量に摂取しても、吸収が悪く、すぐに排泄されてしまいます。それに比べて、高濃度ビタミンC点滴の場合はビタミンCの血中濃度を20〜40倍以上に増やします。点滴の方がからだの隅々にビタミンCが行き渡りやすく、高い効果が期待できます。</p>
<p>ビタミンCは、歯肉の再生・歯周炎・歯周病予防・インプラント手術後・抜歯などの口腔外科手術後の治癒回復促進などに効果的です。また、抗菌・抗ウイルス作用を発揮するとされており、口腔内と周囲の感染症、例えば歯周病やカンジダ、ヘルペス（単純ヘルペス、帯状疱疹等は神経領域にウイルスが潜んでいる）等に効果的です。</p>
<p>さらに口腔領域だけでなく、健康維持増進、抗老化（アンチエイジング）、美白美肌、疲労回復、免疫力回復、がん予防、コラーゲンの生成促進、風邪予防、冷え性、動脈硬化による脳梗塞・心筋梗塞の予防、放射線障害予防、白内障予防、抗ストレス、抗アレルギー、アトピーの改善などの効果が期待できます。</p>
<h4>マイヤーズ・カクテル</h4>
<p>マイヤーズ・カクテルは、ビタミンB1、B2、B3、B5、B6、B12、ビタミンC、グルタチオン、マグネシウムなどの点滴製剤を用いて行われます。</p>
<p>食物やサプリメントでビタミンやミネラルを経口摂取したり、塗り薬やクリームなどを皮膚に塗るのとは異なり、必要なビタミンやミネラルを直接血管内に投与し、急速に血中濃度を上昇させることで、薬理効果を期待する治療法です。</p>
<p>歯科口腔領域では、歯の健康、口内炎、歯肉の炎症、顎関節症、咀嚼に関係する筋肉痛（肩こりを含む）、三叉神経痛などの治療と予防に効果が期待されています。また、歯ぐきのアンチエイジング、老化予防にも効果的です。</p>
<p>その他、気管支喘息、偏頭痛発作、全身倦怠・疲労、慢性疲労症候群、線維筋痛症、こむら返り、急性上気道炎、慢性副鼻腔炎、アレルギー性鼻炎、慢性蕁麻疹、甲状腺機能亢進症、心不全、狭心症、生理不順にも効果があるとされています。</p>{act()}''',
             photo=IMG + "vitaminiv.webp", pos="45% 50%", alt="フルーツと点滴バッグ", tag="VITAMIN IV"),
        card("beauty-others", "その他の美容注射", "ダーマペン、メソセラピー、美白注射、にんにく注射、プラセンタ注射なども。",
             f'''<p>当医院ではそのほかに、肌が綺麗に再生される「ダーマペン」、脂肪溶解輪郭矯正の「メソセラピー」、「美白注射」、疲労回復に効く「にんにく注射」、そして体内の復調作用がある「プラセンタ注射」なども行なっています。</p>{act()}''',
             photo=IMG + "others.webp", pos="50% 40%", alt="両手で頬をつつむ女性の口元", tag="OTHERS"),
    ]
    beauty_price = "".join([
        price_block("ボツリヌス注射", [("咬筋・エラ", "¥40,000"), ("首・肩", "¥45,000"), "★ 2回目以降 10% OFF！（半年以内）"], True),
        price_block("ヒアルロン酸：厚生労働省認可 ジュビダームビスタ（Juvederm Vista）", [
            ("ウルトラ（唇）", "1ml ¥50,000"), ("ウルトラプラス（ほうれい線）", "1ml ¥50,000"), ("ボルベラ（唇）", "1ml ¥60,000"), ("ボリフト（ほうれい線）", "1ml ¥60,000"),
            ("ボリューマ（顎、リフトアップ、ほうれい線）★最長2年持続", "1ml ¥70,000"), ("ボリューマ（2本セット）", "¥120,000"), ("ボリューマ（3本セット）", "¥165,000"),
            "★ 同日に2本以上使用される場合は、2本目以降 ¥10,000引き"]),
        price_block("高濃度ビタミンC点滴（IVC）", [("初回 G6PD酵素検査とビタミンC 12.5g", "¥15,000"), ("2回目以降 1回 ビタミンC 25g", "¥12,500"),
                                          ("5回コース（25g × 5）通常 ¥62,500", "¥55,000"), ("オプション マイヤーズ", "¥2,500")]),
        price_block("マイヤーズ カクテル", [("ビタミンとミネラル", "¥5,000")]),
        price_block("IVC（高濃度ビタミンC）× マイヤーズ ★一番人気", [("高濃度ビタミンCとマイヤーズの点滴セット", "¥15,000")]),
        price_block("その他", [("ダーマペン", "¥15,000〜"), ("メソセラピー（脂肪溶解輪郭矯正）", "1cc ¥5,000"), ("メソセラピー 二重あご（顎下）", "¥30,000"),
                            ("美白・美肌注射", "¥2,000"), ("にんにく注射", "¥1,500"), ("各オプション", "¥500"), ("プラセンタ注射 1A", "¥800"),
                            ("プラセンタ注射 2A", "¥1,500"), ("プラセンタ カプセル 60錠", "¥6,900")]),
    ])
    p = head("beauty-injections.html", "ヒアルロン酸・美容注射／点滴｜大阪市住吉区の歯科・アートメイクのかなえデンタルクリニック",
             "大阪住吉区のかなえデンタルクリニックでは、口元の美しさとお顔全体の美容を目的として美容注射と点滴もおこなっております。サプリメントなどでは摂取不可能な量の有効成分を体の内側から取り込むことができるインナービューティー療法です。",
             crumbs=[("index.html", "HOME"), ("beauty-injections.html", "美容注射と点滴")])
    p += header("beauty-injections.html")
    p += page_hero("beauty-injections.html", "美容注射と点滴",
                   "美容注射と点滴は、サプリなどでは摂取不可能な量の有効成分を体の内側から取り込むことができるインナービューティー療法です。肌のトラブルや身体の不調など、目的や症状に合わせて最適な有効成分をご提案いたします。",
                   IMG + "hero-beauty.webp", "50% 35%", "目を閉じて頬に手をそえる女性",
                   chips=[("menu", "治療メニュー"), ("price", "内容と料金")])
    p += f'''<section class="section tight-top" id="menu"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">MENU</span><h2>治療メニュー</h2></div><p>お口周りはもちろん、お顔の各種美容注射や点滴も、歯科医院だから安全安心です。</p></div>
  {deck("美容注射と点滴", beauty_cards, cols=4, size="large", vw=720, vh=760, mar="2.4/1")}
</div></section>
<section class="section tight-top" id="price"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">PRICE</span><h2>内容と料金</h2></div><p>初回は別途初診料 ¥2,000、2回目以降は再診料 ¥1,000となります。</p></div>
  <div class="price rv">{beauty_price}
    <div class="fine"><p>＊初回は、別途初診料￥2,000を頂戴します。</p><p>＊2回目以降は、再診料￥1,000となります。</p><p>＊ヒアルロン酸は1本の注射器に入っており、当院では安全性を第一に考え1本で提供しております。余った物は1回目の施術から半年間、当院で冷所保存いたします。</p><p>＊{TAX_NOTE}</p><p>＊{CHANGE_NOTE}</p></div>
  </div>
</div></section>
{cta_band()}
'''
    p += footer()
    write("beauty-injections.html", p)

    # ================================================================ STAFF
    career = '''<h4>経歴</h4>
<ul>
<li>平成17年：北海道医療大学歯学部卒業後、大阪歯科大学附属病院で総合臨床歯科臨床歯科医師として研修</li>
<li>平成18年：くきデンタルオフィス勤務</li>
<li>平成19年：アメリカ、アトランタのカンバーランド・ファミリー・デンタルで研修。帰国後、医療法人 一栄会と阿保歯科医院に勤務</li>
<li>平成24年3月：かなえデンタルクリニック開業。みとうメディカル（株）の介護老人施設への専属訪問歯科担当</li>
<li>平成27年：医療法人 美戸会を設立。理事長に就任</li>
</ul>
<h4>所属学会</h4>
<ul>
<li>日本アンチエイジング歯科学会</li><li>日本スポーツ歯科学会</li><li>JAAS日本アンチエイジング外科学会 歯科認定医</li><li>日本顎顔面美容医療協会 認定医</li>
<li>オーラルプラセンタ医学研究会 認定医</li><li>高濃度ビタミンC点滴療法 認定医</li><li>臨床水素治療研究会</li>
</ul>
<h4>受賞歴（アートメイク）</h4>
<ul><li>『アートメイク世界大会 2018 in 中国』総合 美学銀賞、リップ部門 日本人初銅賞受賞</li><li>『国際 BEAUTY ART MAKE UP オリンピック大会 2019 in 韓国』金賞受賞</li></ul>
<h4>インタビュー</h4>
<p>関西の頼れる病院・クリニック、医者検索サイト『ドクターズファイル』のインタビュー記事です。</p>
<p><a href="https://doctorsfile.jp/h/166097/df/1/" target="_blank" rel="noopener"><img src="assets/img/doctorsfile.webp" alt="ドクターズファイル　クリニック・ドクターについての情報はこちら" width="500" height="200" style="border-radius:14px;max-width:340px"></a></p>'''
    staff = [("aizawa", "相澤", "50% 30%"), ("hirata", "平田", "50% 30%"), ("ooe", "大江", "50% 30%"), ("yano", "矢野", "50% 30%"), ("takenaga", "竹長", "50% 30%")]
    staff_cards = [
        card(f"staff-{k}", f"歯科衛生士 {n}", "歯科衛生士", '<p>かなえデンタルクリニック 歯科衛生士</p>',
             photo=f"{IMG}staff-{k}.webp", pos=pp, alt=f"歯科衛生士 {n}", tag="HYGIENIST", more="プロフィール", ar="4/5")
        for k, n, pp in staff]
    p = head("staff.html", "医師・スタッフ紹介｜大阪市住吉区の歯科・アートメイクのかなえデンタルクリニック",
             "大阪市住吉区長居のかなえデンタルクリニックで患者さまの支援を行う医師・スタッフのご紹介です。",
             crumbs=[("index.html", "HOME"), ("staff.html", "スタッフ紹介")])
    p += header("staff.html")
    p += page_hero("staff.html", "スタッフ紹介", "大阪市住吉区長居のかなえデンタルクリニックで、患者さまの支援を行う医師・スタッフのご紹介です。",
                   chips=[("doctor", "院長"), ("hygienists", "歯科衛生士")])
    p += f'''<section class="section tight-top" id="doctor"><div class="wrap">
  <div data-deck="院長紹介" data-vw="680" data-vh="780" data-mar="16/10">
    <article class="director rv" id="doctor-kanae" data-card data-photo="{IMG}dr-kanae.webp" data-pos="50% 30%" data-alt="院長 倉岡香苗">
      <span class="ph"><img src="{IMG}dr-kanae.webp" alt="院長 倉岡香苗" width="320" height="320"></span>
      <span class="tx">
        <span class="role">医療法人美戸会 理事長、歯科医師</span>
        <h3><button type="button" class="stretch" aria-haspopup="dialog">倉岡 香苗</button></h3>
        <span style="display:block;color:var(--ink-soft);font-size:15px">平成17年 北海道医療大学歯学部卒業。大阪歯科大学附属病院での研修、アメリカ・アトランタのカンバーランド・ファミリー・デンタルでの研修を経て、平成24年3月にかなえデンタルクリニックを開業。平成27年に医療法人 美戸会を設立し、理事長に就任。</span>
        <span class="badges"><span>日本アンチエイジング歯科学会</span><span>日本顎顔面美容医療協会 認定医</span><span>高濃度ビタミンC点滴療法 認定医</span></span>
        <span class="more" aria-hidden="true" style="font-size:13px;font-weight:700;color:var(--brand-ink);display:inline-flex;margin-top:8px">経歴・所属学会をすべて見る</span>
      </span>
      <div class="detail"><p style="color:var(--ink-soft)">医療法人美戸会 理事長、歯科医師</p>{career}</div>
    </article>
  </div>
</div></section>
<section class="section tight-top" id="hygienists"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">STAFF</span><h2>歯科衛生士</h2></div><p>カードを開いて、左右のスワイプで順にご覧いただけます。</p></div>
  {deck("歯科衛生士", staff_cards, cols=5, size="small", vw=520, vh=760, mar="5/4")}
</div></section>
{cta_band()}
'''
    p += footer()
    write("staff.html", p)

    # ================================================================ TESTIMONIALS
    voices = [
        ("トマトレッド", "★★★★★", "5.0", "アートメイクを過去に受けたことがありましたが、色も薄くなり、またやりたいと思い、お願いしました。歯医者さんなのでしっかり麻酔をしてくれ、私は全く痛みはなくとてもよかったです。",
         ["アートメイクを過去に受けたことがありましたが、色も薄くなり、またやりたいと思い、お願いしました。", "歯医者さんなのでしっかり麻酔をしてくれ、私は全く痛みはなくとてもよかったです。",
          "値段が安かったのと、駅から近かったので選びました。行く時はこれがいいなと思い行きましたが、実際、先生が肌に試し塗りをしてくれて、違う色の方が良く見えて色を変更しました。すごく良かったです。"],
         "https://report.clinic/detail/L_3020732/activity_detail/172259"),
        ("葉っぱny", "★★★★☆", "4.5", "リップアートメイクがしたくてネットで探していたところ、自分の要望に合いそうなクリニックを見つけたのでカウンセリングに行きました。",
         ["リップアートメイクがしたくてネットで探していたところ、自分の要望に合いそうなクリニックを見つけたのでカウンセリングに行きました。アトピー持ちなので唇の輪郭をはっきりさせたいという悩みがありました。",
          "こちらを選んだきっかけは女医さんであった事、HPやInstagramを拝見し施術例が自分の要望に合っていた事、医院内の雰囲気が良さそうだったからです。"],
         "https://report.clinic/detail/L_3020732/activity_detail/173636"),
        ("mo0927ko", "★★★★★", "5.0", "歳のせいか唇の周りや唇がくすんで、家にしかいないのに色つきリップを塗るぐらい嫌で気になってました。",
         ["歳のせいか唇の周りや唇がくすんで、某漫画のふ○き君みたいな色になっていて家にしかいないのに色つきリップを塗るぐらい嫌で気になってました。",
          "最初韓国でリップアートメイクをしようと思ってたんですが、たまたまこちらの口コミでかなえデンタルクリニックを発見！！院長先生はアートメイク世界大会で日本人初のリップ部門で3位になられたとの事だったので、こんなすごい先生に施術してもらえるなんて！っと思いすぐ予約をしました。"],
         "https://report.clinic/detail/L_3020732/activity_detail/175503"),
    ]
    vph = lambda n, s, c: f'<div class="ph" style="--ar:16/7;background:linear-gradient(120deg,{c});display:grid;place-items:center;text-align:center"><span><span class="stars" style="display:block;font-size:20px">{s}</span><span style="font-weight:700;letter-spacing:.08em">{n}さん</span></span></div>'
    cols = ["#fbe1ee,#f1ecfb", "#e4f4ee,#f1ecfb", "#fff1d6,#fbe1ee"]
    voice_cards = [
        card(f"voice-{i+1}", f"{n}さん", full[0],
             f'<p class="stars" aria-label="評価 {r}">{s}　{r}</p>' + "".join(f"<p>{t}</p>" for t in full) +
             f'<p class="note">出典：美容医療の口コミ広場</p><div class="actions"><a class="btn btn-soft" href="{url}" target="_blank" rel="noopener">[美容医療の口コミ広場]でコメントを読む</a></div>',
             extra_ph=vph(n, s, cols[i]), tag="ART MAKE", more="全文を読む")
        for i, (n, s, r, short, full, url) in enumerate(voices)]
    p = head("testimonials.html", "患者さんの声｜大阪市住吉区の歯科・アートメイクのかなえデンタルクリニック",
             "住吉区長居西の医療法人『美戸会』かなえデンタルクリニック。一般歯科治療はもちろん、歯を白く美しくしたい方など、お子様からシニアの方まで、お気軽にご相談ください。審美歯科、アートメイク、さらに各種美容注射や点滴療法も行っています。",
             crumbs=[("index.html", "HOME"), ("testimonials.html", "患者さんの声")])
    p += header("testimonials.html")
    p += page_hero("testimonials.html", "患者さんの声", "アートメイクを受けられた患者さんの声を、口コミサイト「美容医療の口コミ広場」から抜粋してご紹介します。")
    p += f'''<section class="section tight-top"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">VOICE</span><h2>アートメイクの患者さんの声</h2></div><p>カードを開くと全文をお読みいただけます。</p></div>
  {deck("患者さんの声", voice_cards, cols=3, size="large", vw=620, vh=640)}
</div></section>
{cta_band(art=True)}
'''
    p += footer()
    write("testimonials.html", p)

    # ================================================================ CONTACTS
    p = head("contacts.html", "ご予約・お問合せ｜大阪市住吉区の歯科・アートメイクのかなえデンタルクリニック",
             "大阪住吉区のかなえデンタルクリニックへのご予約・お問い合わせ。診察のご予約やお問い合わせは、LINE@またはお電話にてご連絡をお願いします。",
             crumbs=[("index.html", "HOME"), ("contacts.html", "ご予約とお問い合わせ")])
    p += header("contacts.html")
    p += page_hero("contacts.html", "ご予約とお問い合わせ", "かなえデンタルクリニックの診察のご予約やお問い合わせは、LINE@またはお電話で承ります。お気軽にご連絡をお願いいたします。")
    p += f'''<section class="section tight-top"><div class="wrap">
  <div class="two">
    <div class="panel rv">
      <span class="kicker">LINE</span>
      <h2 style="font-size:24px;margin-bottom:10px">LINE@でのご予約</h2>
      <p>以下の内容をメッセージでお送りください。</p>
      <ol style="padding-left:1.4em;margin:0 0 18px"><li>お名前（フリガナ）</li><li>電話番号</li><li>ご希望のお日にち（候補日3つ）</li></ol>
      <div style="display:flex;flex-direction:column;gap:10px">
        <a class="btn btn-line" href="{LINE}" target="_blank" rel="noopener">{ICON["line"]}ご予約・お問い合わせ LINE@</a>
        <a class="btn btn-soft" href="{LINE_ART}" target="_blank" rel="noopener">{ICON["line"]}アートメイク専用 ご予約・お問い合わせ LINE@</a>
      </div>
      <p class="note" style="margin-top:12px">LINEアプリ（外部サービス）が開きます。</p>
    </div>
    <div class="panel rv d1">
      <span class="kicker">PHONE</span>
      <h2 style="font-size:24px;margin-bottom:10px">お電話でのご予約</h2>
      <a class="tel-big" href="{TEL_LINK}" style="font-family:var(--en);font-size:clamp(28px,4vw,38px);font-weight:800;color:var(--brand-ink);text-decoration:none;display:block">{TEL}</a>
      <p class="note">（ムシバゼロ）スマートフォンではタップで発信できます。</p>
      <div style="margin-top:18px">{HOURS_TABLE}</div>
    </div>
  </div>
</div></section>
<section class="section tight-top" id="access"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">ACCESS</span><h2>アクセス</h2></div><p>JR長居駅、地下鉄御堂筋線 長居駅より徒歩5分です。</p></div>
  <div class="two">
    <div class="map rv"><iframe title="かなえデンタルクリニックの地図" src="https://www.google.com/maps?q=%E5%A4%A7%E9%98%AA%E5%B8%82%E4%BD%8F%E5%90%89%E5%8C%BA%E9%95%B7%E5%B1%85%E8%A5%BF2-11-14&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
    <div class="panel rv d1">
      <dl class="info-list">
        <dt>住所</dt><dd>{ADDR}</dd>
        <dt>アクセス</dt><dd>JR長居駅、地下鉄御堂筋線 長居駅より徒歩5分</dd>
        <dt>電話</dt><dd><a href="{TEL_LINK}">{TEL}</a>（ムシバゼロ）</dd>
        <dt>休診日</dt><dd>日曜日・祝日</dd>
        <dt>診療内容</dt><dd>一般歯科、予防歯科、審美歯科、ホワイトニング、小児矯正歯科、アートメイク（リップ）、美容注射・点滴（ボツリヌス治療、ヒアルロン酸注射、ビタミン・ミネラル点滴）</dd>
      </dl>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:22px">
        <a class="btn btn-soft" href="{MAP}" target="_blank" rel="noopener">{ICON["pin"]}Googleマップで確認</a>
      </div>
      <h3 style="font-size:15px;margin:26px 0 8px;letter-spacing:.1em">SNS</h3>
      <div class="socials" style="margin:0">
        <a href="{g["SNS"]["instagram"]}" target="_blank" rel="noopener" aria-label="Instagram">{ICON["instagram"]}</a>
        <a href="{g["SNS"]["facebook"]}" target="_blank" rel="noopener" aria-label="Facebook">{ICON["facebook"]}</a>
        <a href="{g["SNS"]["report"]}" target="_blank" rel="noopener" aria-label="美容医療の口コミ広場">{ICON["report"]}</a>
        <a href="{g["SNS"]["x"]}" target="_blank" rel="noopener" aria-label="X（旧Twitter）">{ICON["x"]}</a>
        <a href="{g["BLOG"]}" target="_blank" rel="noopener" aria-label="ブログ（Ameba）">{ICON["blog"]}</a>
      </div>
    </div>
  </div>
</div></section>
'''
    p += footer()
    write("contacts.html", p)

    # ================================================================ sitemap / robots / 404
    pages = ["", "dental.html", "artmakeup.html", "beauty-injections.html", "staff.html", "testimonials.html", "contacts.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{g['SITE_URL']}{x}</loc><lastmod>2026-12-08</lastmod></url>\n" for x in pages) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: " + g["SITE_URL"] + "sitemap.xml\n")
    nf = head("404.html", "ページが見つかりません｜かなえデンタルクリニック", "お探しのページは見つかりませんでした。")
    nf += header("")
    nf += '<section class="section"><div class="wrap" style="text-align:center"><span class="kicker">404</span><h1 style="font-size:30px;margin-bottom:14px">ページが見つかりません</h1><p>お探しのページは移動または削除された可能性があります。</p><a class="btn btn-brand" href="index.html">トップページへ戻る</a></div></section>'
    nf += footer()
    write("404.html", nf)
