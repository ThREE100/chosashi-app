"""並べ比べ図（Claude版）の Instagram 用 3:4（1080×1440）を描く。note 用（render.py・out_claude/）は変えない。
データは note 用と同じ format/data/<年度>/<年度>-Q<問>-<肢>.json をそのまま読む（中身を書き換えない）。

使い方: python3 render_ig.py <データ.json …> [--out 出力先]
  1肢＝2枚。1枚目＝問い（肢の全文＋〇か×か。ずれた語句は赤くしない）、2枚目＝答え（5つの枠＋ひっかけの型）
形の決まりは image-spec.md（上下72px・左右54pxの内側、本文40px目安）と FORMAT.md の色・書体に合わせる。
収まらないときは文字を1pxずつ縮め、下限を割ったら書き出さずに NG にする。
"""
import glob, html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from playwright.sync_api import sync_playwright

W, H = 1080, 1440
BASE = '''
*{box-sizing:border-box;margin:0;padding:0}
body{-webkit-font-smoothing:antialiased}
:root{--blue:#2F6FB5;--red:#C8432F;--ink:#1A1A1A;--sub:#5D6B78;--bg:#F7F3EE}
html,body{width:1080px;height:1440px;overflow:hidden}
body{background:var(--bg);font-family:'Noto Sans CJK JP','Noto Sans JP',sans-serif;color:var(--ink);padding:72px 54px 72px;display:flex;flex-direction:column}
.h1{font-size:60px;font-weight:900;text-align:center;line-height:72px;letter-spacing:1px}
.h2{font-size:36px;font-weight:900;text-align:center;line-height:50px;white-space:nowrap}
.tag{align-self:center;margin-top:14px;font-size:30px;font-weight:900;color:#fff;background:var(--sub);border-radius:999px;padding:4px 28px;line-height:42px}
.hosoku{margin-top:12px;font-size:28px;font-weight:700;color:var(--sub);line-height:1.4}
'''
TOI = '''
.lab{font-size:32px;font-weight:900;color:var(--sub);line-height:44px;margin-bottom:6px}
.mid{flex:1 1 auto;margin-top:16px;display:flex;flex-direction:column;justify-content:center;min-height:0}
.full{text-wrap:pretty;line-break:strict;background:#fff;border:4px solid #8A8F96;border-radius:24px;padding:26px 32px;font-size:44px;font-weight:700;line-height:1.6}
.q{margin-top:30px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:52px;font-weight:900}
.q svg{display:block}
'''
KOTAE = '''
.head,.row{display:grid;grid-template-columns:72px 408px 76px 408px}
.head{border:4px solid transparent;margin-top:18px;font-size:36px;font-weight:900;color:var(--sub);line-height:46px;margin-bottom:8px}
.head div{text-align:center}
.rows{flex:1 1 auto;display:flex;flex-direction:column;gap:10px;min-height:0}
.row{flex:1 1 0;align-items:stretch;background:#fff;border:4px solid var(--blue);border-radius:20px}
.row>div{display:flex;flex-direction:column;justify-content:center;min-width:0}
.slot{font-size:30px;font-weight:900;writing-mode:vertical-rl;text-orientation:upright;letter-spacing:2px;justify-content:center;align-items:center;flex-direction:row!important;white-space:nowrap;background:#DCE9F7;border-radius:16px 0 0 16px;border-right:4px solid var(--blue)}
.cell{font-size:36px;font-weight:700;line-height:1.32;padding:8px 12px;word-break:normal;line-break:strict}
.mark{background:#EEF2F7;align-items:center}
.ng{border-color:var(--red);background:#FCEBE7} .ng .slot{background:#F7D5CE;border-right-color:var(--red)} .ng .mark{background:#F8DCD6}
.ng .shi{color:var(--red);font-weight:900} .ng .shi .note{color:var(--sub)}
.note{word-break:keep-all;overflow-wrap:anywhere;font-size:28px;font-weight:700;color:var(--sub);margin-top:4px;line-height:1.3}
.concl{margin-top:14px;height:72px;flex:0 0 72px;border:5px solid var(--red);border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:900;color:var(--red)}
/* 文字を8px縮めても表が収まらない肢だけ：見出しまわりを詰める（表の文字はそれ以上小さくしない） */
.compact .h1{font-size:52px;line-height:62px}.compact .h2{font-size:32px;line-height:44px}.compact .tag{margin-top:8px;font-size:26px;line-height:36px}.compact .head{margin-top:8px;font-size:30px;line-height:38px;margin-bottom:4px}.compact .note{font-size:24px!important;line-height:1.25}.compact .concl{margin-top:10px;height:62px;flex-basis:62px;font-size:32px}
.ok{margin-top:14px;height:72px;flex:0 0 72px;border:5px solid var(--blue);border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:900;color:var(--blue)}
'''
MARU = R.MARU.replace('width="62" height="62"', 'width="56" height="56"')
BATSU = R.BATSU.replace('width="60" height="60"', 'width="54" height="54"')
BIGMARU = '<svg width="76" height="76" viewBox="0 0 62 62"><circle cx="31" cy="31" r="24" fill="none" stroke="#2F6FB5" stroke-width="8"/></svg>'
BIGBATSU = '<svg width="74" height="74" viewBox="0 0 60 60"><path d="M10 10L50 50M50 10L10 50" stroke="#C8432F" stroke-width="9" stroke-linecap="round"/></svg>'

H2FIT = '<script>{const e=document.querySelector(".h2");let f=36;while(e.scrollWidth>972&&f>28){f--;e.style.fontSize=f+"px"}}</script>'


def header(d, tag):
    return (f'<div class="h1">{html.escape(d["nendo"])} 第{d["mon"]}問 {html.escape(d["shi"])}</div>'
            f'<div class="h2">{html.escape(d["ronten"])}</div><div class="tag">{tag}</div>')


def toi(d):
    full = R.bx(d['zenbun'].replace('**', ''))   # 問いの面では、ずれた語句を赤くしない（答えが見えてしまうため）
    hs = f'<div class="hosoku">{R.bx(d["hosoku"])}</div>' if d.get('hosoku') else ''
    js = ('<script>{const f=document.querySelector(".full"),m=document.querySelector(".mid");let s=44;'
          'while((document.documentElement.scrollHeight>1440||m.scrollHeight>m.clientHeight+1)&&s>34){s--;f.style.fontSize=s+"px"}'
          'document.body.dataset.fs=s}</script>')
    return (f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{BASE}{TOI}</style></head><body>'
            f'{header(d, "問い")}<div class="mid"><div class="lab">肢の全文</div><div class="full">{full}</div>'
            f'<div class="q">{BIGMARU}<span>か</span>{BIGBATSU}<span>か？</span></div></div>{hs}{H2FIT}{js}</body></html>')


def kotae(d):
    rows = ''.join(
        f'<div class="row{"" if r["ok"] else " ng"}"><div class="slot">{html.escape(r["waku"])}</div>'
        f'<div class="cell">{R.esc(r["joubun"])}</div><div class="mark">{MARU if r["ok"] else BATSU}</div>'
        f'<div class="cell shi">{R.esc(r["shi"])}{R.note(r)}</div></div>' for r in d['rows'])
    if d.get('hikkake'):
        concl = f'<div class="concl">×　ひっかけの型：{html.escape(d["hikkake"])}</div>'
    else:
        concl = '<div class="ok">〇　正しい肢（5つの枠がすべて一致）</div>'
    js = ('<script>{const rs=document.querySelector(".rows");'
          'function over(){if(document.documentElement.scrollHeight>1440||rs.scrollHeight>rs.clientHeight+1)return true;'
          'for(const r of rs.children)for(const c of r.children)if(c.scrollHeight>c.clientHeight+1)return true;return false}'
          'let k=0;while(over()&&k<8){k++;rs.querySelectorAll(".cell").forEach(x=>x.style.fontSize=(36-k)+"px");'
          'rs.querySelectorAll(".note").forEach(x=>x.style.fontSize=(28-Math.ceil(k/2))+"px");'
          'rs.querySelectorAll(".slot").forEach(x=>x.style.fontSize=(30-Math.ceil(k/2))+"px");rs.style.gap=Math.max(6,10-k)+"px"}'
          'if(over()){document.body.classList.add("compact");let j=k;'
          'while(over()&&j<10){j++;rs.querySelectorAll(".cell").forEach(x=>x.style.fontSize=(36-j)+"px")}k=j+1}'
          'document.body.dataset.shrink=k}</script>')
    hidari = html.escape(d.get('hidari') or '条文の言葉')
    return (f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{BASE}{KOTAE}</style></head><body>'
            f'{header(d, "答え")}<div class="head"><div></div><div>{hidari}</div><div></div><div>肢の言葉</div></div>'
            f'<div class="rows">{rows}</div>{concl}{H2FIT}{js}</body></html>')


CHECK = '''()=>{const ng=[];
 if(document.documentElement.scrollHeight>1440) ng.push('縦に収まらない');
 const h2=document.querySelector('.h2'); if(h2.scrollWidth>972) ng.push('論点が1行に入らない');
 const m=document.querySelector('.mid'); if(m&&m.scrollHeight>m.clientHeight+1) ng.push('全文が収まらない');
 const rs=document.querySelector('.rows');
 if(rs){ if(rs.scrollHeight>rs.clientHeight+1) ng.push('表が収まらない');
  document.querySelectorAll('.row').forEach((r,i)=>{[...r.children].forEach(c=>{if(c.scrollHeight>c.clientHeight+1) ng.push((i+1)+'行目がはみ出す')})});
  const w=[...document.querySelectorAll('.row')].map(r=>[...r.children].map(c=>Math.round(c.getBoundingClientRect().width)).join(','));
  if(w.some(x=>x!=='72,408,76,408')) ng.push('列幅がずれた');}
 return ng}'''


def browser(p):
    exe = (glob.glob('/opt/pw-browsers/chromium') + sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')))[-1]
    b = p.chromium.launch(executable_path=exe)
    return b, b.new_page(viewport={'width': W, 'height': H})


def draw(pg, d, out, name):
    """1肢ぶん（問い・答えの2枚）を描く。NGの理由のリストを返す（NGなら書き出さない）"""
    ng, shots, info = [], [], {}
    for suf, page in (('_1toi', toi(d)), ('_2kotae', kotae(d))):
        pg.set_content(page)
        pg.evaluate('document.fonts.ready.then(()=>1)')
        e = pg.evaluate(CHECK)
        if e:
            ng += [suf[2:] + ':' + x for x in e]; continue
        info[suf] = pg.evaluate('[document.body.dataset.fs||"", document.body.dataset.shrink||""]')
        shots.append((suf, pg.screenshot()))
    if not ng:
        os.makedirs(out, exist_ok=True)
        for suf, png in shots:
            open(os.path.join(out, name + suf + '.png'), 'wb').write(png)
    return ng, info


def main():
    args = sys.argv[1:]
    out = args[args.index('--out') + 1] if '--out' in args else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out_claude_ig', 'mihon')
    files = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] != '--out')]
    with sync_playwright() as p:
        b, pg = browser(p)
        bad = 0
        for f in files:
            d = json.load(open(f, encoding='utf-8'))
            name = os.path.splitext(os.path.basename(f))[0]
            ng, info = draw(pg, d, out, name)
            print(('NG ' + name + ' ' + ' / '.join(ng)) if ng else f'OK {name} {info}')
            bad += bool(ng)
        b.close()
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
