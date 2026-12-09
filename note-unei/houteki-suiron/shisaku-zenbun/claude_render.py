import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# 書体の候補（2026-12-09 比較用）。weight: そのファイルの太さ。CSSの太さ（500/700/900）は手元にある一番近い太さで描かれる
FONTS = {
    'noto': ('Noto Sans CJK JP', []),
    'bizud': ('BIZ UDPGothic', [('BIZUDPGothic/BIZUDPGothic-Regular.ttf', 400), ('BIZUDPGothic/BIZUDPGothic-Bold.ttf', 700)]),
    'zenmaru': ('Zen Maru Gothic', [('ZenMaruGothic/ZenMaruGothic-Medium.ttf', 500), ('ZenMaruGothic/ZenMaruGothic-Bold.ttf', 700), ('ZenMaruGothic/ZenMaruGothic-Black.ttf', 900)]),
    'mplusr': ('M PLUS Rounded 1c', [('MPLUSRounded1c/MPLUSRounded1c-Medium.ttf', 500), ('MPLUSRounded1c/MPLUSRounded1c-Bold.ttf', 700), ('MPLUSRounded1c/MPLUSRounded1c-ExtraBold.ttf', 800), ('MPLUSRounded1c/MPLUSRounded1c-Black.ttf', 900)]),
    'klee': ('Klee One', [('KleeOne/KleeOne-Regular.ttf', 400), ('KleeOne/KleeOne-SemiBold.ttf', 600)]),
}
KEY = sys.argv[1] if len(sys.argv) > 1 else 'noto'
FAM, FILES = FONTS[KEY]
FACE = ''.join(f"@font-face{{font-family:'{FAM}';src:url('file://{HERE}/fonts/{p}');font-weight:{w}}}" for p, w in FILES)
OUT = 'claude_R08-Q01-イ_note_v2' + ('' if KEY == 'noto' else '_' + KEY)
import html, budoux
_P=budoux.load_default_japanese_parser()
def e(t):
    return '<wbr>'.join(html.escape(x) for x in _P.parse(t))
from playwright.sync_api import sync_playwright
rows=[
 ('どんなとき',False,'自己の占有に前の占有者の占有を併せて主張することができる','甲土地がA所有であると過失なく信じたCに対して甲土地を売却して引き渡した','CはAの占有を引き継いだ'),
 ('誰が',False,'前の占有者の占有を併せて主張する場合には、その瑕疵をも承継する','Aは、甲土地がB所有であることを知りながら','Aの分を足すと、Aの悪意も引き継ぐ'),
 ('何を',False,'他人の物を占有した者は、その所有権を取得する','甲土地の所有権を時効により取得',None),
 ('いつまでに',True,'二十年間、所有の意思をもって','7年が経過したときは','Aの分を足すと20年、Cだけなら10年。7年はどちらにも足りない'),
 ('義務か',False,'その所有権を取得する','取得することができる',None),
]
R=''.join(f'''<div class="row {'ng' if ng else ''}"><div class="slot">{e(s)}</div><div class="cell">{html.escape(l)}</div>
<div class="mark">{'<svg width="60" height="60" viewBox="0 0 60 60"><path d="M10 10L50 50M50 10L10 50" stroke="#C8432F" stroke-width="9" stroke-linecap="round"/></svg>' if ng else '<svg width="62" height="62" viewBox="0 0 62 62"><circle cx="31" cy="31" r="25" fill="none" stroke="#2F6FB5" stroke-width="8"/></svg>'}</div><div class="cell shi">{html.escape(r)}{f'<div class="note">{e(n)}</div>' if n else ''}</div></div>''' for s,ng,l,r,n in rows)
P1='Aは、甲土地がB所有であることを知りながら、平穏に、かつ、公然と、甲土地の自主占有を開始し、その3年後、甲土地がA所有であると過失なく信じたCに対して甲土地を売却して引き渡した。この場合において、Cが、平穏に、かつ、公然と、甲土地の自主占有を開始し、'
doc=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>
'''+FACE+f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{-webkit-font-smoothing:antialiased}}
:root{{--blue:#2F6FB5;--red:#C8432F;--ink:#1A1A1A;--sub:#5D6B78;--bg:#F7F3EE}}
html,body{{width:1080px;height:1920px}}
body{{background:var(--bg);font-family:'{FAM}','Noto Sans CJK JP',sans-serif;color:var(--ink);padding:0 54px 64px;display:flex;flex-direction:column}}
.h1{{font-size:64px;font-weight:900;text-align:center;line-height:76px;margin-top:40px;letter-spacing:1px}}
.h2{{font-size:38px;font-weight:900;text-align:center;line-height:52px;white-space:nowrap}}
.lab{{font-size:28px;font-weight:900;color:var(--sub);margin-top:14px;line-height:38px}}
.full{{text-wrap:pretty;line-break:strict;background:#fff;border:3px solid #8A8F96;border-radius:20px;padding:16px 24px;font-size:31px;font-weight:700;line-height:1.55}}
.full b{{color:var(--red);font-weight:900}}
/* 左右の列は同じ幅に固定（内幅964px＝枠名184＋条文352＋印76＋肢352） */
.head,.row{{display:grid;grid-template-columns:184px 352px 76px 352px}}
.head{{border:4px solid transparent}}
.cell{{min-width:0}}
.head{{margin-top:22px;font-size:40px;font-weight:900;color:var(--sub);line-height:52px;margin-bottom:10px}}
.head div{{text-align:center}}
.rows{{flex:1 1 auto;display:flex;flex-direction:column;gap:12px;min-height:0}}
.row{{flex:1 1 0;align-items:stretch;background:#fff;border:4px solid var(--blue);border-radius:20px}}
.row>div{{display:flex;flex-direction:column;justify-content:center}}
.slot{{font-size:34px;font-weight:900;text-align:center;align-items:center;white-space:nowrap;background:#DCE9F7;border-radius:16px 0 0 16px}}
/* 本文は左右とも同じ幅（352−左右14×2＝324px＝1行10字）いっぱいまで詰める。文節で折ると行が短くなり左右で幅が変わるため、本文だけは文字単位（禁則つき）で折る */
.cell{{font-size:32px;font-weight:700;line-height:1.38;padding:10px 14px;word-break:normal;line-break:strict}}
/* 〇の列は塗らない（ユーザー指示）。区切り線を2pxにして箱を分け、×の行だけ薄い赤で塗る。条文・肢の白い枠が同じ大きさの2つの箱に見えるようにする（区切り線が薄いと条文側が広く見えたため） */
.mark{{border-left:2px solid #C9D2DC;border-right:2px solid #C9D2DC}} .ng .mark{{background:#F8DCD6;border-color:#E9B9AE}}
.mark{{font-size:64px;font-weight:900;text-align:center;align-items:center;color:var(--blue)}}
.ng{{border-color:var(--red);background:#FCEBE7}} .ng .slot{{background:#F7D5CE}}
.ng .mark{{color:var(--red)}} .ng .shi{{color:var(--red);font-weight:900}} .ng .shi .note{{color:var(--sub)}}
.note{{word-break:keep-all;overflow-wrap:anywhere;font-size:25px;font-weight:700;color:var(--sub);margin-top:8px;line-height:1.35}}
.concl{{margin-top:16px;height:66px;border:5px solid var(--red);border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:31px;font-weight:900;color:var(--red)}}
</style></head><body>
<div class="h1">令和8年度 第1問 イ</div><div class="h2">民法第162条・第187条　占有の承継と時効の期間</div>
<div class="lab">肢の全文</div>
<div class="full">{e(P1)}<b>7年が経過したときは、</b>Cは、甲土地の所有権を時効により取得することができる。</div>
<div class="head"><div></div><div>条文の言葉</div><div></div><div>肢の言葉</div></div>
<div class="rows">{R}</div>
<div class="concl">ひっかけの型：数字・期間のすり替え</div>
</body></html>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),OUT+'.html'),'w').write(doc)
with sync_playwright() as p:
    import glob
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))[-1])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file://'+os.path.abspath(os.path.dirname(__file__))+'/'+OUT+'.html')
    pg.evaluate('document.fonts.ready.then(()=>1)')
    print(pg.evaluate('document.documentElement.scrollHeight'), pg.evaluate('JSON.stringify([...document.querySelectorAll(".row")].map(r=>[Math.round(r.getBoundingClientRect().height), r.scrollHeight>r.clientHeight+2]))'), pg.evaluate('JSON.stringify(document.querySelector(".concl").getBoundingClientRect())'))
    pg.screenshot(path=os.path.join(os.path.dirname(os.path.abspath(__file__)),OUT+'.png'))
    b.close()
