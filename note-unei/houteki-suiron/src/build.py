"""条文と肢の並べ比べ図（試作）を作り、機械チェックをする。

使い方：python3 note-unei/houteki-suiron/src/build.py
  1. 条文の言葉が原文（note-articles/laws/）に、肢の言葉がバンクの文に、そのまま入っているか
  2. 枠の判定から出した正誤が、バンクの正誤と一致するか
  3. ずれた枠から出したひっかけの型が、data の trap と一致するか
  を確かめ、NG 0件のときだけ out/ に HTML と PNG（1080×1440、Instagram 3:4）を書き出す。
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import CARDS, SLOTS, TRAP_BY_SLOT

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
OUT = os.path.join(os.path.dirname(__file__), '..', 'out')
TRAP_NAME = {'A': '数字・期間のすり替え', 'B': '主語のすり替え', 'C': 'ないルールを足す',
             'D': '範囲のすり替え', 'E': '似た手続の取り違え'}
RED = {'added', 'changed'}


def norm(s):
    return re.sub(r'\s+', '', s).replace('，', '、').replace(',', '、')


def bank():
    items = json.load(open(os.path.join(ROOT, 'tools/drill/data/items.json'), encoding='utf-8'))['items']
    by = {}
    for it in items:
        for s in it['sources']:
            by[(s['q'], s['label'])] = it
    return by


def check(c, by):
    ng = []
    law = norm(open(os.path.join(ROOT, 'note-articles/laws', c['law']['file']), encoding='utf-8').read())
    it = by[(c['q'], c['label'])]
    st = norm(re.sub(r'^〔[^〕]*〕', '', it['statement']))
    if [r['slot'] for r in c['rows']] != SLOTS:
        ng.append('枠の並びが SLOTS と違う')
    for r in c['rows']:
        if r['law'] and norm(r['law']) not in law:
            ng.append(f"条文の言葉が原文にない：{r['law']}")
        if r['shi'] and norm(r['shi']) not in st:
            ng.append(f"肢の言葉がバンクの文にない：{r['shi']}")
        if r['kind'] == 'added' and r['law']:
            ng.append(f"added なのに条文の言葉がある：{r['slot']}")
    verdict = not any(r['kind'] in RED for r in c['rows'])
    if verdict != it['truth']:
        ng.append(f"枠から出した正誤 {verdict} とバンクの正誤 {it['truth']} が違う")
    traps = {r.get('trap') or TRAP_BY_SLOT.get((r['kind'], None if r['kind'] == 'added' else r['slot']))
             for r in c['rows'] if r['kind'] in RED}
    traps.discard(None)
    want = {c['trap']} if c['trap'] else set()
    if traps != want:
        ng.append(f"ずれた枠から出した型 {traps} と data の型 {want} が違う")
    return ng, verdict


def card_html(c, verdict):
    e = html.escape
    rows = []
    for r in c['rows']:
        red = r['kind'] in RED
        mark = '×' if red else '○'
        law = e(r['law']) if r['law'] else '<span class="none">（期限の定めはない）</span>' if r['slot'] == 'いつまでに' else '<span class="none">（書かれていない）</span>'
        shi = e(r['shi']) if r['shi'] else '<span class="none">（書かれていない）</span>'
        note = f'<div class="note">{e(r["note"])}</div>' if r.get('note') else ''
        rows.append(f'''<div class="row {'ng' if red else 'ok'}">
  <div class="slot">{e(r['slot'])}</div>
  <div class="cell law">{law}</div>
  <div class="mark">{mark}</div>
  <div class="cell shi">{shi}{note}</div>
</div>''')
    reds = [r['slot'] for r in c['rows'] if r['kind'] in RED]
    if verdict:
        concl = '5つの枠がすべて条文と一致　→　この肢は<b class="t">正しい</b>'
    else:
        concl = f'ずれた枠：{"・".join(reds)}<br>ひっかけの型：{TRAP_NAME[c["trap"]]}　→　この肢は<b class="f">誤り</b>'
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>
:root{{--blue:#2f6fb5;--blue-bg:#e8f1fb;--red:#c8432f;--red-bg:#fcebe7;--ink:#26323d;--sub:#5d6b78;--bg:#fbf8f2;--line:#d9d2c4}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1440px;background:var(--bg);font-family:'Noto Sans CJK JP',sans-serif;color:var(--ink);padding:48px 54px 72px;position:relative}}
.h1{{font-size:62px;font-weight:700;text-align:center;line-height:1.15}}
.h2{{font-size:36px;text-align:center;margin-top:16px;color:var(--sub)}}
.h3{{font-size:32px;text-align:center;margin-top:8px;color:var(--sub)}}
.flow{{display:flex;align-items:center;justify-content:center;gap:18px;margin:26px 0 18px;font-size:28px;font-weight:700}}
.flow .box{{white-space:nowrap;padding:10px 22px;border-radius:14px;background:#fff;border:3px solid var(--line)}}
.flow .arr{{color:var(--sub);font-size:28px}}
.head{{display:grid;grid-template-columns:150px 1fr 64px 1fr;gap:0 12px;font-size:26px;font-weight:700;color:var(--sub);padding:0 6px 8px}}
.head div:nth-child(2),.head div:nth-child(4){{text-align:center}}
.row{{display:grid;grid-template-columns:150px 1fr 64px 1fr;gap:0 12px;align-items:center;background:#fff;border-radius:16px;margin-bottom:14px;padding:16px 12px;min-height:118px;border:3px solid var(--blue)}}
.row.ng{{border-color:var(--red);background:var(--red-bg)}}
.slot{{font-size:28px;font-weight:700;text-align:center;line-height:1.3}}
.cell{{font-size:26px;line-height:1.45}}
.mark{{font-size:52px;font-weight:700;text-align:center;color:var(--blue)}}
.ng .mark{{color:var(--red)}}
.ng .shi{{color:var(--red);font-weight:700}}
.none{{color:var(--sub)}}
.note{{font-size:21px;color:var(--sub);font-weight:400;margin-top:6px}}
.concl{{margin-top:16px;background:#fff;border-radius:18px;border:4px solid var(--ink);padding:20px 24px;font-size:32px;line-height:1.5;text-align:center}}
.t{{color:var(--blue)}} .f{{color:var(--red)}}
</style></head><body>
<div class="h1">{e(c['title'])}</div>
<div class="h2">{e(c['topic'])}</div>
<div class="h3">{e(c['src'])}</div>
<div class="flow"><span class="box">条文を枠に分ける</span><span class="arr">→</span><span class="box">肢を同じ枠に入れる</span><span class="arr">→</span><span class="box">ずれた枠を探す</span></div>
<div class="head"><div></div><div>条文の言葉</div><div></div><div>肢の言葉</div></div>
{''.join(rows)}
<div class="concl">{concl}</div>
</body></html>'''


def main():
    by = bank()
    os.makedirs(OUT, exist_ok=True)
    allng = []
    pages = []
    for c in CARDS:
        ng, verdict = check(c, by)
        allng += [f"{c['key']}: {m}" for m in ng]
        pages.append((c, verdict))
    for m in allng:
        print('NG', m)
    print(f'NG {len(allng)}件')
    if allng:
        sys.exit(1)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        import glob
        exe = sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))
        b = p.chromium.launch(executable_path=exe[-1]) if exe else p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1440})
        for c, v in pages:
            fn = os.path.join(OUT, f"slot_{c['key']}")
            open(fn + '.html', 'w', encoding='utf-8').write(card_html(c, v))
            pg.goto('file://' + os.path.abspath(fn + '.html'))
            over = pg.evaluate('document.body.scrollHeight')
            if over > 1440:
                print('NG はみ出し', c['key'], over); sys.exit(1)
            pg.screenshot(path=fn + '.png')
            print('書き出し', fn + '.png')
        b.close()


if __name__ == '__main__':
    main()
