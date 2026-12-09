"""並べ比べ図（全文入り・note用 1080×1920）を Claude（HTML＋Playwright）で描く。
使い方: python3 render.py data/R08-Q01-イ.json [出力先フォルダ]（正式版＝枠名は縦書き。--yoko で旧い横書きの形）
形の決まり（寸法・色・書体）は FORMAT.md。ここの CSS を変えたら FORMAT.md も直す。
収まらない（はみ出す・見出しが1行に入らない）ときは画像を書き出さずに止まる。
"""
import glob, html, json, os, re, sys
import budoux
from playwright.sync_api import sync_playwright

_P = budoux.load_default_japanese_parser()
def bx(t):  # 文節の切れ目だけで改行させる（見出し・全文・補足）
    return '<wbr>'.join(html.escape(x) for x in _P.parse(t))
def esc(t):  # 本文（条文・肢）は文字単位で折る（左右の行幅をそろえるため）
    return html.escape(t)

SLOTS = ['どんなとき', '誰が', '何を', 'いつまでに', '義務か']
MARU = '<svg width="62" height="62" viewBox="0 0 62 62"><circle cx="31" cy="31" r="25" fill="none" stroke="#2F6FB5" stroke-width="8"/></svg>'
BATSU = '<svg width="60" height="60" viewBox="0 0 60 60"><path d="M10 10L50 50M50 10L10 50" stroke="#C8432F" stroke-width="9" stroke-linecap="round"/></svg>'

CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
body{-webkit-font-smoothing:antialiased}
:root{--blue:#2F6FB5;--red:#C8432F;--ink:#1A1A1A;--sub:#5D6B78;--bg:#F7F3EE}
html,body{width:1080px;height:1920px}
body{background:var(--bg);font-family:'Noto Sans CJK JP','Noto Sans JP',sans-serif;color:var(--ink);padding:0 54px 64px;display:flex;flex-direction:column}
.h1{font-size:64px;font-weight:900;text-align:center;line-height:76px;margin-top:40px;letter-spacing:1px}
.h2{font-size:38px;font-weight:900;text-align:center;line-height:52px;white-space:nowrap}
.lab{font-size:28px;font-weight:900;color:var(--sub);margin-top:14px;line-height:38px}
.full{text-wrap:pretty;line-break:strict;background:#fff;border:3px solid #8A8F96;border-radius:20px;padding:16px 24px;font-size:31px;font-weight:700;line-height:1.55}
.full b{color:var(--red);font-weight:900}
.head,.row{display:grid;grid-template-columns:184px 352px 76px 352px}
.head{border:4px solid transparent;margin-top:22px;font-size:40px;font-weight:900;color:var(--sub);line-height:52px;margin-bottom:10px}
.head div{text-align:center}
.rows{flex:1 1 auto;display:flex;flex-direction:column;gap:12px;min-height:0}
.row{flex:1 1 0;align-items:stretch;background:#fff;border:4px solid var(--blue);border-radius:20px}
.row>div{display:flex;flex-direction:column;justify-content:center;min-width:0}
.slot{font-size:34px;font-weight:900;text-align:center;align-items:center;white-space:nowrap;background:#DCE9F7;border-radius:16px 0 0 16px}
.cell{font-size:32px;font-weight:700;line-height:1.38;padding:10px 14px;word-break:normal;line-break:strict}
.mark{background:#EEF2F7;align-items:center}
.ng{border-color:var(--red);background:#FCEBE7} .ng .slot{background:#F7D5CE} .ng .mark{background:#F8DCD6}
.ng .shi{color:var(--red);font-weight:900} .ng .shi .note{color:var(--sub)}
.note{word-break:keep-all;overflow-wrap:anywhere;font-size:25px;font-weight:700;color:var(--sub);margin-top:8px;line-height:1.35}
.hosoku{margin-top:12px;font-size:24px;font-weight:700;color:var(--sub);line-height:1.4}
.concl{margin-top:16px;height:66px;border:5px solid var(--red);border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:31px;font-weight:900;color:var(--red)}
'''

def check(d):
    ng = []
    if [r['waku'] for r in d['rows']] != SLOTS: ng.append('枠名は どんなとき／誰が／何を／いつまでに／義務か の順で5つ')
    if re.search(r'（(判例|先例|実務)）', d['ronten']): ng.append('論点に（判例）などを入れない')
    if '**' not in d['zenbun'] and any(not r['ok'] for r in d['rows']): ng.append('誤りの肢は全文のずれた語句を **…** で囲む')
    wrong = any(not r['ok'] for r in d['rows'])
    if wrong and not d.get('hikkake'): ng.append('誤りの肢は hikkake（ひっかけの型）が要る')
    if not wrong and d.get('hikkake'): ng.append('正しい肢は hikkake を空にする（結論の箱は出さない）')
    return ng

SHRINK_JS = '''const rs=document.querySelector('.rows');
function over(){if(document.documentElement.scrollHeight>1920||rs.scrollHeight>rs.clientHeight+1)return true;
 for(const r of rs.children)for(const c of r.children)if(c.scrollHeight>c.clientHeight+1)return true;return false}
let k=0;while(over()&&k<6){k++;
 document.querySelector('.full').style.fontSize=(31-k)+'px';
 rs.querySelectorAll('.cell').forEach(x=>x.style.fontSize=(32-k)+'px');
 rs.querySelectorAll('.note').forEach(x=>x.style.fontSize=(25-k)+'px');
 rs.querySelectorAll('.slot').forEach(x=>x.style.fontSize=(34-k)+'px');
 rs.style.gap=(12-k)+'px'}
document.body.dataset.shrink=k;'''

def note(r):
    return f'<div class="note">{bx(r["note"])}</div>' if r.get('note') else ''

TATE_CSS = '''
.head,.row{grid-template-columns:72px 408px 76px 408px}
.slot{writing-mode:vertical-rl;text-orientation:upright;letter-spacing:4px;justify-content:center;align-items:center}
.row>.slot{flex-direction:row}
.slot{border-right:4px solid var(--blue)} .ng .slot{border-right-color:var(--red)}
.cell{padding:10px 12px}
'''
# 2026-12-09 正式版は縦書き（ユーザー決定）。旧い横書きの形は --yoko で描ける
TATE = '--yoko' not in sys.argv
COLS = '72,408,76,408' if TATE else '184,352,76,352'

def build(d):
    parts = d['zenbun'].split('**')
    full = ''.join(f'<b>{bx(p)}</b>' if i % 2 else bx(p) for i, p in enumerate(parts))
    rows = ''.join(
        f'<div class="row{"" if r["ok"] else " ng"}"><div class="slot">{html.escape(r["waku"])}</div>'
        f'<div class="cell">{esc(r["joubun"])}</div><div class="mark">{MARU if r["ok"] else BATSU}</div>'
        f'<div class="cell shi">{esc(r["shi"])}{note(r)}</div></div>'
        for r in d['rows'])
    concl = f'<div class="concl">ひっかけの型：{html.escape(d["hikkake"])}</div>' if d.get('hikkake') else ''
    # 法令の変更で問題文・選択肢を変えたときだけ、いちばん下に補足表示を1行（判決日・出題当時の話は書かない）
    concl += f'<div class="hosoku">{bx(d["hosoku"])}</div>' if d.get('hosoku') else ''
    return (f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{CSS}{TATE_CSS if TATE else ""}</style></head><body>'
            f'<div class="h1">{html.escape(d["nendo"])} 第{d["mon"]}問 {html.escape(d["shi"])}</div>'
            f'<div class="h2">{html.escape(d["ronten"])}</div>'
            f'<div class="lab">肢の全文</div><div class="full">{full}</div>'
            f'<div class="head"><div></div><div>{html.escape(d.get("hidari") or "条文の言葉")}</div><div></div><div>肢の言葉</div></div>'
            f'<div class="rows">{rows}</div>{concl}'
            # 論点が長くて1行に入らないときだけ、38pxから1pxずつ縮める（30pxまで）
            '<script>{const e=document.querySelector(".h2");let f=38;while(e.scrollWidth>972&&f>30){f--;e.style.fontSize=f+"px"}}</script>'
            # 言葉が多くて表が下まで収まらないときだけ、全文・本文・補足・枠名を1pxずつ縮める（最大6px）。縮めた量は body の data-shrink
            '<script>{' + SHRINK_JS + '}</script></body></html>')

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    src = args[0]
    out = args[1] if len(args) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
    d = json.load(open(src, encoding='utf-8'))
    ng = check(d)
    if ng: sys.exit('NG: ' + ' / '.join(ng))
    os.makedirs(out, exist_ok=True)
    name = os.path.splitext(os.path.basename(src))[0] + '_note' + ('' if TATE else '_yoko')
    hp = os.path.join(out, name + '.html')
    open(hp, 'w', encoding='utf-8').write(build(d))
    exe = (glob.glob('/opt/pw-browsers/chromium') + sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')))[-1]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe)
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + os.path.abspath(hp))
        pg.evaluate('document.fonts.ready.then(()=>1)')
        res = pg.evaluate(('''()=>{const ng=[];
          const rs=document.querySelector('.rows'); if(document.documentElement.scrollHeight>1920||rs.scrollHeight>rs.clientHeight+1) ng.push('縦に収まらない');
          const h2=document.querySelector('.h2'); if(h2.scrollWidth>972) ng.push('論点が1行に入らない');
          document.querySelectorAll('.row').forEach((r,i)=>{[...r.children].forEach(c=>{if(c.scrollHeight>c.clientHeight+1) ng.push((i+1)+'行目の言葉が枠からはみ出す')})});
          const w=[...document.querySelectorAll('.row')].map(r=>[...r.children].map(c=>Math.round(c.getBoundingClientRect().width)).join(','));
          if(w.some(x=>x!=='COLS')) ng.push('列幅がずれた '+w.join(' '));
          return ng}''').replace('COLS', COLS))
        if res:
            b.close(); sys.exit('NG: ' + ' / '.join(res))
        pg.screenshot(path=os.path.join(out, name + '.png'))
        b.close()
    print('OK', os.path.join(out, name + '.png'))

if __name__ == '__main__':
    main()
