"""English pages (/en/). Usage: python3 tools/art_en.py site"""
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from page import page

DATE = "2026-12-25"
CHECKED = "checked Dec 25, 2026"


def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + quote(q)


def spot(cat, name, text, info, official=None, mapq=None):
    links = []
    if official:
        links.append(f'<a href="{official}" target="_blank" rel="noopener">Official site</a>')
    links.append(f'<a href="{maps(mapq or name)}" target="_blank" rel="noopener">Map</a>')
    return (f'<div class="spot"><span class="spot__cat">{cat}</span><h3>{name}</h3><p>{text}</p>'
            f'<p class="spot__info">{info}</p><p class="spot__links">{"".join(links)}</p></div>')


def src(items):
    lis = "".join(f'<li>{t} <a href="{u}" target="_blank" rel="noopener">{u}</a></li>' for t, u in items)
    return f'<div class="src" style="overflow-wrap:anywhere"><b>Sources ({CHECKED})</b><ul>{lis}</ul></div>'


RELATED = """<div class="related"><b>Read next</b><ul>
<li><a href="/en/guide/kokugikan">How to watch sumo at Ryogoku Kokugikan</a></li>
<li><a href="/en/guide/ryogoku">A sumo day in Ryogoku: chanko, souvenirs and sumo landmarks</a></li>
<li><a href="/en/">Enjoy Grand Sumo: home</a></li>
<li><a href="/">日本語版（Japanese site）</a></li>
</ul></div>"""

NOTE = ('<p style="font-size:13.5px;color:var(--ink-2)">Shop and venue details are based on the sources listed below. '
        'Opening hours, closing days and prices change, so please check each official site or a map app before you go. '
        'No listing on this page is paid or sponsored.</p>')

S_JSA_EN = ("Japan Sumo Association (English)", "https://www.sumo.or.jp/En/")
S_TICKET = ("Ticket Oosumo (official ticket site, English)", "https://sumo.pia.jp/en/")
S_ACCESS = ("Japan Sumo Association: access to Kokugikan (Japanese)", "https://www.sumo.or.jp/Watching/guide/tokyo/access/639/")
S_SCHED = ("Japan Sumo Association: tournament schedule (Japanese)", "https://www.sumo.or.jp/Admission/schedule/")
S_GUIDE = ("Japan Sumo Association: Tokyo tournament guidebook (re-entry, facilities, manners)",
           "https://www.sumo.or.jp/pdf/honbasho/kansen/tokyo/guidebook.pdf")
S_MUSEUM = ("Sumo Museum (Japan Sumo Association)", "https://www.sumo.or.jp/KokugikanSumoMuseum/")
S_NOMI = ("Sumo Museum: Nomi no Sukune pamphlet", "https://sumo.or.jp/pdf/kokugikan/nominosukune_pamphlet.pdf")
S_CITY4 = ("Sumida City: Ryogoku walking guide vol.4 (chanko restaurants, Aug 2025)",
           "https://www.city.sumida.lg.jp/bunka_kanko/annnai/kankou/ryougoku_machiaruki.files/kawaraban_4.pdf")
S_CITY5 = ("Sumida City: Ryogoku walking guide vol.5 (Ekoin and sumo history)",
           "https://www.city.sumida.lg.jp/bunka_kanko/annnai/kankou/ryougoku_machiaruki.files/kawaraban_5.pdf")
S_GOTOKYO = ("GO TOKYO: sumo culture spots (Jan 13, 2026)", "https://www.gotokyo.org/jp/new-and-now/new-and-trending/260113/topics.html")
S_EKOIN = ("GO TOKYO: Ekoin Temple", "https://www.gotokyo.org/jp/spot/912/index.html")
S_WALK = ("GO TOKYO: walking Ryogoku (Edo NOREN)", "https://www.gotokyo.org/jp/story/walks-and-tours/ryogoku/index.html")
S_TAKA = ("Ryogoku Takahashi (official)", "http://edo-sumo.d.dooo.jp/")
S_EDOHAKU = ("Tokyo Metropolitan Government: Edo-Tokyo Museum reopening (Mar 2026)",
             "https://www.metro.tokyo.lg.jp/information/press/2026/03/2026030610")

# ------------------------------------------------------------------ home
HOME = f"""
<p class="art__lead">Sumo is easier to enjoy than it looks. You do not need to know the rules or the wrestlers' names to have a great day at the arena. This site explains grand sumo gently, for people seeing it for the very first time, and helps you plan a visit to Ryogoku, Tokyo's sumo town.</p>

<h2 id="next">When is the next tournament in Tokyo?</h2>
<p>The next Tokyo tournament is the <b>January 2027 Grand Sumo Tournament</b>, held at Ryogoku Kokugikan from <b>Sunday, January 10 to Sunday, January 24, 2027</b>.</p>
<p>There are six grand tournaments (<i>honbasho</i>) a year, each lasting 15 days. Three of them are held in Tokyo, in January, May and September. The others take place in Osaka (March), Nagoya (July) and Fukuoka (November).</p>

<h2 id="start">Where should I start?</h2>
<div class="cards">
<a href="/en/guide/kokugikan"><b>How to watch sumo at Kokugikan</b><span>Getting there, tickets, seats, the daily schedule and manners</span></a>
<a href="/en/guide/ryogoku"><b>A sumo day in Ryogoku</b><span>Chanko hot pot, souvenirs and sumo landmarks around the arena</span></a>
</div>

<h2 id="ranks">What do I need to know about the ranks?</h2>
<p>Every wrestler has a rank on the <i>banzuke</i>, the official ranking list published before each tournament. From the top, the ranks in the top division are <b>yokozuna</b> (grand champion), <b>ozeki</b>, <b>sekiwake</b>, <b>komusubi</b> and <b>maegashira</b>. The bouts get more exciting as the day goes on, because higher-ranked wrestlers fight later in the afternoon.</p>
<dl class="term"><dt>Basho</dt><dd>A sumo tournament. Each one lasts 15 days, and a wrestler's record in it decides whether he moves up or down the rankings for the next one.</dd></dl>

<!--FAQ-->

{RELATED}

{src([S_SCHED, S_JSA_EN])}
"""
HOME_FAQ = [
    ("Can I watch sumo in Tokyo all year round?", "Grand tournaments in Tokyo are held three times a year, in January, May and September, at Ryogoku Kokugikan. Each lasts 15 days."),
    ("Do I need to understand the rules?", "Not really. The basics are simple: a wrestler loses if he steps out of the ring or touches the ground with any part of his body other than the soles of his feet."),
]

# ------------------------------------------------------------------ kokugikan
KOKUGIKAN = f"""
<p class="art__lead">Ryogoku Kokugikan is Tokyo's home of sumo. This guide covers everything a first-time visitor usually wonders about: how to get there, how to get tickets, which seat to choose, when to arrive and how to behave in the arena.</p>

<nav class="toc" aria-label="Contents"><b>Contents</b><ol>
<li><a href="#where">Where is Ryogoku Kokugikan?</a></li>
<li><a href="#tickets">How do I get tickets?</a></li>
<li><a href="#seats">Which seat should I choose?</a></li>
<li><a href="#time">What time should I arrive?</a></li>
<li><a href="#wear">What should I wear and bring?</a></li>
<li><a href="#inside">What is there inside?</a></li>
<li><a href="#manner">Are there any manners to know?</a></li>
<li><a href="#faq">FAQ</a></li>
</ol></nav>

<h2 id="where">Where is Ryogoku Kokugikan?</h2>
<div class="tbl-wrap"><table class="tbl cmp"><tbody>
<tr><th>Address</th><td>1-3-28 Yokoami, Sumida-ku, Tokyo</td></tr>
<tr><th>Nearest station</th><td>JR Sobu Line, Ryogoku Station (West Exit): about a 2-minute walk<br>Toei Oedo Line, Ryogoku Station: about a 5-minute walk</td></tr>
<tr><th>Parking</th><td>None. Please come by train.</td></tr>
</tbody></table></div>
<p>The JR station is the easiest option. Note that the Oedo Line station has the same name but is in a slightly different place.</p>

<h2 id="tickets">How do I get tickets?</h2>
<p>Buy from the official ticket site, <a href="https://sumo.pia.jp/en/" target="_blank" rel="noopener">Ticket Oosumo</a>, which has an English version. You can find the sale date for each tournament on the <a href="https://www.sumo.or.jp/En/" target="_blank" rel="noopener">Japan Sumo Association's English site</a>.</p>
<ul>
<li>Tickets go on sale about a month before each tournament, and weekends and the final day sell out quickly. Check the sale date and be ready when it opens.</li>
<li>Avoid unofficial resale sites. Prices are often much higher and there is little protection if something goes wrong.</li>
</ul>

<h2 id="seats">Which seat should I choose?</h2>
<p><b>Box seats (masu-seki)</b> are on the ground floor. Each box is a small square area with floor cushions; you take off your shoes and sit on the floor, and a box is usually shared by a group. They are close to the ring and you can eat and drink while you watch.</p>
<p><b>Chair seats</b> are on the second floor. You can see the whole ring, many are reasonably priced, and they are comfortable if sitting on the floor for hours sounds hard.</p>
<dl class="term"><dt>Dohyo</dt><dd>The sumo ring: a raised platform of packed clay with a circle marked by straw bales. A wrestler loses if he steps out of the circle or touches the ground with anything but the soles of his feet.</dd></dl>

<h2 id="time">What time should I arrive?</h2>
<p>Bouts start in the morning with the youngest, lowest-ranked wrestlers and build up to the top division in the late afternoon. Times are approximate:</p>
<ol class="flow">
<li><b>Around 9:00</b> — The first bouts, by wrestlers in the lowest division.</li>
<li><b>Around 14:15</b> — Ring-entering ceremony of the <i>juryo</i> division, the first rank of "salaried" wrestlers.</li>
<li><b>Around 15:40</b> — Ring-entering ceremonies of the top (<i>makuuchi</i>) division and the yokozuna. The most colorful moment of the day.</li>
<li><b>Around 18:00</b> — The final bout of the day.</li>
</ol>
<p>For a first visit, arriving by early afternoon is enough to see all the highlights.</p>

<h2 id="wear">What should I wear and bring?</h2>
<p>There is no dress code. Everyday clothes are fine. If you have a box seat, loose trousers and shoes that are easy to take off make the day much more comfortable. In January, bring a layer you can put on and take off easily.</p>
<ul>
<li>Your ticket (paper, or the QR code on your phone)</li>
<li>A phone charger or power bank, especially if you use a QR ticket</li>
<li>A small bag — space in box seats is limited</li>
</ul>

<h2 id="inside">What is there inside?</h2>
<ul>
<li><b>Re-entry once a day</b>: you can leave and come back in once a day, through the South Gate. Many people step out for lunch in the neighborhood.</li>
<li><b>Food</b>: the famous Kokugikan yakitori (grilled chicken skewers), bento boxes and, during tournaments, special chanko hot pot. You do not need to bring food.</li>
<li><b>Sumo Museum</b>: free to enter. During tournaments it is open to ticket holders. Exhibits change through the year.</li>
<li><b>Official shop</b>: sumo goods sold by the Japan Sumo Association.</li>
</ul>

<h2 id="manner">Are there any manners to know?</h2>
<p>There are only a few things the Japan Sumo Association asks of spectators:</p>
<ul>
<li>No heckling or whistling with your fingers</li>
<li>Do not throw anything into the ring — including the cushions, even after a big upset</li>
<li>Do not bring your own floor chairs</li>
<li>Do not stand in the aisles or block the view of people behind you</li>
</ul>

<!--FAQ-->

{RELATED}

{src([S_ACCESS, S_SCHED, S_GUIDE, S_TICKET, S_JSA_EN, S_MUSEUM])}
"""
KOKUGIKAN_FAQ = [
    ("How do I get to Ryogoku Kokugikan?", "Take the JR Sobu Line to Ryogoku Station and use the West Exit; the arena is about a 2-minute walk. There is no parking."),
    ("Where can I buy sumo tickets in English?", "From the official ticket site, Ticket Oosumo (sumo.pia.jp/en). Sale dates are announced on the Japan Sumo Association's English site."),
    ("Can I leave the arena and come back?", "Yes, once a day, through the South Gate."),
    ("Is there a dress code?", "No. Everyday clothes are fine. For box seats, loose trousers and shoes that are easy to take off are recommended."),
]

# ------------------------------------------------------------------ ryogoku
RYOGOKU = f"""
<p class="art__lead">Ryogoku is not just where the arena is. It is a whole sumo neighborhood, with sumo stables, chanko restaurants run by former wrestlers, and temples and shrines tied to sumo's history. Here is how to turn a day at the sumo into a day in Ryogoku.</p>

<nav class="toc" aria-label="Contents"><b>Contents</b><ol>
<li><a href="#plan">What does a sumo day look like?</a></li>
<li><a href="#chanko">What is chanko, and where can I eat it?</a></li>
<li><a href="#sights">Which sumo landmarks are nearby?</a></li>
<li><a href="#souvenir">Where can I buy sumo souvenirs?</a></li>
<li><a href="#faq">FAQ</a></li>
</ol></nav>

<h2 id="plan">What does a sumo day look like?</h2>
<ol class="flow">
<li><b>Morning: walk the sumo town</b><br>From the West Exit of JR Ryogoku Station, walk along Kokugikan-dori to see bronze wrestler statues and the handprints of past yokozuna, then visit Ekoin Temple.</li>
<li><b>Lunch: chanko hot pot</b><br>Try the hearty stew sumo wrestlers eat, at a restaurant in Ryogoku. Some offer lunch sets.</li>
<li><b>Afternoon: the arena</b><br>Be in your seat for the top-division ring-entering ceremony, around 15:40. <a href="/en/guide/kokugikan">How to watch sumo at Kokugikan</a></li>
<li><b>Evening: souvenirs</b><br>After the final bout (around 18:00), pick up sumo goods or Japanese sweets on the way home.</li>
</ol>

<h2 id="chanko">What is chanko, and where can I eat it?</h2>
<p><i>Chanko</i> originally means any food eaten by sumo wrestlers in their stables. The best known is <b>chanko-nabe</b>, a big hot pot of meat, fish and vegetables. Chicken is a popular ingredient: a chicken stands on two legs and never puts its hands on the ground — and in sumo, touching the ground means losing.</p>
<p>During tournaments, special chanko is also served inside the arena. Around the station there are many chanko restaurants; these are a few with clear sumo ties, as introduced by Sumida City:</p>
{spot("Chanko", "Chanko Kawasaki（ちゃんこ川﨑）", "One of the oldest chanko restaurants in Ryogoku, founded by a former wrestler.", "2-13-1 Ryogoku, Sumida-ku", mapq="ちゃんこ川崎 両国")}
{spot("Chanko", "Chanko Kirishima（ちゃんこ霧島）", "Run by former ozeki Kirishima. The main restaurant is a minute from the station, and there is a second one inside Edo NOREN next to the West Exit.", "Main: 2-13-7 Ryogoku / Edo NOREN: 1-3-20 Yokoami, Sumida-ku", mapq="ちゃんこ霧島 両国本店")}
{spot("Chanko", "Chanko Ouchi（ちゃんこ大内）", "Founded by former ozeki Ouchiyama, keeping the flavor of the Tokitsukaze stable. Known for its chicken-broth <i>tori soppu</i> pot.", "2-9-6 Ryogoku, Sumida-ku", mapq="ちゃんこ大内 両国")}
{spot("Chanko, with a ring", "Hananomai, Edo-Tokyo Museum branch（両国八百八町 花の舞）", "A restaurant with a full-size sumo ring and box seating inside — an easy, fun place to try chanko.", "1-1-15 Kamezawa, Sumida-ku", mapq="両国八百八町 花の舞 江戸東京博物館前店")}
<p>During tournaments these restaurants get busy around bout times, so book ahead if you can. <a href="/guide/ryogoku-chanko">More restaurants (Japanese)</a></p>

<h2 id="sights">Which sumo landmarks are nearby?</h2>
{spot("Museum", "Sumo Museum", "Inside Kokugikan. Woodblock prints, ranking lists and ceremonial aprons, with exhibits that change through the year. Free entry; during tournaments it is open to ticket holders.", "1F, Ryogoku Kokugikan / closed on some days — check the official site", official="https://www.sumo.or.jp/KokugikanSumoMuseum/", mapq="相撲博物館 両国")}
{spot("Photo spot", "Wrestler statues and yokozuna handprints", "Bronze statues of wrestlers line Kokugikan-dori just outside the station. The pedestals carry handprints of past yokozuna — put your hand against one and compare.", "Along Kokugikan-dori, near the West Exit of JR Ryogoku Station", mapq="国技館通り 力士像 両国")}
{spot("Temple", "Ekoin Temple（回向院）", "The center of sumo in the Edo period. From 1833 it was the regular venue for tournaments, and for 76 years — until the first Kokugikan opened in 1909 — sumo here was simply called \"Ekoin sumo\". The Chikarazuka stone, built by the sumo association in 1936, is where new recruits still pray for strength.", "About a 3-minute walk from the West Exit of JR Ryogoku Station", mapq="回向院 両国")}
{spot("Shrine", "Nomi no Sukune Shrine（野見宿禰神社）", "Dedicated to Nomi no Sukune, the god of sumo. A monument lists every yokozuna in history, and before each Tokyo tournament the sumo association holds a ceremony here. New yokozuna perform their ring-entering ceremony at this shrine.", "2-8-10 Kamezawa, Sumida-ku / about 6 minutes from Oedo Line Ryogoku Station (Exit A4)", mapq="野見宿禰神社 墨田区亀沢")}
{spot("Photo spot", "-Ryogoku- Edo NOREN", "A food hall right next to the West Exit of JR Ryogoku Station, with a full-size sumo ring in the middle.", "1-3-20 Yokoami, Sumida-ku", mapq="両国 江戸NOREN")}
{spot("Museum", "Edo-Tokyo Museum", "A large museum on how Edo became Tokyo, right next to Kokugikan. It reopened on March 31, 2026 after about four years of renovation.", "1-4-1 Yokoami, Sumida-ku", official="https://www.edo-tokyo-museum.or.jp/", mapq="江戸東京博物館")}

<h2 id="souvenir">Where can I buy sumo souvenirs?</h2>
{spot("Inside the arena", "Official shop and Kokugikan yakitori", "The Japan Sumo Association's official shop sells sumo goods, and the famous yakitori tastes good even cold, so many people take it home.", "Inside Ryogoku Kokugikan (a ticket is needed on tournament days)", mapq="両国国技館")}
{spot("Inside the arena", "Sumo Museum amulets", "The Sumo Museum offers amulets, fortune slips and votive plaques, including those of Nomi no Sukune Shrine.", "1F, Ryogoku Kokugikan", official="https://www.sumo.or.jp/KokugikanSumoMuseum/", mapq="相撲博物館 両国")}
{spot("Sumo goods", "Ryogoku Takahashi（両国 高はし）", "Founded in 1912, this shop has made the name-embroidered cushions that top wrestlers use. It also sells sumo-themed mugs, teacups, key rings and coin purses.", "4-31-15 Ryogoku, Sumida-ku", official="http://edo-sumo.d.dooo.jp/", mapq="両国 高はし")}
{NOTE}

<!--FAQ-->

{RELATED}

{src([S_CITY4, S_CITY5, S_GUIDE, S_MUSEUM, S_NOMI, S_GOTOKYO, S_EKOIN, S_WALK, S_TAKA, S_EDOHAKU])}
"""
RYOGOKU_FAQ = [
    ("What is chanko-nabe?", "A big hot pot of meat, fish and vegetables eaten by sumo wrestlers. The word chanko originally means any food wrestlers eat in their stables."),
    ("Can I leave the arena for lunch?", "Yes. Re-entry is allowed once a day through the South Gate, so you can eat chanko in town and come back."),
    ("What can I see in Ryogoku when there is no tournament?", "The Sumo Museum (check its closing days), Ekoin Temple, Nomi no Sukune Shrine, the wrestler statues on Kokugikan-dori and the ring at Edo NOREN."),
]

PAGES = [
    ("/en/", "Enjoy Grand Sumo | A gentle guide to sumo in Tokyo for first-timers",
     "A beginner-friendly English guide to grand sumo in Tokyo: when the next tournament is, how to watch at Ryogoku Kokugikan, and how to spend a sumo day in Ryogoku.",
     "Sumo for first-timers", "Enjoy Grand Sumo: a gentle guide for first-timers", HOME, HOME_FAQ, [], {"ja": "/", "en": "/en/"}, "WebPage"),
    ("/en/guide/kokugikan", "How to Watch Sumo at Ryogoku Kokugikan | Tickets, Seats, Schedule and Manners",
     "A first-timer's guide to watching sumo in Tokyo: how to get to Ryogoku Kokugikan, how to buy official tickets in English, box vs chair seats, the daily schedule, what to wear and the few manners to know.",
     "Watching sumo in Tokyo", "How to watch sumo at Ryogoku Kokugikan", KOKUGIKAN, KOKUGIKAN_FAQ,
     [("How to watch sumo at Kokugikan", "/en/guide/kokugikan")], {"ja": "/guide/kokugikan", "en": "/en/guide/kokugikan"}, "Article"),
    ("/en/guide/ryogoku", "A Sumo Day in Ryogoku | Chanko, Souvenirs and Sumo Landmarks near Kokugikan",
     "Plan a full sumo day in Ryogoku, Tokyo: what chanko hot pot is and where to try it, sumo landmarks like Ekoin Temple and Nomi no Sukune Shrine, and where to buy sumo souvenirs around Kokugikan.",
     "Around the arena", "A sumo day in Ryogoku: chanko, souvenirs and sumo landmarks", RYOGOKU, RYOGOKU_FAQ,
     [("A sumo day in Ryogoku", "/en/guide/ryogoku")], {"ja": "/guide/ryogoku", "en": "/en/guide/ryogoku"}, "Article"),
]

out = sys.argv[1]
for path, title, desc, kicker, h1, body, faq, crumbs, alts, kind in PAGES:
    html = page(path=path, title=title, description=desc, kicker=kicker, h1=h1, published=DATE, modified=DATE,
                crumbs=crumbs, body=body, faq=faq, kind=kind, lang="en", alternates=alts)
    fn = os.path.join(out, path.lstrip("/") + ("index.html" if path.endswith("/") else ".html"))
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w", encoding="utf-8").write(html)
    print("ok", fn, len(html))
