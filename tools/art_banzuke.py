import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from page import page

BANZUKE = [
    ("横綱", "大の里", "豊昇龍"),
    ("大関", "霧島", "琴櫻"),
    ("大関", "安青錦", ""),
    ("関脇", "熱海富士", "朝乃山"),
    ("小結", "藤ノ川", "若元春"),
    ("前頭1", "藤凌駕", "義ノ富士"),
    ("前頭2", "金峰山", "藤青雲"),
    ("前頭3", "狼雅", "豪ノ山"),
    ("前頭4", "宇良", "朝白龍"),
    ("前頭5", "琴勝峰", "美ノ海"),
    ("前頭6", "隆の勝", "伯乃富士"),
    ("前頭7", "王鵬", "錦富士"),
    ("前頭8", "琴栄峰", "尊富士"),
    ("前頭9", "一山本", "大栄翔"),
    ("前頭10", "玉鷲", "欧勝馬"),
    ("前頭11", "平戸海", "寿之富士"),
    ("前頭12", "高安", "北の富士"),
    ("前頭13", "出羽ノ龍", "若隆景"),
    ("前頭14", "翔猿", "旭海雄"),
    ("前頭15", "阿炎", "風賢央"),
    ("前頭16", "嵐富士", "千代翔馬"),
    ("前頭17", "旭富士", ""),
]
NEW = {"旭富士", "風賢央"}
RE = {"若隆景", "翔猿", "千代翔馬"}


def cell(n):
    if not n:
        return "<td></td>"
    tag = '<span class="new">新入幕</span>' if n in NEW else '<span class="re">再入幕</span>' if n in RE else ""
    if n == "北の富士":
        return '<td>北の富士<br><small>（北の若から改名）</small></td>'
    return f"<td>{n}{tag}</td>"


rows = "\n".join(f"<tr><th>{r}</th>{cell(e)}{cell(w)}</tr>" for r, e, w in BANZUKE)

BODY = f"""
<p class="art__lead">2026年12月21日、日本相撲協会が一月場所（初場所）の番付を発表しました。初日は2027年1月10日、会場は東京・両国国技館です。史上最速での新入幕、大けがからの復活、元大関の三役復帰など、話題の多い番付になりました。はじめての方にもわかるように、用語の説明をはさみながら見どころをまとめます。</p>

<nav class="toc" aria-label="目次"><b>この記事の内容</b><ol>
<li><a href="#nums">数字で見る初場所</a></li>
<li><a href="#flow">上がった力士・下がった力士</a></li>
<li><a href="#t1">史上最速の新入幕 旭富士</a></li>
<li><a href="#t2">愛媛から戦後8人目の幕内 風賢央</a></li>
<li><a href="#t3">大けがから戻ってきた若隆景と、2人の再入幕</a></li>
<li><a href="#t4">元大関 朝乃山が関脇に</a></li>
<li><a href="#t5">大関 安青錦は「カド番」</a></li>
<li><a href="#t6">北の若が「北の富士」に</a></li>
<li><a href="#juryo">十両の入れかわり（新十両・幕下へ）</a></li>
<li><a href="#list">一月場所 幕内番付一覧</a></li>
<li><a href="#faq">よくある質問</a></li>
</ol></nav>

<h2 id="nums">数字で見る初場所</h2>
<ul class="nums">
<li><strong>7<small>場所</small></strong><span>旭富士が初土俵から新入幕までにかかった場所数。日本相撲協会の記録で1位のスピード昇進です</span></li>
<li><strong>31<small>年ぶり</small></strong><span>愛媛県出身の力士の新入幕。平成8年（1996年）の玉春日以来で、風賢央が実現しました</span></li>
<li><strong>32<small>場所ぶり</small></strong><span>元大関の朝乃山が関脇に戻ってきました。1場所は2か月なので、5年以上ぶりです</span></li>
<li><strong>3<small>人</small></strong><span>一度十両に落ちてから、幕内に戻ってきた力士（再入幕）。若隆景・翔猿・千代翔馬です</span></li>
</ul>

<h2 id="flow">上がった力士・下がった力士</h2>
<p>番付は、前の場所の成績で上下します。勝ち越せば上がり、負け越せば下がるのが基本です。今回、幕内と十両の境目、三役の顔ぶれで大きな動きがありました。</p>

<div class="flow" role="group" aria-label="番付の昇降">
  <div class="flow__row">
    <div class="flow__rank is-maku">三役</div>
    <div class="flow__body">
      <p class="mv up"><span class="mv__tag">三役に復帰</span><span class="mv__arrow">↑</span><span class="who"><b>朝乃山</b><small>前頭1 → 関脇</small></span><span class="who"><b>若元春</b><small>前頭7 → 小結</small></span></p>
      <p class="mv dn"><span class="mv__tag">地位が下がる</span><span class="mv__arrow">↓</span><span class="who"><b>藤ノ川</b><small>関脇 → 小結</small></span><span class="who"><b>義ノ富士</b><small>小結 → 前頭1</small></span><span class="who"><b>美ノ海</b><small>小結 → 前頭5</small></span></p>
    </div>
  </div>
  <div class="flow__row">
    <div class="flow__rank is-maku">幕内</div>
    <div class="flow__body">
      <p class="mv up"><span class="mv__tag">十両から昇進</span><span class="mv__arrow">↑</span><span class="who"><b>旭富士</b><small>新入幕</small></span><span class="who"><b>風賢央</b><small>新入幕</small></span><span class="who"><b>若隆景</b><small>再入幕</small></span><span class="who"><b>翔猿</b><small>再入幕</small></span><span class="who"><b>千代翔馬</b><small>再入幕</small></span></p>
      <p class="mv dn"><span class="mv__tag">十両へ</span><span class="mv__arrow">↓</span><span class="who"><b>朝紅龍</b></span><span class="who"><b>獅司</b></span><span class="who"><b>朝翠龍</b></span><span class="who"><b>時疾風</b></span><span class="who"><b>大青山</b></span></p>
    </div>
  </div>
  <div class="flow__row">
    <div class="flow__rank">十両</div>
    <div class="flow__body">
      <p class="mv up"><span class="mv__tag">幕下から昇進</span><span class="mv__arrow">↑</span><span class="who"><b>大碇</b><small>新十両</small></span><span class="who"><b>豪刃雄</b><small>新十両</small></span><span class="who"><b>夢道鵬</b><small>再十両</small></span></p>
      <p class="mv dn"><span class="mv__tag">幕下へ</span><span class="mv__arrow">↓</span><span class="who"><b>明生</b><small>幕下2枚目へ</small></span><span class="who"><b>羽出山</b><small>幕下6枚目へ</small></span><span class="who"><b>白熊</b><small>幕下9枚目へ</small></span></p>
    </div>
  </div>
</div>
<p class="flow__note">十一月場所と一月場所の番付（日本相撲協会の番付表）をくらべて作成しました。「十両へ」の5人は一月場所の十両に、「幕下へ」の3人は一月場所の幕下に、それぞれ名前があることを確認しています。</p>

<h2 id="t1"><span class="num">一</span>史上最速の新入幕 旭富士</h2>
<p>いちばんの話題は、伊勢ヶ濱部屋の旭富士（モンゴル出身、24歳）です。初土俵からわずか7場所で幕内に上がりました。日本相撲協会も「1位のスピード昇進」と紹介している、史上最速の記録です。十両はたった1場所で通過しました。</p>
<p>一月場所は、幕内のいちばん下にあたる東前頭17枚目からのスタートです。幕内の土俵でどこまで勝てるのか、注目されます。</p>
<dl class="term"><dt>東と西・〇枚目（まいめ）</dt><dd>番付は同じ地位を東と西に分けて並べます。同じ地位なら東のほうが少しだけ上です。前頭は上から1枚目、2枚目…と数え、数字が大きいほど下。一月場所の幕内は前頭17枚目の東までなので、旭富士は幕内のいちばん下にいます。</dd></dl>
<dl class="term"><dt>所要場所数（しょようばしょすう）</dt><dd>初土俵（はじめて本場所の土俵に上がること）から、ある地位に上がるまでにかかった場所の数。本場所は年6回なので、7場所はおよそ1年2か月です。</dd></dl>

<h2 id="t2"><span class="num">二</span>愛媛から戦後8人目の幕内 風賢央</h2>
<p>押尾川部屋の風賢央も、新入幕を果たしました。愛媛県出身の新入幕は、平成8年一月場所の玉春日以来で、戦後8人目です。十一月場所は十両で10勝5敗と好成績を残し、西前頭15枚目に入りました。</p>
<dl class="term"><dt>新入幕（しんにゅうまく）</dt><dd>はじめて幕内に上がること。幕内は番付の最上位のグループで、テレビ中継でおなじみの力士たちがそろいます。</dd></dl>

<h2 id="t3"><span class="num">三</span>大けがから戻ってきた若隆景と、2人の再入幕</h2>
<p>一度幕内から落ちた力士が戻ってくることを「再入幕」といいます。今回は3人です。</p>
<p>なかでも注目は荒汐部屋の若隆景です。左脚の大きな手術から復帰し、十一月場所は十両で14勝1敗。十両で優勝して、幕内に帰ってきました。かつては関脇まで上がった実力者です。</p>
<p>追手風部屋の翔猿、九重部屋の千代翔馬も、2場所ぶりに幕内へ戻りました。</p>
<dl class="term"><dt>再入幕（さいにゅうまく）</dt><dd>過去に幕内にいた力士が、十両に落ちたあと、ふたたび幕内に上がること。はじめての場合は「新入幕」と呼んで区別します。</dd></dl>

<h2 id="t4"><span class="num">四</span>元大関 朝乃山が関脇に</h2>
<p>高砂部屋の朝乃山は、32場所ぶりに関脇に戻りました。かつて大関まで上がりながら、長い休場などで番付を大きく下げた力士です。十一月場所は前頭筆頭で10勝5敗と勝ち越し、三役に返り咲きました。</p>
<p>もう一つの三役復帰は、荒汐部屋の若元春です。十一月場所は前頭7枚目で13勝2敗と大活躍しました。西の小結に入っています。</p>
<dl class="term"><dt>三役（さんやく）</dt><dd>大関・関脇・小結のこと。横綱を含めて「三役以上」ということもあります。三役になると、前頭（平幕）とは待遇も注目度も大きく変わります。</dd></dl>

<h2 id="t5"><span class="num">五</span>大関 安青錦は「カド番」</h2>
<p>大関の安青錦は、十一月場所を7勝8敗と負け越しました。そのため一月場所は「カド番」で迎えます。勝ち越せば大関のまま、負け越すと関脇に下がる、大事な場所です。</p>
<dl class="term"><dt>カド番（かどばん）</dt><dd>大関が負け越した次の場所のこと。カド番の場所でも負け越すと、大関から関脇に下がります。大関は、1場所負け越しただけでは地位が下がらない特別な地位です。</dd></dl>

<h2 id="t6"><span class="num">六</span>北の若が「北の富士」に</h2>
<p>西前頭12枚目の北の若が、しこ名を「北の富士」に改めました。北の富士は、第52代横綱が名乗ったしこ名です。</p>
<dl class="term"><dt>しこ名を継ぐ</dt><dd>力士の名前（しこ名）は、師匠や部屋にゆかりのある名前を受け継ぐことがあります。名力士のしこ名を名乗るのは、期待の大きさのあらわれです。</dd></dl>

<h2 id="juryo">十両の入れかわり　新十両・再十両の3人と、幕下に下がった3人</h2>
<p>十両に上がると「関取」と呼ばれ、給料が出るようになるなど、生活が大きく変わります。一月場所では、次の3人が十両に上がりました。</p>
<ul>
<li><b>大碇</b>（伊勢ノ海部屋・京都府出身）…新十両</li>
<li><b>豪刃雄</b>（武隈部屋・兵庫県出身）…新十両</li>
<li><b>夢道鵬</b>（大嶽部屋・東京都出身）…再十両</li>
</ul>
<p>入れかわりに、十両から幕下に下がったのは3人です。十一月場所で十両13枚目だった<b>明生</b>（立浪部屋）は5勝10敗、十両14枚目の<b>羽出山</b>（玉ノ井部屋）は4勝11敗、十両9枚目の<b>白熊</b>（二所ノ関部屋）は1日目に出場したあと休場し、0勝1敗14休でした。3人とも一月場所は幕下の上位から、関取への復帰をめざします。</p>
<dl class="term"><dt>休場（きゅうじょう）</dt><dd>けがや病気などで取組を休むこと。休んだ日は「休」と数え、勝ち星にはなりません。負け越しと同じように番付が下がる原因になります。</dd></dl>
<p>十両と幕下の違いは、<a href="/guide/juryo-makushita">「十両と幕下は何が違う？関取になると変わること」</a>でくわしく解説しています。</p>

<h2 id="list">一月場所 幕内番付一覧</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>地位</th><th>東</th><th>西</th></tr></thead>
<tbody>
{rows}
</tbody></table></div>
<p class="flow__note">大関は3人のため、安青錦は東の2番目（東の大関の2人目）に入っています。前頭17枚目は東のみです。</p>

<!--FAQ-->

<div class="related"><b>あわせて読みたい</b><ul>
<li><a href="/guide/juryo-makushita">十両と幕下は何が違う？関取になると変わること</a></li>
<li><a href="/rikishi">幕内力士を探す（出身地・部屋・得意技から検索）</a></li>
<li><a href="/#guide">はじめての国技館 観戦ガイド</a></li>
</ul></div>

<div class="src"><b>情報源（2026年12月21日確認）</b><ul>
<li>日本相撲協会 公式サイト（番付発表・新十両・再十両力士） <a href="https://www.sumo.or.jp/" rel="noopener" target="_blank">https://www.sumo.or.jp/</a></li>
<li>NHK、デイリースポーツ、Sumostats ほかの番付発表の報道（12月21日）</li>
<li>一月場所の幕内・十両・幕下の番付表：日本相撲協会 公式サイト（2026年12月21日、サイト管理者が画面を保存して照合）</li>
<li>十一月場所の番付と成績：ABEMA TIMES 番付・場所結果</li>
</ul></div>
"""

FAQ = [
    ("一月場所（初場所）はいつから？", "2027年1月10日（日）が初日で、15日間おこなわれます。会場は東京・両国国技館です。"),
    ("番付はいつ発表される？", "本場所の初日の2〜3週間ほど前に、日本相撲協会が発表します。一月場所の番付は2026年12月21日に発表されました。"),
    ("新入幕と再入幕の違いは？", "はじめて幕内に上がるのが新入幕、過去に幕内にいた力士が十両に落ちたあとに戻ってくるのが再入幕です。"),
    ("番付の東と西は、どちらが上？", "同じ地位なら東のほうが上です。たとえば東の前頭5枚目は、西の前頭5枚目より半枚ぶん上になります。"),
    ("カド番とはどういう意味？", "大関が負け越した次の場所のことです。その場所でも負け越すと、大関から関脇に下がります。"),
]

html = page(
    path="/news/2027-01-banzuke",
    title="【初場所2027】番付発表をやさしく解説｜旭富士が史上最速の新入幕・若隆景が再入幕｜大相撲を楽しもう",
    description="2027年一月場所（初場所）の番付をはじめての方向けに解説。旭富士の史上最速の新入幕、風賢央の新入幕、若隆景ら3人の再入幕、朝乃山の関脇復帰、安青錦のカド番、北の富士への改名、新十両まで、用語の説明つきでまとめました。",
    kicker="番付発表号｜令和九年 一月場所",
    h1="初場所の番付をやさしく解説　旭富士が史上最速の新入幕、若隆景が再入幕",
    published="2026-12-21", modified="2026-12-30",
    crumbs=[("初場所 番付発表", "/news/2027-01-banzuke")],
    body=BODY, faq=FAQ, kind="NewsArticle",
)
open(sys.argv[1], "w", encoding="utf-8").write(html)
print("ok", len(html))
