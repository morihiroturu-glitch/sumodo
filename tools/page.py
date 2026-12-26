"""記事ページの共通の枠（ヘッダー・フッター・スタイル）を組み立てる。"""
import json

SITE = "https://www.sumodo.jp"

CSS = r"""
:root{
  --sumi:#070A0F; --sumi-2:#0E141D; --kinari:#EDE6D8; --kinari-dim:#BFB6A4;
  --kin:#C08B3E; --kin-lt:#E3C489; --hi:#A6272C; --suna:#C9A57A;
  --paper:#F1EBDF; --ink:#231F18; --ink-2:#4A4236; --line:rgba(60,48,28,.16);
  --gut:clamp(20px,5vw,72px);
  --mincho:"Shippori Mincho B1","Hiragino Mincho ProN","Yu Mincho",serif;
  --gothic:"Noto Sans JP","Hiragino Sans","Yu Gothic",sans-serif;
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--gothic);font-size:16px;line-height:2;letter-spacing:.02em}
a{color:#8A5A1C;text-underline-offset:3px}
img{max-width:100%;display:block}

/* ヘッダー */
.top{background:var(--sumi);color:var(--kinari);border-bottom:1px solid rgba(224,201,150,.2)}
.top__in{max-width:1240px;margin:0 auto;padding:0 var(--gut);height:68px;display:flex;align-items:center;gap:20px}
.brand{display:flex;align-items:center;gap:12px;color:inherit;text-decoration:none}
.brand svg{width:36px;height:36px;flex:none}
.brand b{font-family:var(--mincho);font-weight:700;font-size:17px;letter-spacing:.12em;line-height:1.3;display:block}
.brand small{display:block;font-size:10.5px;letter-spacing:.14em;color:var(--kinari-dim)}
.top nav{margin-left:auto;display:flex;gap:clamp(14px,2vw,30px)}
.top nav a{color:var(--kinari);text-decoration:none;font-size:13px;letter-spacing:.1em}
.top nav a:hover{color:var(--kin-lt)}
@media (max-width:860px){.top nav{display:none}}

/* パンくず */
.crumb{max-width:820px;margin:0 auto;padding:18px var(--gut) 0;font-size:12px;color:var(--ink-2)}
.crumb ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.crumb li+li::before{content:"›";margin-right:6px;color:#9C9282}
.crumb a{color:var(--ink-2)}

/* 記事 */
.art{max-width:820px;margin:0 auto;padding:22px var(--gut) 80px}
.art__kicker{margin:0 0 10px;font-size:12.5px;letter-spacing:.18em;color:var(--hi);font-weight:700}
.art h1{margin:0 0 18px;font-family:var(--mincho);font-weight:800;font-size:clamp(26px,3.6vw,38px);line-height:1.45;letter-spacing:.04em}
.art__meta{margin:0 0 28px;font-size:12.5px;color:var(--ink-2)}
.art__lead{margin:0 0 30px;font-size:16.5px;line-height:2.05;padding:18px 20px;background:rgba(255,252,243,.7);border-left:3px solid var(--kin)}
.art h2{margin:56px 0 16px;padding-bottom:10px;border-bottom:1px solid var(--line);font-family:var(--mincho);font-weight:700;font-size:clamp(21px,2.6vw,26px);line-height:1.5;letter-spacing:.05em}
.art h2 .num{display:inline-block;margin-right:10px;color:var(--hi)}
.art h3{margin:32px 0 10px;font-family:var(--mincho);font-weight:700;font-size:18.5px;letter-spacing:.04em}
.art p{margin:0 0 18px}
.art ul,.art ol{margin:0 0 20px;padding-left:1.4em}
.art li{margin:0 0 6px}
.toc{margin:0 0 34px;padding:18px 22px;border:1px solid var(--line);background:rgba(255,252,243,.5)}
.toc b{display:block;font-family:var(--mincho);margin-bottom:6px;letter-spacing:.1em}
.toc ol{margin:0;padding-left:1.4em;font-size:14.5px}

/* 用語のミニ解説 */
.term{margin:6px 0 24px;padding:14px 18px 12px;background:#E7DEC9;border-radius:2px;font-size:14px;line-height:1.95}
.term dt{font-family:var(--mincho);font-weight:700;color:#6B4A18;letter-spacing:.06em}
.term dt::before{content:"用語";display:inline-block;margin-right:8px;padding:0 7px;font-family:var(--gothic);font-size:11px;letter-spacing:.1em;color:#FFF8EA;background:var(--hi);border-radius:2px;vertical-align:2px}
.term dd{margin:4px 0 0}

/* 数字 */
.nums{list-style:none;margin:0 0 20px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.nums li{margin:0;padding:18px 14px;border-left:1px solid var(--line)}
.nums li:first-child{border-left:0}
.nums strong{display:block;font-family:var(--mincho);font-weight:800;font-size:clamp(34px,5vw,48px);line-height:1;color:var(--hi)}
.nums strong small{font-size:.38em;color:var(--ink);margin-left:3px}
.nums span{display:block;margin-top:10px;font-size:13px;line-height:1.75}
@media (max-width:640px){.nums{grid-template-columns:1fr 1fr}.nums li:nth-child(3){border-left:0}.nums li:nth-child(n+3){border-top:1px solid var(--line)}}

/* 昇降の図 */
.flow{margin:0 0 14px;border:1px solid var(--line);background:rgba(255,252,243,.55)}
.flow__row{display:grid;grid-template-columns:7.2em 1fr;border-top:1px solid var(--line)}
.flow__row:first-child{border-top:0}
.flow__rank{display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;font-family:var(--mincho);font-weight:700;font-size:18px;letter-spacing:.3em;color:var(--kinari);background:var(--sumi-2)}
.flow__rank.is-maku{background:#3A1A16}
.flow__body{padding:14px 18px}
.mv{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 10px;margin:0 0 8px;font-size:14px;line-height:1.8}
.mv:last-child{margin-bottom:0}
.mv__tag{flex:none;display:inline-block;min-width:6.2em;padding:1px 8px;font-size:11.5px;letter-spacing:.08em;text-align:center;border-radius:2px;color:#fff}
.up .mv__tag{background:#2F6B4F}
.dn .mv__tag{background:#7A3A2E}
.mv__arrow{font-weight:700}
.up .mv__arrow{color:#2F6B4F}
.dn .mv__arrow{color:#7A3A2E}
.mv b{font-family:var(--mincho);font-size:15.5px}
.who{white-space:nowrap;margin-right:6px}
.who small{margin-left:3px;font-size:12px;color:var(--ink-2)}
.flow__note{margin:0 0 26px;font-size:12px;color:var(--ink-2);line-height:1.85}

/* 表 */
.tbl{width:100%;margin:0 0 14px;border-collapse:collapse;font-size:14.5px}
.tbl th,.tbl td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:center}
.tbl thead th{font-family:var(--mincho);background:var(--sumi-2);color:var(--kinari);letter-spacing:.12em;font-weight:700}
.tbl tbody th{font-family:var(--mincho);font-weight:700;background:#E7DEC9;width:6.6em;white-space:nowrap}
.tbl .new{display:inline-block;margin-left:4px;padding:0 5px;font-size:10.5px;color:#fff;background:var(--hi);border-radius:2px;vertical-align:1px}
.tbl .re{display:inline-block;margin-left:4px;padding:0 5px;font-size:10.5px;color:#fff;background:#2F6B4F;border-radius:2px;vertical-align:1px}
.tbl-wrap{overflow-x:auto}
.cmp th:first-child{width:7.5em}
.cmp td{text-align:left;font-size:14px;line-height:1.8}
@media (max-width:640px){.cmp tbody th{width:4.4em;padding:8px 4px;font-size:13px;white-space:normal}.cmp td{font-size:13px;padding:8px 6px}}

/* FAQ */
.faq dt{margin:20px 0 6px;font-family:var(--mincho);font-weight:700;font-size:16.5px}
.faq dt::before{content:"Q.";color:var(--hi);margin-right:6px}
.faq dd{margin:0 0 0 1.6em;font-size:15px}

/* 関連・情報源 */
.related{margin:56px 0 0;padding:20px 22px;background:var(--sumi);color:var(--kinari)}
.related b{font-family:var(--mincho);letter-spacing:.1em;color:var(--kin-lt)}
.related ul{margin:8px 0 0;padding-left:1.2em}
.related a{color:var(--kinari)}
.src{margin:30px 0 0;font-size:12.5px;line-height:1.9;color:var(--ink-2)}
.src b{display:block;margin-bottom:4px}
.src ul{margin:0;padding-left:1.2em}

/* スポット紹介（お店・名所） */
.spot{margin:0 0 18px;padding:16px 18px 12px;background:rgba(255,252,243,.75);border:1px solid var(--line);border-left:3px solid var(--kin)}
.spot h3{margin:0 0 4px;font-size:18px}
.spot__cat{display:inline-block;margin:0 0 6px;padding:0 8px;font-size:11px;letter-spacing:.12em;color:#FFF8EA;background:var(--sumi-2);border-radius:2px}
.spot p{margin:0 0 8px;font-size:15px}
.spot__info{margin:0 0 8px;font-size:13.5px;line-height:1.8;color:var(--ink-2)}
.spot__info b{color:var(--ink)}
.spot__links{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px}
.spot__links a::after{content:" ↗";font-size:11px}
.cards{display:grid;gap:12px;margin:0 0 24px}
@media (min-width:640px){.cards{grid-template-columns:1fr 1fr}}
.cards a{display:block;padding:14px 16px;background:var(--sumi);color:var(--kinari);text-decoration:none;border-bottom:2px solid var(--kin)}
.cards a b{display:block;font-family:var(--mincho);font-size:16.5px;color:var(--kin-lt);letter-spacing:.06em}
.cards a span{font-size:13px;line-height:1.7}
.flow{list-style:none;margin:0 0 24px;padding:0;border-left:2px solid var(--kin)}
.flow li{position:relative;margin:0 0 14px;padding:0 0 0 18px}
.flow li::before{content:"";position:absolute;left:-7px;top:.7em;width:12px;height:12px;border-radius:50%;background:var(--hi)}
.flow li b{font-family:var(--mincho)}

.art__eye{margin:18px 0 28px}
.art__eye img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:3px;background:#0C0F14}
/* ===== ブログ型の見た目（飾りを減らし、線と帯で区切る） ===== */
.art__kicker{display:inline-block;margin:0 0 10px;padding:1px 10px;font-size:11px;letter-spacing:.12em;font-weight:500;color:var(--ink-2);background:#E7DEC9;border-radius:1px}
.art__meta{margin:0 0 26px;font-size:12px;letter-spacing:.06em}
.art__lead{padding:0;background:none;border:0;font-size:16px}
.toc{padding:16px 0 12px;background:none;border:0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.toc b{font-size:14px}
.toc ol{list-style:none;padding:0;font-size:14.5px;line-height:2.1;counter-reset:t}
.toc li::before{counter-increment:t;content:counter(t) ". ";color:#8A5A1C}
.toc li:has(a[href="#faq"])::before{content:none}
.art h2{position:relative;margin:56px 0 18px;padding:13px 14px 13px 24px;border:1px solid rgba(192,139,62,.55);background:#FBF7EE;font-size:clamp(19px,2.4vw,23px)}
.art h2::before{content:"";position:absolute;left:10px;top:12px;bottom:12px;width:4px;background:var(--kin)}
.art h3{position:relative;margin:30px 0 12px;padding:0 0 6px 16px;border-bottom:1px solid var(--line);font-size:17.5px}
.art h3::before{content:"";position:absolute;left:0;top:.28em;width:5px;height:1.05em;background:linear-gradient(var(--kin-lt) 50%,var(--hi) 50%)}
.term{background:none;border-left:3px solid var(--suna);padding:4px 0 4px 14px;border-radius:0}
.term dt{color:var(--ink)}
.term dt::before{content:"用語";color:#6B4A18;background:none;border:1px solid #C9A57A;padding:0 6px}
.spot{padding:16px 18px 12px;background:#FFFDF8;border:1px solid rgba(60,48,28,.14);border-radius:3px;margin:0 0 16px}
.spot h3{margin:0 0 8px;border-bottom:0;padding-bottom:0}
.spot__cat{display:none}
.spot__info{margin:0 0 4px}
.spot__links{gap:0;font-size:13px}
.spot__links a::after{content:none}
.spot__links a+a::before{content:"｜";margin:0 8px;color:#9C9282;display:inline-block}
.cards{gap:0;margin:0 0 24px;border-top:1px solid var(--line)}
@media (min-width:640px){.cards{grid-template-columns:1fr}}
.cards a{background:none;color:var(--ink);border:0;border-bottom:1px solid var(--line);padding:12px 2px}
.cards a b{color:#8A5A1C;font-size:16px;text-decoration:underline;text-underline-offset:3px}
.cards a span{color:var(--ink-2)}
.flow{border-left:0}
.flow li{padding:0 0 12px;border-bottom:1px dashed var(--line)}
.flow li::before{content:none}
.related{background:#FBF7EE;color:var(--ink);border-top:2px solid var(--kin);padding:18px 20px}
.related b{color:var(--ink)}
.related a{color:#8A5A1C}
.byline{margin:40px 0 0;padding:16px 18px;border:1px solid var(--line);font-size:13.5px;line-height:1.9}
.byline b{display:block;font-family:var(--mincho);font-size:14.5px;margin-bottom:4px}

/* フッター */
.foot{background:var(--sumi);color:var(--kinari-dim);font-size:12px}
.foot__in{max-width:1240px;margin:0 auto;padding:28px var(--gut);display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center}
.foot a{color:var(--kinari);text-decoration:none;font-size:12.5px;letter-spacing:.08em}
.foot small{margin-left:auto}
"""

MARK = """<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#0C121A" stroke="#C08B3E" stroke-width="1"/><circle cx="20" cy="20" r="15.6" fill="none" stroke="#C08B3E" stroke-width=".6" opacity=".5"/><g transform="translate(6.6 6) scale(1.12)"><path d="M12 2.6c3.5 0 6.1 2.3 6.1 5.3S15.5 13.4 12 13.4 5.9 11 5.9 7.9 8.5 2.6 12 2.6Z" fill="#EDE6D8"/><path d="M12 5.4l.8 1.9 2 .2-1.5 1.4.4 2-1.7-1-1.7 1 .4-2L9.2 7.5l2-.2.8-1.9Z" fill="#0C121A"/><path d="M12 13.4v7.4" stroke="#EDE6D8" stroke-width="1.5" stroke-linecap="round"/></g></svg>"""

NAV = """<a href="/#basics">相撲の基礎知識</a><a href="/rikishi">番付・力士</a><a href="/#mikoro">今場所の見どころ</a><a href="/#guide">観戦ガイド</a><a href="/#reads">読みもの</a>"""


NAV_EN = """<a href="/en/">Home</a><a href="/en/guide/kokugikan">Watching sumo at Kokugikan</a><a href="/en/guide/ryogoku">A day in Ryogoku</a><a href="/">日本語</a>"""

T = {
    "ja": dict(home="ホーム", homep="/", site="大相撲を楽しもう", sub="はじめての方へ、やさしく解説", faq="よくある質問",
               nav=None, crumb="パンくずリスト", menu="メインメニュー", by="公開｜大相撲を楽しもう 編集部", copy="© 2026 大相撲を楽しもう"),
    "en": dict(home="Home", homep="/en/", site="Enjoy Grand Sumo", sub="A gentle guide for first-timers", faq="FAQ",
               nav=None, crumb="Breadcrumb", menu="Main menu", by="| sumodo.jp editors", copy="© 2026 Enjoy Grand Sumo (sumodo.jp)"),
}


# 記事の見出し画像（アイキャッチ）。site/assets/ の画像を、ページのパスごとに指定する。
# 新しい画像を組み込んだら、ここに1行足す（og:image にも使われる）。
IMAGES = {
    "/news/2027-01-banzuke": ("banzuke-paper.jpg", "墨で文字が書かれた、番付表のような古い紙"),
    "/guide/juryo-makushita": ("mawashi.jpg", "力士の腰に締められたまわしの寄り"),
    "/guide/kokugikan": ("kokugikan.jpg", "取組前の両国国技館。土俵と吊り屋根、四方を囲む枡席"),
    "/guide/ryogoku": ("dohyo.jpg", "照明の当たる土俵と、円を描く俵"),
    "/en/guide/kokugikan": ("kokugikan.jpg", "Ryogoku Kokugikan before the bouts: the ring, the hanging roof and the box seats"),
    "/en/guide/ryogoku": ("dohyo.jpg", "A spotlit sumo ring and its circle of straw bales"),
    "/guide/ryogoku-chanko": ("chanko.jpg", "湯気の立つ土鍋のちゃんこ鍋。鶏肉、つくね、白菜、しいたけ、ねぎ、豆腐"),
    "/guide/chanko-kaerimichi": ("chanko.jpg", "湯気の立つ土鍋のちゃんこ鍋。鶏肉、つくね、白菜、しいたけ、ねぎ、豆腐"),
    "/guide/ryogoku-omiyage": ("omiyage.jpg", "古い木の台に並べた、手ぬぐい・小さな土鍋・和紙で包んだ箱・木の小物"),
    "/guide/ryogoku-walk": ("shitamachi.jpg", "夕方の下町の路地。木造の家並みの先に、大きな屋根の建物が見える"),
    "/guide/ryogoku-meisho": ("shitamachi.jpg", "夕方の下町の路地。木造の家並みの先に、大きな屋根の建物が見える"),
    "/guide/moto-rikishi-mise": ("noren.jpg", "夜の和食店の入口。紺の暖簾と、明かりのもれる格子戸、俵の飾り"),
    "/guide/kokugikan-parking": ("parking-night.jpg", "夜の小さな駐車場に止まった一台の車と、奥にライトアップされた大きな屋根"),
}


def page(*, path, title, description, kicker, h1, published, modified, crumbs, body, faq=None, kind="Article", lang="ja", alternates=None):
    t = T[lang]
    nav = NAV if lang == "ja" else NAV_EN
    url = SITE + path
    ld = [{
        "@context": "https://schema.org", "@type": kind,
        "headline": h1, "description": description,
        "datePublished": published, "dateModified": modified,
        "inLanguage": lang, "mainEntityOfPage": url,
        "image": SITE + "/assets/" + IMAGES.get(path, ("hero-rikishi.jpg", ""))[0],
        "author": {"@type": "Organization", "name": t["site"]},
        "publisher": {"@type": "Organization", "name": "大相撲を楽しもう", "url": SITE + "/", "sameAs": ["https://x.com/sumodo_jp"]},
    }, {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p}
                            for i, (n, p) in enumerate([(t["home"], t["homep"])] + crumbs)],
    }]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
        faq_html = f'<h2 id="faq">{t["faq"]}</h2>\n<dl class="faq">' + "".join(
            f"<dt>{q}</dt><dd>{a}</dd>" for q, a in faq) + "</dl>"
        body = body.replace("<!--FAQ-->", faq_html)
    import re as _re
    _n = [0]
    def _num(m):
        if m.group(1) == "faq":
            return m.group(0)
        _n[0] += 1
        return f'<h2 id="{m.group(1)}">{_n[0]}. '
    body = _re.sub(r'<h2 id="([^"]+)">', _num, body)
    def _ul(m):
        items = _re.findall(r'<li>(.*?)</li>', m.group(1), _re.S)
        pairs = [_re.match(r'<b>(.+?)</b>(?:：|: )(.*)$', it, _re.S) for it in items]
        if len(items) < 2 or not all(pairs):
            return m.group(0)
        return "".join(f'<h3>{x.group(1)}</h3>\n<p>{x.group(2)}</p>\n' for x in pairs)
    body = _re.sub(r'<ul>\s*((?:<li>.*?</li>\s*)+)</ul>', _ul, body, flags=_re.S)
    if lang == "ja":
        body += '<div class="byline"><b>この記事を書いた人</b>大相撲を楽しもう 編集部。大相撲をはじめて見る人のために、番付や観戦のしかたをやさしく解説しています。番付・日程・成績は日本相撲協会の公式情報で確かめてから書いています。</div>'
    crumb_html = f'<li><a href="{t["homep"]}">{t["home"]}</a></li>' + "".join(
        f'<li><a href="{p}">{n}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{n}</li>'
        for i, (n, p) in enumerate(crumbs))
    if lang == "ja":
        pub_disp = published.replace("-", "年", 1).replace("-", "月", 1) + "日"
    else:
        import datetime
        pub_disp = datetime.date.fromisoformat(published).strftime("%b %-d, %Y")
    eye = ""
    if path in IMAGES:
        f, ialt = IMAGES[path]
        eye = f'<figure class="art__eye"><img src="/assets/{f}" alt="{ialt}" decoding="async"></figure>\n'
    alt = ""
    if alternates:
        alt = "".join(f'\n<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alternates.items())
        alt += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{alternates.get("ja", path)}">'
    fonts = "Shippori+Mincho+B1:wght@500;700;800&family=Noto+Sans+JP:wght@400;500;700"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{t['site']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="{SITE}/assets/{IMAGES.get(path, ('hero-rikishi.jpg', ''))[0]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@sumodo_jp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;700;800&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="top__in">
  <a class="brand" href="{t['homep']}">{MARK}<span><b>{t['site']}</b><small>{t['sub']}</small></span></a>
  <nav aria-label="{t['menu']}">{nav}</nav>
</div></header>

<nav class="crumb" aria-label="{t['crumb']}"><ol>{crumb_html}</ol></nav>

<main>
<article class="art">
<p class="art__kicker">{kicker}</p>
<h1>{h1}</h1>
<p class="art__meta"><time datetime="{published}">{pub_disp}</time> {t['by']}</p>
{eye}{body}
</article>
</main>

<footer class="foot"><div class="foot__in">
  <a href="{t['homep']}">{t['home']}</a>{nav}<a href="https://x.com/sumodo_jp" target="_blank" rel="noopener me">X（@sumodo_jp）</a>
  <small>{t['copy']}</small>
</div></footer>
</body>
</html>
"""
