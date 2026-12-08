"""年度別の並べ比べ図（択一式の全肢、1肢1枚）の画像生成プロンプトを作る。

使い方：python3 note-unei/houteki-suiron/src/gen_nendo.py R08
  1. データ（src/nendo/<年度>_*.py の CARDS）を機械チェックする（NG が1件でもあれば書き出さない）。
     - その年度の第1問〜第20問のア〜オが、もれなく1枚ずつあるか
     - 枠が5つ、決まった順か
     - 条文の言葉（src='law'）が note-articles/laws/ の原文に、肢の言葉が問題文に、そのまま入っているか
     - 枠の判定から出した正誤が、正解と一致するか
         令和8年度：問題の組合せ × 記事の正解番号（note-articles/r8-mondai/src/lib.py。暫定）
         それ以外の年度：一問一答バンク（tools/drill/data/items.json）の正誤
     - 赤の枠に型が付いているか、カードの型が赤の枠の型に入っているか、場面外（outside）に注記があるか
     - 見出しの文字数、HTMLで描いたときに 1080×1440 に収まるか（Playwright がある場合）
  2. prompts/<年度>/ に、1肢1ファイル（note用 1080×1920 と Instagram用 1080×1440）と一覧 README.md を書き出す。
     見本として、HTMLで描いた配置図を out/<年度>/ に書き出す（ChatGPTに一緒に渡すと配置が安定する）。
生成物は手で直さない（データを直して作り直す）。
"""
import glob, html, importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'nendo'))
from common import SLOTS, KINDS, RED, SRC_RULE
from gen_prompts import frame, SIZES, q, BLUE, RED_C
from build import TRAP_NAME, norm

ROOT = os.path.abspath(os.path.join(HERE, '../../..'))
LAWS = os.path.join(ROOT, 'note-articles/laws')
LET = 'アイウエオ'
TITLE_MAX, TOPIC_MAX = 18, 27   # 1行目は 990px に 36px 以上、2行目は 990px に 36px 以上で収まる文字数


def year_label(y):
    era = {'R': '令和', 'H': '平成'}[y[0]]
    n = int(y[1:])
    return f'{era}{"元" if (y[0] == "R" and n == 1) else n}年度'


def load_cards(y):
    cards = []
    for fn in sorted(glob.glob(os.path.join(HERE, 'nendo', f'{y}_*.py'))):
        m = importlib.import_module(os.path.basename(fn)[:-3])
        cards += m.CARDS
    return cards


def load_questions(y):
    """{問番号: {'ア': 肢の文, ...}} と、{(問番号, 肢): 正誤}"""
    p = os.path.join(ROOT, 'exam-data', y, f'takuitsu_{y}_questions.json')
    texts, truth = {}, {}
    if os.path.exists(p):
        ex = json.load(open(p, encoding='utf-8'))
        for qq in ex['questions']:
            texts[qq['questionNo']] = {a['label']: a['text'] for a in qq['alts']}
        if y == 'R08':
            sys.path.insert(0, os.path.join(ROOT, 'note-articles/r8-mondai/src'))
            import lib
            for qq in ex['questions']:
                n = qq['questionNo']
                combo = {c['no']: c['text'] for c in qq['combos']}[lib.ANSWER[n]]
                for l in LET:
                    truth[(n, l)] = (l in combo) != (n in lib.WRONG_Q)
    else:
        items = json.load(open(os.path.join(ROOT, 'tools/drill/data/items.json'), encoding='utf-8'))['items']
        for it in items:
            for s in it['sources']:
                if s['q'].startswith(y + '-Q'):
                    n = int(s['q'].split('Q')[1])
                    texts.setdefault(n, {})[s['label']] = re.sub(r'^〔[^〕]*〕', '', it['statement'])
                    truth[(n, s['label'])] = it['truth']
    return texts, truth


_law_cache = {}
def law_text(fn):
    if fn not in _law_cache:
        _law_cache[fn] = norm(open(os.path.join(LAWS, fn), encoding='utf-8').read())
    return _law_cache[fn]


def key(c):
    return f"{c['q']}-{c['label']}"


def verdict(c):
    return not any(r['kind'] in RED for r in c['rows'])


def basis(c):
    srcs = {r['src'] for r in c['rows'] if r['law']}
    rule = sorted(srcs & SRC_RULE)
    if not rule:
        return '条文'
    if 'law' in srcs:
        return '条文・' + '・'.join(rule)
    return '・'.join(rule)


def col_label(c):
    b = basis(c)
    return '条文の言葉' if b == '条文' else f'{b}の考え方'


def check(y, cards, texts, truth):
    ng = []
    seen = {}
    for c in cards:
        k = key(c)
        if k in seen:
            ng.append(f'{k}: 2枚ある')
        seen[k] = c
        n = int(c['q'][1:])
        if [r['slot'] for r in c['rows']] != SLOTS:
            ng.append(f'{k}: 枠の並びが違う')
        law = ''.join(law_text(f) for f in c['files'])
        raw = texts.get(n, {}).get(c['label'], '')
        for a, b in c.get('kai', []):
            if a not in raw:
                ng.append(f'{k}: 置き換える言葉「{a}」が問題文にない')
            raw = raw.replace(a, b)
        if c.get('kai') and not c.get('hosoku'):
            ng.append(f'{k}: 問題文を置き換えたのに補足表示がない')
        if c.get('hosoku'):
            if not c['hosoku'].startswith('※法令の変更'):
                ng.append(f'{k}: 補足表示は「※法令の変更…」の形にする')
            if re.search(r'(昭和|平成|令和|大正)\d+年\d+月\d+日|出題当時', c['hosoku']):
                ng.append(f'{k}: 補足表示に判決日・出題当時の話を書かない')
        shi = norm(raw)
        if not shi:
            ng.append(f'{k}: 問題文が見つからない')
        if len(c['title']) > TITLE_MAX:
            ng.append(f"{k}: タイトルが長い（{len(c['title'])}字）")
        if len(c['topic']) > TOPIC_MAX:
            ng.append(f"{k}: 2行目が長い（{len(c['topic'])}字）")
        for r in c['rows']:
            if r['kind'] not in KINDS:
                ng.append(f"{k} {r['slot']}: 判定 {r['kind']} が不明")
            if r['law'] and r['src'] == 'law' and norm(r['law']) not in law:
                ng.append(f"{k} {r['slot']}: 条文の言葉が原文にない：{r['law']}")
            if r['src'] not in SRC_RULE | {'law'}:
                ng.append(f"{k} {r['slot']}: src {r['src']} が不明")
            if r['src'] in SRC_RULE and not r['law']:
                ng.append(f"{k} {r['slot']}: {r['src']} なのに言葉がない")
            if r['shi'] and norm(r['shi']) not in shi:
                ng.append(f"{k} {r['slot']}: 肢の言葉が問題文にない：{r['shi']}")
            if r['kind'] in RED and r['trap'] not in TRAP_NAME:
                ng.append(f"{k} {r['slot']}: 赤の枠に型がない")
            if r['kind'] not in RED and r['trap']:
                ng.append(f"{k} {r['slot']}: 青の枠に型が付いている")
            if r['kind'] in ('outside', 'subset') and not r['note']:
                ng.append(f"{k} {r['slot']}: {r['kind']} には注記が要る")
            if r['kind'] in RED and not r['shi']:
                ng.append(f"{k} {r['slot']}: 赤の枠に肢の言葉がない")
            if r['kind'] == 'added' and r['law'] and r['slot'] == 'いつまでに':
                ng.append(f"{k} {r['slot']}: added なのに条文の言葉がある")
        v = verdict(c)
        if (n, c['label']) not in truth:
            ng.append(f'{k}: 正解が見つからない')
        elif v != truth[(n, c['label'])]:
            ng.append(f'{k}: 枠から出した正誤 {v} と正解 {truth[(n, c["label"])]} が違う')
        traps = {r['trap'] for r in c['rows'] if r['kind'] in RED}
        if v and c['trap']:
            ng.append(f'{k}: 正しい肢に型が付いている')
        if not v and c['trap'] not in traps:
            ng.append(f'{k}: カードの型 {c["trap"]} が赤の枠の型 {traps} にない')
    for n in sorted(texts):
        for l in LET:
            if l in texts[n] and f'Q{n:02d}-{l}' not in seen:
                ng.append(f'Q{n:02d}-{l}: カードがない')
    return ng


# ---------- 表示用 ----------
def law_cell(r):
    if r['law']:
        return r['law']
    return r['lph'] or ('（期限の定めはない）' if r['slot'] == 'いつまでに' else '（定めはない）')


def shi_cell(r):
    return r['shi'] or '（書かれていない）'


def conclusion(c):
    b = basis(c)
    reds = [r for r in c['rows'] if r['kind'] in RED]
    if not reds:
        outs = [r['slot'] for r in c['rows'] if r['kind'] == 'outside']
        if outs:
            return [f'場面が{b}に当たらない枠：' + '・'.join(outs), 'この肢は正しい']
        return [f'5つの枠がすべて{b}と一致', 'この肢は正しい']
    names = []
    for r in reds:
        nm = TRAP_NAME[r['trap']]
        if nm not in names:
            names.append(nm)
    return ['ずれた枠：' + '・'.join(r['slot'] for r in reds), 'ひっかけの型：' + '・'.join(names), 'この肢は誤り']


def src_label(y, c):
    return f"{year_label(y)} 第{int(c['q'][1:])}問 {c['label']}"


def prompt_body(y, c):
    b = basis(c)
    rows = []
    for r in c['rows']:
        red = r['kind'] in RED
        mk = '×' if red else '○'
        col = (f'red ({RED_C}) outline and pale red fill, the 肢 text in bold red' if red
               else f'blue ({BLUE}) outline and white fill')
        tag = (f'\n    small grey tag under the left text: {q(r["src"])}' if (r['law'] and r['src'] in SRC_RULE) else '')
        note = f'\n    small grey note under the 肢 text: {q(r["note"])}' if r.get('note') else ''
        rows.append(f'''  Row {q(r['slot'])}: {col}.
    left cell ({col_label(c)}): {q(law_cell(r))}{tag}
    centre mark: a large {q(mk)} in {'red' if red else 'blue'}
    right cell (肢の言葉): {q(shi_cell(r))}{note}''')
    concl = [q(x) for x in conclusion(c)]
    concl[-1] += ' (the word 誤り in red)' if not verdict(c) else ' (the word 正しい in blue)'
    first_chip = f'{b}を枠に分ける'
    hos = (f'Directly under the conclusion box, one small grey footnote line (about 22 px), left-aligned: {q(c["hosoku"])}\n'
           if c.get('hosoku') else '')
    return f'''Title line 1: {q(c['title'])}
Title line 2: {q(c['topic'])}
Subtitle: {q(src_label(y, c))}

LAYOUT: directly under the header, a row of three small rounded chips joined by arrows (→), reading left to right:
{q(first_chip)} → {q('肢を同じ枠に入れる')} → {q('ずれた枠を探す')}. Each chip text stays on ONE line.

Then a comparison table of exactly 5 horizontal rows (one rounded card per row, equal gaps). Above the table, two
small grey column labels: {q(col_label(c))} over the left cells and {q('肢の言葉')} over the right cells.
Each row has 4 parts from left to right: the frame name in bold (about 150 px wide), the {col_label(c)} text (left cell),
a large mark ○ or × in the middle, and the 肢 text (right cell). Text in the cells is about 26 px (note version
may be 30 px); the frame name about 28 px bold. A long cell text wraps inside its cell; never shrink it below 22 px.
{chr(10).join(rows)}

At the bottom, one conclusion box with a thick dark outline, centred text in {len(concl)} lines:
{chr(10).join('  ' + x for x in concl)}
{hos}
No people or characters. Small flat icons are allowed only in the empty corners (a law book next to {col_label(c)},
a question sheet next to 肢の言葉) and must not contain any letters.'''


def final_extra(c):
    reds = [r['slot'] for r in c['rows'] if r['kind'] in RED]
    which = ('only the ' + '・'.join(reds) + ' row' + ('s are' if len(reds) > 1 else ' is') + ' red') if reds else 'no row is red (all five are blue)'
    return f'Confirm the table has exactly 5 rows in the given order and {which}.'


def card_html(y, c):
    e = html.escape
    rows = []
    for r in c['rows']:
        red = r['kind'] in RED
        tag = f'<div class="tag">{e(r["src"])}</div>' if (r['law'] and r['src'] in SRC_RULE) else ''
        lawc = e(law_cell(r)) if r['law'] else f'<span class="none">{e(law_cell(r))}</span>'
        shic = e(shi_cell(r)) if r['shi'] else f'<span class="none">{e(shi_cell(r))}</span>'
        note = f'<div class="note">{e(r["note"])}</div>' if r.get('note') else ''
        rows.append(f'''<div class="row {'ng' if red else 'ok'}"><div class="slot">{e(r['slot'])}</div>
<div class="cell law">{lawc}{tag}</div><div class="mark">{'×' if red else '○'}</div>
<div class="cell shi">{shic}{note}</div></div>''')
    cl = conclusion(c)
    last = cl[-1].replace('誤り', '<b class="f">誤り</b>').replace('正しい', '<b class="t">正しい</b>')
    concl = '<br>'.join([e(x) for x in cl[:-1]] + [last])
    b = basis(c)
    hos = f'<div class="hosoku">{e(c["hosoku"])}</div>' if c.get('hosoku') else ''
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>
:root{{--blue:#2f6fb5;--red:#c8432f;--red-bg:#fcebe7;--ink:#1a1a1a;--sub:#5d6b78;--bg:#f7f3ee;--line:#d9d2c4}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;min-height:1440px;background:var(--bg);font-family:'Noto Sans CJK JP',sans-serif;color:var(--ink);padding:48px 54px 72px}}
.h1{{font-size:62px;font-weight:900;text-align:center;line-height:1.1;white-space:nowrap;width:max-content;max-width:none;margin:0 auto}}
.h2{{font-size:45px;font-weight:900;text-align:center;margin-top:8px;white-space:nowrap;width:max-content;margin-left:auto;margin-right:auto}}
.h3{{font-size:35px;font-weight:900;text-align:center;margin-top:6px}}
.flow{{display:flex;align-items:center;justify-content:center;gap:16px;margin:22px 0 14px;font-size:26px;font-weight:700}}
.flow .box{{white-space:nowrap;padding:8px 20px;border-radius:14px;background:#fff;border:3px solid var(--line)}}
.head{{display:grid;grid-template-columns:150px 1fr 60px 1fr;gap:0 12px;font-size:24px;font-weight:700;color:var(--sub);padding:0 6px 6px}}
.head div:nth-child(2),.head div:nth-child(4){{text-align:center}}
.row{{display:grid;grid-template-columns:150px 1fr 60px 1fr;gap:0 12px;align-items:center;background:#fff;border-radius:16px;margin-bottom:12px;padding:12px;border:3px solid var(--blue)}}
.row.ng{{border-color:var(--red);background:var(--red-bg)}}
.slot{{font-size:28px;font-weight:700;text-align:center}}
.cell{{font-size:24px;line-height:1.4}}
.mark{{font-size:50px;font-weight:700;text-align:center;color:var(--blue)}}
.ng .mark{{color:var(--red)}} .ng .shi{{color:var(--red);font-weight:700}}
.none{{color:var(--sub)}} .tag{{display:inline-block;margin-top:4px;font-size:19px;color:var(--sub);border:2px solid var(--line);border-radius:10px;padding:0 8px}}
.note{{font-size:20px;color:var(--sub);font-weight:400;margin-top:4px}}
.concl{{margin-top:12px;background:#fff;border-radius:18px;border:4px solid var(--ink);padding:16px 20px;font-size:30px;line-height:1.45;text-align:center}}
.t{{color:var(--blue)}} .f{{color:var(--red)}}
.hosoku{{margin-top:10px;font-size:22px;color:var(--sub)}}
</style></head><body>
<div class="h1">{e(c['title'])}</div><div class="h2">{e(c['topic'])}</div><div class="h3">{e(src_label(y, c))}</div>
<div class="flow"><span class="box">{e(b)}を枠に分ける</span>→<span class="box">肢を同じ枠に入れる</span>→<span class="box">ずれた枠を探す</span></div>
<div class="head"><div></div><div>{e(col_label(c))}</div><div></div><div>肢の言葉</div></div>
{''.join(rows)}
<div class="concl">{concl}</div>{hos}
<script>for(const [s,m] of [['.h1',62],['.h2',45]]){{const e=document.querySelector(s);let f=m;while(e.scrollWidth>990&&f>36){{f--;e.style.fontSize=f+'px';}}}}</script>
</body></html>'''


def fname(y, c):
    return f"{y}-{c['q']}-{c['label']}"


def doc(y, c):
    b = basis(c)
    rule = sorted({r['src'] for r in c['rows'] if r['law'] and r['src'] in SRC_RULE})
    note = ''
    if rule:
        note = (f'\n\n※「{"・".join(rule)}」の札が付いた枠は、法令データベースに原文がない扱いで、記事'
                f'（`note-articles/{y.lower().replace("r0", "r")}-mondai/`）の解説の結論を短く書いたものです（原文は未確認）。')
    if c.get('hosoku'):
        note += f'\n\n補足表示（図の下に置く）：{c["hosoku"]}'
    out = [f'# 並べ比べ図　{src_label(y, c)}', '',
           f'{b}と肢を「どんなとき／誰が／何を／いつまでに／義務か」の5つの枠に並べ、ずれた枠を赤で示す。'
           f'正誤は枠の判定から機械で出し、正解と一致することを確かめた（`src/gen_nendo.py`）。'
           f'レイアウトの見本として `out/{y}/{fname(y, c)}.png`（HTMLで描いたもの）をChatGPTに一緒に渡すと、配置が安定する。'
           + note, '']
    body = prompt_body(y, c)
    for size in ('note', 'ig'):
        out += [f'## {SIZES[size][0]}（{"1080×1920" if size == "note" else "1080×1440"}）', '', '```',
                frame(size, body, final_extra(c)), '```', '']
    return '\n'.join(out)


def index(y, cards):
    L = [f'# 並べ比べ図のプロンプト一覧　{year_label(y)}（択一式）', '',
         '1肢1ファイル。`python3 note-unei/houteki-suiron/src/gen_nendo.py ' + y + '` で作り直す（手で直さない）。'
         'データは `src/nendo/' + y + '_*.py`。', '',
         '| 問 | 肢 | 正誤 | ずれた枠（型） | 根拠 | ファイル |', '|---|---|---|---|---|---|']
    for c in cards:
        reds = [r for r in c['rows'] if r['kind'] in RED]
        z = '、'.join(f"{r['slot']}（{r['trap']}）" for r in reds) or '－'
        L.append(f"| {int(c['q'][1:])} | {c['label']} | {'正しい' if verdict(c) else '誤り'} | {z} | {basis(c)} | "
                 f"[{fname(y, c)}.md]({fname(y, c)}.md) |")
    return '\n'.join(L) + '\n'


def render(y, cards):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print('Playwright がないので、はみ出しの確認と見本の書き出しを省いた')
        return []
    ng = []
    outd = os.path.join(HERE, '..', 'out', y)
    os.makedirs(outd, exist_ok=True)
    with sync_playwright() as p:
        exe = sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))
        b = p.chromium.launch(executable_path=exe[-1]) if exe else p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1440})
        for c in cards:
            fn = os.path.join(outd, fname(y, c))
            open(fn + '.html', 'w', encoding='utf-8').write(card_html(y, c))
            pg.goto('file://' + os.path.abspath(fn + '.html'))
            h = pg.evaluate('document.body.scrollHeight')
            w = pg.evaluate('Math.max(...[...document.querySelectorAll(".h1,.h2")].map(e=>e.scrollWidth))')
            if h > 1440:
                ng.append(f'{key(c)}: 1080×1440 からはみ出す（高さ {h}px）')
            if w > 990:
                ng.append(f'{key(c)}: 見出しが 990px を超える（{w}px。生成時は文字を縮めて1行に収める指示あり）')
            pg.screenshot(path=fn + '.png', full_page=False)
        b.close()
    return ng


def main():
    y = sys.argv[1] if len(sys.argv) > 1 else 'R08'
    cards = load_cards(y)
    texts, truth = load_questions(y)
    ng = check(y, cards, texts, truth)
    if not ng:
        warn = render(y, cards)
        ng += [w for w in warn if 'はみ出す' in w]
        for w in warn:
            if 'はみ出す' not in w:
                print('注意', w)
    for m in ng:
        print('NG', m)
    print(f'{y}: {len(cards)}枚　NG {len(ng)}件')
    if ng:
        sys.exit(1)
    od = os.path.join(HERE, '..', 'prompts', y)
    os.makedirs(od, exist_ok=True)
    for c in cards:
        t = doc(y, c)
        for bad in ('決定木', 'ツリー', '判定木'):
            if bad in t:
                print('NG 禁止語', key(c), bad); sys.exit(1)
        if re.search(r'「図\d', t):
            print('NG 図番', key(c)); sys.exit(1)
        open(os.path.join(od, fname(y, c) + '.md'), 'w', encoding='utf-8').write(t)
    open(os.path.join(od, 'README.md'), 'w', encoding='utf-8').write(index(y, cards))
    print(f'書き出し prompts/{y}/ に {len(cards)} ファイル＋README.md')


if __name__ == '__main__':
    main()
