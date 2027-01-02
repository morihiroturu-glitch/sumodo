"""力士に会えるイベントまとめ（月ごと）を作る。
使い方: python3 tools/art_events.py site
新しいイベントは EVENTS に足す。のせるのは公式の案内ページで確かめられたものだけ。
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from page import page

CHECKED = "2026年12月26日確認。新川さくら館は2027年1月2日に再確認"
DATE = "2026-12-26"


def ev(date, name, who, text, info, url, label):
    return (f'<div class="spot"><h3>{date}　{name}</h3><p>{text}</p>'
            f'<p class="spot__info"><b>会える人</b>：{who}<br>{info}</p>'
            f'<p class="spot__links"><a href="{url}" target="_blank" rel="noopener">{label}</a></p></div>')


BODY = f"""
<p class="art__lead">テレビや国技館で見る力士に、もっと近くで会える機会があります。お正月のイベントで力比べをしたり、子どもが相撲を体験したり、引退する力士の晴れ舞台を見届けたり。このページでは、2027年1月から2月はじめにかけて、首都圏で力士や元力士に会えるイベントを、公式の案内で確かめられたものだけまとめました。見つかりしだい、足していきます。</p>

<nav class="toc" aria-label="目次"><b>この記事の内容</b><ol>
<li><a href="#list">いつ・どこで？（早見表）</a></li>
<li><a href="#how">力士には、どんなところで会えるの？</a></li>
<li><a href="#jan">お正月・1月に力士に会えるイベントは？</a></li>
<li><a href="#intai">引退相撲・断髪式は、いつ？</a></li>
<li><a href="#feb">2月はじめのイベントは？</a></li>
<li><a href="#later">その先、力士と触れ合える機会は？</a></li>
<li><a href="#manner">会いに行くときに気をつけることは？</a></li>
<li><a href="#faq">よくある質問</a></li>
</ol></nav>


<h2 id="list">力士に会えるイベントは、いつ・どこで？（早見表）</h2>
<div style="overflow-x:auto"><table class="quick" style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.6">
<thead><tr><th style="text-align:left;border-bottom:2px solid var(--kin);padding:6px 8px;white-space:nowrap">日にち</th><th style="text-align:left;border-bottom:2px solid var(--kin);padding:6px 8px">イベント（場所）</th><th style="text-align:left;border-bottom:2px solid var(--kin);padding:6px 8px;white-space:nowrap">料金</th></tr></thead>
<tbody>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>1/1〜3</b><br><small><span class="ended" data-end="2027-01-03" hidden>終了</span></small></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">お相撲さんと力比べ（東京スカイツリー・墨田区）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">天望デッキの入場券は公式で確認</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>1/2</b><br><small><span class="ended" data-end="2027-01-02" hidden>終了</span></small></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">お相撲さんがやって来る！（東京ドームシティ・文京区）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">観覧無料</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>1/2</b><br><small><span class="ended" data-end="2027-01-02" hidden>終了</span></small></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">力士来館・相撲体験会（湘南モールフィル・藤沢市）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">体験会は無料（小学生まで）</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>1/9</b></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">南部市場場所・元力士（ブランチ横浜南部市場・横浜市）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">条件あり</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>1/30</b></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">遠藤引退北陣襲名披露大相撲（両国国技館）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">チケット制</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>1/31</b></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">千代丸引退断髪式（両国国技館）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">チケット制</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>1/31</b></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">開運！お相撲さんと遊ぼう（新川さくら館・江戸川区）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">観覧無料／体験は200円・予約制</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>2/6</b></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">NHK福祉大相撲（両国国技館）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">チケット制</td></tr>
<tr><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top"><b>2/7</b></td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">日本大相撲トーナメント（両国国技館）</td><td style="border-bottom:1px solid rgba(60,48,28,.15);padding:7px 8px;vertical-align:top">チケット制</td></tr>
</tbody></table></div>
<p style="font-size:13.5px;color:var(--ink-2)">くわしい時間や参加の条件は、下のそれぞれの説明と公式の案内で確かめてください。日付が過ぎたイベントには「終了」と表示しています。4月の春巡業（東京・千葉・埼玉・神奈川の各地、チケット制）は、<a href="#later">「その先、力士と触れ合える機会は？」</a>で紹介しています。</p>

<h2 id="how">力士には、どんなところで会えるの？</h2>
<p>本場所のほかにも、力士が人前に出る機会はいろいろあります。お正月には、観光施設や百貨店、ショッピングセンターのイベントに、近くの相撲部屋の力士が招かれることがよくあります。力比べや写真撮影、餅つきなど、子どもから大人まで楽しめる内容が多いんです。</p>
<p>また、本場所の前には、横綱が神社で土俵入りを奉納する行事もあります。毎年1月には、初場所の前に東京の明治神宮で横綱の奉納土俵入りが行われています。2027年の日程は、発表されたらこのページに足します。</p>

<div class="term"><b>ことばのミニ解説</b><br>
<b>部屋（へや）</b>…力士が所属して、いっしょに暮らしながら稽古をする場所。親方（師匠）がまとめています。<br>
<b>引退相撲・断髪式（だんぱつしき）</b>…引退する力士のための特別な興行。お世話になった人たちが順番に大銀杏（まげ）にはさみを入れます。<br>
<b>巡業（じゅんぎょう）</b>…本場所のない時期に、力士たちが各地をまわって相撲を見せる行事。<br>
<b>初切（しょっきり）</b>…禁じ手などを面白おかしく見せる、笑いの出し物です。</div>

<h2 id="jan">お正月・1月に力士に会えるイベントは？</h2>
{ev("1月1日〜3日<span class='ended' data-end='2027-01-03' hidden>（終了）</span>", "東京スカイツリー「お相撲さんと力比べ」", "墨田区の木瀬部屋の力士",
    "お正月のイベントとして、地元・墨田区の木瀬部屋の力士と力比べをして、一緒に写真を撮れます。両国の国技館からも近い、墨田区らしいイベントです。",
    "<b>時間</b>：1月1日は9:00／11:00／13:00／14:30、1月2日・3日は9:30／11:00／13:00／14:00／15:00（各回約15分）<br><b>場所</b>：東京スカイツリー 天望デッキ フロア350<br><b>参加方法</b>：定員になりしだい、開始時間より前に受付が終わることがあります。天望デッキで行われるので、入場券や参加の条件は公式ページで確かめてください",
    "https://www.tokyo-skytree.jp/event/newyear2027/", "公式の案内（東京スカイツリー）")}
{ev("1月2日（土）<span class='ended' data-end='2027-01-02' hidden>（終了）</span>", "東京ドームシティ「お相撲さんがやって来る！」", "文京区ゆかりの伊勢ノ海部屋の現役力士",
    "力士どうしの真剣勝負を目の前で見られるステージイベントです。みんなで相撲健康体操を体験したり、力士に勝負を挑める「挑戦タイム」もあります。",
    "<b>時間</b>：1回目 11:00〜12:00、2回目 14:00〜15:00<br><b>場所</b>：東京ドームシティ ラクーアガーデンステージ<br><b>料金</b>：観覧無料",
    "https://www.tokyo-dome.co.jp/newyear/event", "公式の案内（東京ドームシティ）")}
{ev("1月2日（土）<span class='ended' data-end='2027-01-02' hidden>（終了）</span>", "湘南モールフィル「力士来館 湘南モールフィル場所」", "力士（部屋・お名前は案内にありません）",
    "力士が館内を練り歩き、子ども向けの相撲体験会も開かれます。",
    "<b>練り歩き</b>：11:00／15:00（各回約60分、館内各所）<br><b>相撲体験会</b>：13:00〜14:30、2階 モンサック前。対象は小学生まで、参加無料、先着75組（1組2名まで）。整理券は会場で10:30から配布<br><b>場所</b>：湘南モールフィル（神奈川県藤沢市）",
    "https://www.shonan-fill.com/event/", "公式の案内（湘南モールフィル）")}
{ev("1月9日（土）", "ブランチ横浜南部市場「南部市場場所」", "元力士（お名前は案内にありません）",
    "元力士が館内を練り歩き、餅つき体験会や写真撮影会が開かれます。相撲の取組はありません。荒天のときは中止です。",
    "<b>練り歩き</b>：10:00と15:00<br><b>餅つき体験会</b>：11:30〜12:00、先着30名（整理券は10:00からNANBU BASE前で配布。対象店舗2店舗以上で当日3,000円以上買い物したレシートが必要）<br><b>写真撮影会</b>：15:30〜16:00、先着30組（整理券は14:30から配布。公式LINEの友だち追加かInstagramのフォロー画面を見せて1人1枚）<br><b>場所</b>：海辺広場・NANBU BASE（横浜市金沢区鳥浜町1-1）",
    "https://www.branch-sc.com/yokohama_nanbu/shop/pop-eventnews.jsp?id=7540", "公式の案内（ブランチ横浜南部市場）")}
{ev("1月31日（日）", "新川さくら館「開運！お相撲さんと遊ぼう」", "中村部屋の親方・力士",
    "土俵入りや四股、取組の実演を、親方・力士の解説つきで見られます。子どもの相撲体験や、親方・力士が赤ちゃんを抱っこする撮影会もあります。ちゃんこ鍋などのキッチンカーも出ます。",
    "<b>開催時間</b>：10:00〜15:00<br><b>相撲パフォーマンス</b>：10:15〜10:35／13:00〜13:20、さくら館広場（観覧無料・予約不要）<br><b>ちびっこ相撲体験</b>：10:45〜11:45、4歳〜小学6年生、1人200円、定員100名程度（事前予約制）<br><b>赤ちゃん抱っこ撮影会</b>：13:30〜14:30、生後6か月〜2歳未満、1組200円、定員50組程度（事前予約制）<br>予約は12月15日から、電話か新川さくら館の窓口で（ホームページ・当日の受付はなし）<br><b>場所</b>：新川さくら館（東京都江戸川区船堀7-15-12）",
    "https://www.sakurakan-edogawa.jp/topics/detail/id=283", "公式の案内（新川さくら館）")}
<p>このほか、浅草ビューホテルでは、お正月に泊まる人だけが参加できる無料イベントとして、鳴戸部屋の力士による新春餅つきが案内されています。日時や申し込み方法は、<a href="https://www.viewhotels.co.jp/asakusa/news/2026/2026_2.html" target="_blank" rel="noopener">ホテルの公式の案内</a>から確かめてください。</p>
<p>1月10日から24日までは、両国国技館で一月場所（初場所）が開かれます。国技館への行き方や当日の楽しみ方は「<a href="/guide/kokugikan">両国国技館への行き方と、服装・持ち物のきほん</a>」で紹介しています。</p>

<h2 id="intai">引退相撲・断髪式は、いつ？</h2>
<p>力士が引退するときには、国技館で「引退相撲」が開かれ、大銀杏（おおいちょう）にはさみを入れる「断髪式」が行われます。相撲甚句や初切（しょっきり）など、本場所では見られない出し物もある特別な一日です。チケットが必要です。</p>
{ev("1月30日（土）", "遠藤引退北陣襲名披露大相撲", "元小結・遠藤（北陣親方）ほか",
    "人気力士だった元小結・遠藤の引退相撲です。",
    "<b>場所</b>：両国国技館<br><b>チケット</b>：チケットぴあのイス席は「予定枚数終了」と表示されています（2026年12月26日時点）",
    "https://kokugikan.sumo.or.jp/", "国技館の公式サイト（スケジュール）")}
{ev("1月31日（日）", "千代丸引退断髪式", "元幕内・千代丸ほか",
    "元幕内・千代丸の断髪式です。千代丸の最後の一番、相撲甚句、初切などが予定されています。",
    "<b>場所</b>：両国国技館<br><b>チケット</b>：チケットぴあで一般発売中と表示されています（2026年12月26日時点）",
    "https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671440", "チケットの案内（チケットぴあ）")}

<h2 id="feb">2月はじめのイベントは？</h2>
{ev("2月6日（土）", "第59回 NHK福祉大相撲", "幕内力士・親方",
    "力士と歌手が歌声を競う「お楽しみ歌くらべ」や初切など、にぎやかな出し物がある大会です。",
    "<b>時間</b>：13:00〜17:30（予定）、開場12:10<br><b>場所</b>：両国国技館<br><b>チケット</b>：チケットぴあで販売。イス席・溜席などは売り切れと表示されています（2026年12月26日時点）。当日券はありません",
    "https://www.npwo.or.jp/info/34398", "公式の案内（NHK厚生文化事業団）")}
{ev("2月7日（日）", "日本大相撲トーナメント 第五十一回大会", "幕内・十両の力士",
    "本場所とは別に、国技館で1日だけ開かれるトーナメント戦です。勝ち抜き戦なので、本場所とはちがう組み合わせの取組が見られます。チケットが必要です。",
    "<b>時間</b>：開場11:00、終了17:30（予定）<br><b>場所</b>：両国国技館<br><b>チケット</b>：イス席は1名3,300円から（4歳以上はチケットが必要）",
    "https://eplus.jp/grandsumo/", "公式のチケット案内（e+）")}

<h2 id="later">その先、力士と触れ合える機会は？</h2>
<p>春になると、力士たちが各地をまわる「春巡業」が始まります。巡業は本場所とちがって、朝の稽古の公開や、大銀杏を結う「髪結い」の実演、初切などがあり、力士との距離が近いのが魅力です。2027年の春巡業のうち、首都圏の会場は次のとおりです（チケットぴあの案内による）。</p>
<ul>
<li>4月9日（金）　南足柄場所（神奈川県）</li>
<li>4月11日（日）　城南大田場所（東京都大田区・日本工学院アリーナ）</li>
<li>4月14日（水）　すみだ場所（東京都墨田区・ひがしんアリーナ）※墨田区で初めての巡業</li>
<li>4月15日（木）　有明場所（東京都江東区・有明アリーナ）</li>
<li>4月16日（金）　柏場所（千葉県）</li>
<li>4月18日（日）　千葉場所（千葉市・ちばぎんアリーナ）</li>
<li>4月21日（水）　本庄場所（埼玉県）</li>
<li>4月23日（金）　足立未来場所（東京都足立区・東京武道館）</li>
<li>4月24日（土）　相模原場所（神奈川県）</li>
</ul>
<p>くわしい日程とチケットは、<a href="https://t.pia.jp/sports/sumo/" target="_blank" rel="noopener">チケットぴあの相撲のページ</a>で確かめてください。</p>
<p>首都圏の外では、大阪の空庭温泉 OSAKA BAY TOWER で、1月1日〜3日の新春イベントの中に元力士との餅つきが予定されています（<a href="https://corporate.iconia.co.jp/pressrelease/solaniwa-onsen-20261218/" target="_blank" rel="noopener">運営会社のお知らせ</a>）。</p>

<h2 id="manner">会いに行くときに気をつけることは？</h2>
<p>イベントの時間や内容は、当日の都合で変わることがあります。出かける前に、必ず公式の案内を見直してください。力士の写真を撮るときは、イベントの決まりにしたがい、撮影してよい時間や場所を守りましょう。人気のイベントは整理券がすぐになくなることもあるので、早めに着くと安心です。</p>
<p style="font-size:13.5px;color:var(--ink-2)">※このページの情報は、下の情報源（各イベントの公式の案内）で確認できた範囲で書いています。主催者の都合で中止や変更になることがあります。このページに広告や、主催者からの依頼による掲載はありません。</p>

<!--FAQ-->
<script type="application/ld+json">[{{"@context": "https://schema.org", "@type": "Event", "name": "お相撲さんと力比べ（東京スカイツリー）", "startDate": "2027-01-01", "endDate": "2027-01-03", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "東京スカイツリー 天望デッキ", "address": "東京都墨田区押上1-1-2"}}, "url": "https://www.tokyo-skytree.jp/event/newyear2027/"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "東京ドームシティ「お相撲さんがやって来る！」", "startDate": "2027-01-02", "endDate": "2027-01-02", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "東京ドームシティ ラクーアガーデンステージ", "address": "東京都文京区"}}, "url": "https://www.tokyo-dome.co.jp/newyear/event"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "湘南モールフィル 力士来館・相撲体験会", "startDate": "2027-01-02", "endDate": "2027-01-02", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "湘南モールフィル", "address": "神奈川県藤沢市"}}, "url": "https://www.shonan-fill.com/event/"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "ブランチ横浜南部市場「南部市場場所」", "startDate": "2027-01-09", "endDate": "2027-01-09", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "ブランチ横浜南部市場", "address": "神奈川県横浜市金沢区鳥浜町1-1"}}, "url": "https://www.branch-sc.com/yokohama_nanbu/shop/pop-eventnews.jsp?id=7540"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "遠藤引退北陣襲名披露大相撲", "startDate": "2027-01-30", "endDate": "2027-01-30", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "両国国技館", "address": "東京都墨田区横網1-3-28"}}, "url": "https://kokugikan.sumo.or.jp/"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "千代丸引退断髪式", "startDate": "2027-01-31", "endDate": "2027-01-31", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "両国国技館", "address": "東京都墨田区横網1-3-28"}}, "url": "https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671440"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "開運！お相撲さんと遊ぼう（新川さくら館）", "startDate": "2027-01-31", "endDate": "2027-01-31", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "新川さくら館", "address": "東京都江戸川区船堀7-15-12"}}, "url": "https://www.sakurakan-edogawa.jp/topics/detail/id=283"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "第59回 NHK福祉大相撲", "startDate": "2027-02-06", "endDate": "2027-02-06", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "両国国技館", "address": "東京都墨田区横網1-3-28"}}, "url": "https://www.npwo.or.jp/info/34398"}}, {{"@context": "https://schema.org", "@type": "Event", "name": "日本大相撲トーナメント 第五十一回大会", "startDate": "2027-02-07", "endDate": "2027-02-07", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {{"@type": "Place", "name": "両国国技館", "address": "東京都墨田区横網1-3-28"}}, "url": "https://eplus.jp/grandsumo/"}}]</script>

<div class="related"><b>あわせて読みたい</b><ul>
<li><a href="/news/2027-01-banzuke">初場所の番付をやさしく解説</a></li>
<li><a href="/guide/kokugikan">両国国技館への行き方と、服装・持ち物のきほん</a></li>
<li><a href="/guide/ryogoku">両国で相撲を楽しむ一日</a></li>
</ul></div>

<div class="src" style="overflow-wrap:anywhere"><b>情報源（{CHECKED}）</b><ul>
<li>東京スカイツリー「東京スカイツリーのお正月イベント2027」 <a href="https://www.tokyo-skytree.jp/event/newyear2027/" target="_blank" rel="noopener">https://www.tokyo-skytree.jp/event/newyear2027/</a></li>
<li>ブランチ横浜南部市場「迎春！ブランチ横浜南部市場にお相撲さんがやって来る！」 <a href="https://www.branch-sc.com/yokohama_nanbu/shop/pop-eventnews.jsp?id=7540" target="_blank" rel="noopener">https://www.branch-sc.com/yokohama_nanbu/shop/pop-eventnews.jsp?id=7540</a></li>
<li>東京ドームシティ「お正月イベント2027」 <a href="https://www.tokyo-dome.co.jp/newyear/event" target="_blank" rel="noopener">https://www.tokyo-dome.co.jp/newyear/event</a></li>
<li>浅草ビューホテル「2027年お正月イベントのご案内」 <a href="https://www.viewhotels.co.jp/asakusa/news/2026/2026_2.html" target="_blank" rel="noopener">https://www.viewhotels.co.jp/asakusa/news/2026/2026_2.html</a></li>
<li>湘南モールフィル「キャンペーン・イベント」 <a href="https://www.shonan-fill.com/event/" target="_blank" rel="noopener">https://www.shonan-fill.com/event/</a></li>
<li>新川さくら館「開運！お相撲さんと遊ぼう」 <a href="https://www.sakurakan-edogawa.jp/topics/detail/id=283" target="_blank" rel="noopener">https://www.sakurakan-edogawa.jp/topics/detail/id=283</a></li>
<li>国技館オフィシャルウェブサイト（遠藤引退北陣襲名披露大相撲） <a href="https://kokugikan.sumo.or.jp/" target="_blank" rel="noopener">https://kokugikan.sumo.or.jp/</a>、日本相撲協会のお知らせ <a href="https://www.sumo.or.jp/IrohaKyokaiInformation/detail?id=737" target="_blank" rel="noopener">https://www.sumo.or.jp/IrohaKyokaiInformation/detail?id=737</a></li>
<li>チケットぴあ「千代丸引退断髪式」 <a href="https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671440" target="_blank" rel="noopener">https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671440</a></li>
<li>NHK厚生文化事業団「第59回NHK福祉大相撲」 <a href="https://www.npwo.or.jp/info/34398" target="_blank" rel="noopener">https://www.npwo.or.jp/info/34398</a></li>
<li>チケットぴあ「相撲」（春巡業の一覧） <a href="https://t.pia.jp/sports/sumo/" target="_blank" rel="noopener">https://t.pia.jp/sports/sumo/</a></li>
<li>アイコニア「空庭温泉 新春イベント」 <a href="https://corporate.iconia.co.jp/pressrelease/solaniwa-onsen-20261218/" target="_blank" rel="noopener">https://corporate.iconia.co.jp/pressrelease/solaniwa-onsen-20261218/</a></li>
<li>ぴあ「令和九年 春巡業大相撲 千葉場所」プレスリリース <a href="https://www.zaikei.co.jp/releases/3687550/" target="_blank" rel="noopener">https://www.zaikei.co.jp/releases/3687550/</a></li>
<li>e+「日本大相撲トーナメント第五十一回大会」 <a href="https://eplus.jp/grandsumo/" target="_blank" rel="noopener">https://eplus.jp/grandsumo/</a></li>
</ul></div>
<script>(function(){{var n=Date.now();document.querySelectorAll(".ended[data-end]").forEach(function(e){{if(n>Date.parse(e.getAttribute("data-end")+"T23:59:59+09:00"))e.hidden=false;}});}})();</script>
"""
FAQ = [
    ("子どもも参加できる？", "参加できるイベントがあります。湘南モールフィル（1月2日）の相撲体験会は小学生までが対象で無料、新川さくら館（1月31日）のちびっこ相撲体験は4歳〜小学6年生が対象で、事前予約制です。"),
    ("予約や整理券は必要？", "イベントによってちがいます。見るだけなら予約のいらないものが多いですが、体験会や撮影会は整理券や事前予約が必要なことがあります。くわしくは各イベントの公式の案内を見てください。"),
    ("断髪式は誰でも見られる？", "引退相撲・断髪式は国技館で開かれる有料の興行で、チケットを買えば見られます。人気の回は早く売り切れることがあります。"),
    ("力士に会えるイベントは無料？", "イベントによります。お正月の施設のイベントは、施設の入場券や買い物のレシートが条件になっていることがあります。日本大相撲トーナメントのような大会はチケットが必要です。"),
    ("イベントの情報はどこで見つけられる？", "相撲部屋の公式サイトやSNS、百貨店や観光施設のイベントページで発表されます。このページでも、公式の案内で確かめられたものを見つけしだい足していきます。"),
    ("力士と写真を撮ってもいい？", "写真撮影会のように撮影が決められているイベントでは撮れます。イベントごとの決まりにしたがってください。"),
]

path = "/news/2027-01-events"
html = page(path=path,
            title="力士に会えるイベント2027｜お正月・1月の相撲イベント一覧【首都圏・日程と参加方法】",
            description="2027年1月から2月はじめに、首都圏で力士に会えるイベントをまとめました。スカイツリーや東京ドームシティのお正月イベント、江戸川区の相撲体験、遠藤の引退相撲、NHK福祉大相撲など。日時・場所・参加方法と公式の案内つき。",
            kicker="イベント情報｜2027年1月", h1="力士に会える！ お正月・1月の相撲イベントまとめ 2027（首都圏）",
            published=DATE, modified="2027-01-02",
            crumbs=[("ニュース", "/#reads"), ("力士に会えるイベント", path)], body=BODY, faq=FAQ)
fn = os.path.join(sys.argv[1], path.lstrip("/") + ".html")
open(fn, "w", encoding="utf-8").write(html)
print("ok", fn)
