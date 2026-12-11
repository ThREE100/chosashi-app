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
TITLE_MAX, TOPIC_MAX = 18, 27   # title はデータに残すが、2026-12-08 から画像には出さない

# 2026-12-08 ユーザー指示：見出しは2行（1行目＝年度と問・肢、2行目＝論点）。上の流れ図・大きなタイトル・左列の札・
# 全部一致のときの結論の箱は出さない。5つの枠の縦の長さは均等（収まらない枠だけ伸ばす）。
# まず令和8年度 第1問 アだけで試し（--only R08-Q01-ア）、形が固まってからほかの肢・年度を作り直す。
HEADER2 = '''HEADER LOCK (critical): the header is a fixed block of exactly TWO centred lines at the top, measured on a 1080 px wide canvas (the pixel values are the same for every canvas height), in a heavy rounded Japanese gothic (Noto Sans JP Black / ExtraBold style), near-black (#1A1A1A) on the plain cream background (#F7F3EE). Do not draw a band, frame or box behind the header, and do not draw any other title.
  Line 1 = the Subtitle (the year, question number and 肢 only, e.g. 令和8年度 第1問 ア; never write 午後の部 or 午前の部): font size 35 px, vertical centre at y = 70 px.
  Line 2 = the Topic line: font size 45 px, one line only (never wrap it); if the text would be wider than 990 px, reduce the font size until it fits (not below 36 px); vertical centre at y = 126 px.
  The line pitch is 56 px; the two lines are tightly stacked with no empty gap. The header block runs from y = 52 px to y = 150 px, and the column labels of the table start at y = 170 px. There is NO empty band above line 1 and NO empty band under line 2. Do not enlarge any header line to fill space.'''
FINAL2 = ('Confirm the header is the fixed block described in HEADER LOCK (two centred lines: line 1 = the year, question and 肢 '
          'at 35 px, y = 70 px; line 2 = the topic at 45 px, y = 126 px; no other title, no 午後の部 or 午前の部, no row of chips or arrows '
          'under the header).')


def topic_text(c):
    """2行目。法令データベースに原文がない札（（判例）など）は列見出しで分かるので外す。"""
    return re.sub(r'（(判例|先例|実務)）', '', c['topic'])   # 1行目は 990px に 36px 以上、2行目は 990px に 36px 以上で収まる文字数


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


# 年度別の解説記事（note-articles）の今の問題文が、一問一答バンクの文と違う肢（改題の経緯でずれたもの）。
# 並べ比べ図・note記事は記事の問題文に合わせる（2026-12-11 ユーザー承認）。バンクは変えない。
# (年度, 問, 肢): (記事の肢の文, 記事での正誤)
KIJI_OVERRIDE = {
    ('H18', 6, 'オ'): ('甲登記所の管轄区域内にある主である建物と附属建物から成る１個の建物のうち主である建物のみを乙登記所の管轄区域内にえい行移転した場合の当該１個の建物の管轄登記所は、甲登記所である。', True),
    ('H17', 20, 'ウ'): ('調査士は、日本土地家屋調査士会連合会の定める様式により事件簿を調製し、その閉鎖後５年間保存しなければならない。', False),
    # H21第20問：記事は判定日を令和8年4月1日に移した改題（2026-12-11 ユーザー承認）
    ('H21', 20, 'イ'): ('令和4年4月1日に懲戒処分により司法書士の業務を禁止されたBは、令和8年4月1日現在、土地家屋調査士となる資格を有しない。', False),
    ('H21', 20, 'ウ'): ('令和5年5月1日に破産手続開始の決定を受けたCは、令和7年12月1日に復権の決定が確定しても、令和8年4月1日現在、土地家屋調査士となる資格を有しない。', False),
    ('H21', 20, 'エ'): ('令和6年10月1日に懲戒処分により公認会計士の登録を抹消されたDは、令和8年4月1日現在、土地家屋調査士となる資格を有しない。', False),
    ('H21', 20, 'オ'): ('X県の職員として令和7年4月1日に減給6か月の懲戒処分を受け、同年12月1日付けで同県を退職したEは、令和8年4月1日現在、土地家屋調査士となる資格を有しない。', False),
    # 全文に混ざった図の文字・参考条文を外す（2026-12-11 監査、ユーザー承認）
    ('R01', 5, 'オ'): ('耕作の方法によらずに竹木が生育する土地の地目は、原野である。', False),
    ('R05', 6, 'オ'): ('地図に表示された土地の区画に誤りがあることによる地図の訂正の申出をする場合において、当該申出の際に添付する地積測量図に記録された地積と当該土地の登記記録上の地積との差が公差の範囲内であっても、当該申出は、地積に関する更正の登記の申請と併せてしなければならない。', False),
}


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
    for (yy, n, l), (t, v) in KIJI_OVERRIDE.items():
        if yy == y:
            texts.setdefault(n, {})[l] = t
            truth[(n, l)] = v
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
            if a not in raw and b not in raw:   # バンク側がすでに置き換え済み（2026-12-09 H28第1問ウ・エ）なら、そのままでよい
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


SUFFIX = ''
CONCL_MODE = 'A'   # 誤りの肢の結論の箱。A＝ひっかけの型だけ1行（2026-12-08採用）、B＝ずれた枠・型・「この肢は誤り」の3行（比較用、--concl B）


def conclusion(c):
    """結論の箱の行。正しい肢は出さない（[]）。誤りの肢は、表から読めない「ひっかけの型」だけを1行で出す
    （2026-12-08、ユーザーがA版を採用。ずれた枠と「誤り」は赤の行と×で分かる）。"""
    reds = [r for r in c['rows'] if r['kind'] in RED]
    if not reds:
        return []
    names = []
    for r in reds:
        nm = TRAP_NAME[r['trap']]
        if nm not in names:
            names.append(nm)
    if CONCL_MODE == 'B':
        return ['ずれた枠：' + '・'.join(r['slot'] for r in reds), 'ひっかけの型：' + '・'.join(names), 'この肢は誤り']
    return ['ひっかけの型：' + '・'.join(names)]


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
        note = f'\n    small grey note under the 肢 text: {q(r["note"])}' if r.get('note') else ''
        rows.append(f'''  Row {q(r['slot'])}: {col}.
    left cell ({col_label(c)}): {q(law_cell(r))}
    centre mark: a large {q(mk)} in {'red' if red else 'blue'}
    right cell (肢の言葉): {q(shi_cell(r))}{note}''')
    hos = (f'\n\nDirectly under the table (or the conclusion box), one small grey footnote line (about 22 px), left-aligned: {q(c["hosoku"])}'
           if c.get('hosoku') else '')
    cl = conclusion(c)
    if cl:
        bottom = (f'''

At the bottom, one conclusion box with a thick red ({RED_C}) outline, centred text in {len(cl)} line{'s' if len(cl) > 1 else ''}:
{chr(10).join('  ' + q(x) + (' (the word 誤り in red)' if x.endswith('誤り') else '') for x in cl)}
The rows end just above this box.''')
        fill = 'down to the conclusion box'
    else:
        bottom = '''

There is NO conclusion box and no sentence under the table: the table itself shows the answer.'''
        fill = 'down to the bottom margin'
    return f'''Subtitle (header line 1): {q(src_label(y, c))}
Topic (header line 2): {q(topic_text(c))}

LAYOUT: directly under the header (no chips, no arrows, no flow diagram, no question title), a comparison table of exactly
5 horizontal rows (one rounded card per row, equal gaps of about 12 px). Above the table, two small grey column labels:
{q(col_label(c))} over the left cells and {q('肢の言葉')} over the right cells. Do not put any tag, badge or label such as
判例・先例・実務 inside the cells; the column label is the only place that says where the left text comes from.
ROW HEIGHT (critical): the 5 rows all have the SAME height and together fill the space {fill}. Only if a row's text
does not fit at that height, make that one row taller just enough to keep all its text inside the card, and keep the
other rows equal to each other.
Each row has 4 parts from left to right: the frame name in bold (about 150 px wide), the {col_label(c)} text (left cell),
a large mark ○ or × in the middle, and the 肢 text (right cell). Text in the cells is about 26 px (note version
may be 30 px); the frame name about 28 px bold. A long cell text wraps inside its cell; never shrink it below 22 px.
Centre the text of each cell vertically in its row.
{chr(10).join(rows)}{bottom}{hos}

No people or characters. Small flat icons are allowed only next to the two column labels (a law book next to {col_label(c)},
a question sheet next to 肢の言葉) and must not contain any letters.'''


def final_extra(c):
    reds = [r['slot'] for r in c['rows'] if r['kind'] in RED]
    which = ('only the ' + '・'.join(reds) + ' row' + ('s are' if len(reds) > 1 else ' is') + ' red') if reds else 'no row is red (all five are blue)'
    box = ('the only text under the table is the one conclusion box' if conclusion(c)
           else 'there is no conclusion box or sentence under the table')
    return f'Confirm the table has exactly 5 rows of equal height in the given order, {which}, no 判例・先例・実務 tag inside any cell, and {box}.'


def card_html(y, c, height=1440):
    e = html.escape
    rows = []
    for r in c['rows']:
        red = r['kind'] in RED
        lawc = e(law_cell(r)) if r['law'] else f'<span class="none">{e(law_cell(r))}</span>'
        shic = e(shi_cell(r)) if r['shi'] else f'<span class="none">{e(shi_cell(r))}</span>'
        note = f'<div class="note">{e(r["note"])}</div>' if r.get('note') else ''
        rows.append(f'''<div class="row {'ng' if red else 'ok'}"><div class="slot">{e(r['slot'])}</div>
<div class="cell law">{lawc}</div><div class="mark">{'×' if red else '○'}</div>
<div class="cell shi">{shic}{note}</div></div>''')
    cl = conclusion(c)
    hos = f'<div class="hosoku">{e(c["hosoku"])}</div>' if c.get('hosoku') else ''
    concl = (f'<div class="concl">{"<br>".join(e(x).replace("誤り", '<b class="f">誤り</b>') for x in cl)}</div>'
             if cl else '')
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>
:root{{--blue:#2f6fb5;--red:#c8432f;--red-bg:#fcebe7;--ink:#1a1a1a;--sub:#5d6b78;--bg:#f7f3ee;--line:#d9d2c4}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{height:{height}px}}
body{{width:1080px;background:var(--bg);font-family:'Noto Sans CJK JP',sans-serif;color:var(--ink);padding:52px 54px 72px;display:flex;flex-direction:column}}
.h3{{font-size:35px;font-weight:900;text-align:center;line-height:1.1}}
.h2{{font-size:45px;font-weight:900;text-align:center;margin-top:12px;line-height:1.1;white-space:nowrap;width:max-content;margin-left:auto;margin-right:auto}}
.head{{display:grid;grid-template-columns:150px 1fr 60px 1fr;gap:0 12px;font-size:24px;font-weight:700;color:var(--sub);padding:20px 6px 6px}}
.head div:nth-child(2),.head div:nth-child(4){{text-align:center}}
.rows{{flex:1 1 auto;display:flex;flex-direction:column;gap:12px;min-height:0}}
.row{{flex:1 1 0;display:grid;grid-template-columns:150px 1fr 60px 1fr;gap:0 12px;align-items:center;background:#fff;border-radius:16px;padding:12px;border:3px solid var(--blue)}}
.row.ng{{border-color:var(--red);background:var(--red-bg)}}
.slot{{font-size:28px;font-weight:700;text-align:center}}
.cell{{font-size:24px;line-height:1.4}}
.mark{{font-size:50px;font-weight:700;text-align:center;color:var(--blue)}}
.ng .mark{{color:var(--red)}} .ng .shi{{color:var(--red);font-weight:700}}
.none{{color:var(--sub)}}
.note{{font-size:20px;color:var(--sub);font-weight:400;margin-top:4px}}
.f{{color:var(--red)}}
.hosoku{{margin-top:10px;font-size:22px;color:var(--sub)}}
.concl{{margin-top:14px;background:#fff;border-radius:18px;border:4px solid var(--red);padding:14px 20px;font-size:30px;line-height:1.45;text-align:center;font-weight:700}}
</style></head><body>
<div class="h3">{e(src_label(y, c))}</div><div class="h2">{e(topic_text(c))}</div>
<div class="head"><div></div><div>{e(col_label(c))}</div><div></div><div>肢の言葉</div></div>
<div class="rows">{''.join(rows)}</div>
{concl}{hos}
<script>{{const e=document.querySelector('.h2');let f=45;while(e.scrollWidth>990&&f>36){{f--;e.style.fontSize=f+'px';}}}}</script>
</body></html>'''


# 2026-12-09 ユーザー指示：Claude版（src/gen_claude.py で描く画像）を第一優先にするため、各ファイルと一覧の先頭に置く
MK_S, MK_E = '<!-- claude-ban:start -->', '<!-- claude-ban:end -->'


def claude_block(y, c=None):
    if c is None:
        body = (f'## Claude版（正式・第一優先）\n\n画像は Claude が描いた `out_claude/{y}/`（1肢1枚、note用 1080×1920）を使う。'
                f'決まりは `format/FORMAT.md`、作り直しは `python3 note-unei/houteki-suiron/src/gen_claude.py {y}`、'
                f'肢ごとのデータは `format/data/{y}/`。下の表のファイルは ChatGPT 用のプロンプト（予備）。')
    else:
        f = f"{y}-{c['q']}-{c['label']}"
        body = (f'## Claude版（正式・第一優先）\n\n![{f}](../../out_claude/{y}/{f}.png)\n\n'
                f'画像：`out_claude/{y}/{f}.png`（Claude が HTML で描いたもの。決まりは `format/FORMAT.md`）　'
                f'データ：`format/data/{y}/{f}.json`　作り直し：`python3 note-unei/houteki-suiron/src/gen_claude.py {y}`\n\n'
                f'以下の ChatGPT 用プロンプトは予備（Claude版を優先する）。')
    return f'{MK_S}\n{body}\n{MK_E}'



def fname(y, c):
    return f"{y}-{c['q']}-{c['label']}"


def doc(y, c):
    b = basis(c)
    rule = sorted({r['src'] for r in c['rows'] if r['law'] and r['src'] in SRC_RULE})
    note = ''
    if rule:
        note = (f'\n\n※左の列のうち「{"・".join(rule)}」による枠（画像には札を出さない。データの src で区別）は、法令データベースに原文がない扱いで、記事'
                f'（`note-articles/{y.lower().replace("r0", "r")}-mondai/`）の解説の結論を短く書いたものです（原文は未確認）。')
    if c.get('hosoku'):
        note += f'\n\n補足表示（図の下に置く）：{c["hosoku"]}'
    out = [f'# 並べ比べ図　{src_label(y, c)}', '', claude_block(y, c), '',
           f'{b}と肢を「どんなとき／誰が／何を／いつまでに／義務か」の5つの枠に並べ、ずれた枠を赤で示す。'
           f'正誤は枠の判定から機械で出し、正解と一致することを確かめた（`src/gen_nendo.py`）。'
           f'レイアウトの見本として `out/{y}/{fname(y, c)}{SUFFIX}.png`（HTMLで描いたもの）をChatGPTに一緒に渡すと、配置が安定する。'
           + note, '']
    body = prompt_body(y, c)
    for size in ('note', 'ig'):
        out += [f'## {SIZES[size][0]}（{"1080×1920" if size == "note" else "1080×1440"}）', '', '```',
                frame(size, body, final_extra(c), header=HEADER2, final_sentence=FINAL2), '```', '']
    return '\n'.join(out)


def index(y, cards):
    L = [f'# 並べ比べ図のプロンプト一覧　{year_label(y)}（択一式）', '', claude_block(y), '',
         '1肢1ファイル。`python3 note-unei/houteki-suiron/src/gen_nendo.py ' + y + '` で作り直す（手で直さない）。'
         'データは `src/nendo/' + y + '_*.py`。', '',
         '| 問 | 肢 | 正誤 | ずれた枠（型） | 根拠 | ファイル |', '|---|---|---|---|---|---|']
    for c in cards:
        reds = [r for r in c['rows'] if r['kind'] in RED]
        z = '、'.join(f"{r['slot']}（{r['trap']}）" for r in reds) or '－'
        L.append(f"| {int(c['q'][1:])} | {c['label']} | {'正しい' if verdict(c) else '誤り'} | {z} | {basis(c)} | "
                 f"[{fname(y, c)}.md]({fname(y, c)}.md) |")
    return '\n'.join(L) + '\n'


def render(y, cards, suffix=''):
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
            fn = os.path.join(outd, fname(y, c) + suffix)
            open(fn + '.html', 'w', encoding='utf-8').write(card_html(y, c))
            pg.goto('file://' + os.path.abspath(fn + '.html'))
            h = pg.evaluate('document.documentElement.scrollHeight')
            w = pg.evaluate('document.querySelector(".h2").scrollWidth')
            if h > 1440:
                ng.append(f'{key(c)}: 1080×1440 からはみ出す（高さ {h}px）')
            if w > 990:
                ng.append(f'{key(c)}: 見出しが 990px を超える（{w}px。生成時は文字を縮めて1行に収める指示あり）')
            pg.screenshot(path=fn + '.png', full_page=False)
        b.close()
    return ng


def main():
    y = sys.argv[1] if len(sys.argv) > 1 else 'R08'
    only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None
    global CONCL_MODE, SUFFIX
    suffix = ''
    if '--concl' in sys.argv:   # 比較用：--concl A / B で、ファイル名の末尾に _A・_B を付けて書き出す
        CONCL_MODE = sys.argv[sys.argv.index('--concl') + 1]
        suffix = SUFFIX = '_' + CONCL_MODE
    cards = load_cards(y)
    texts, truth = load_questions(y)
    ng = check(y, cards, texts, truth)
    if not ng:
        warn = render(y, [c for c in cards if not only or fname(y, c) == only], suffix)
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
        if only and fname(y, c) != only:
            continue
        t = doc(y, c)
        for bad in ('決定木', 'ツリー', '判定木'):
            if bad in t:
                print('NG 禁止語', key(c), bad); sys.exit(1)
        if re.search(r'「図\d', t):
            print('NG 図番', key(c)); sys.exit(1)
        open(os.path.join(od, fname(y, c) + suffix + '.md'), 'w', encoding='utf-8').write(t)
    if only:
        print(f'書き出し prompts/{y}/{only}{suffix}.md だけ（ほかは前の形のまま）')
        return
    open(os.path.join(od, 'README.md'), 'w', encoding='utf-8').write(index(y, cards))
    print(f'書き出し prompts/{y}/ に {len(cards)} ファイル＋README.md')


if __name__ == '__main__':
    main()
