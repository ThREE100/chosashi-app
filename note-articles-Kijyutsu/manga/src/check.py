"""過去問 記述式の学習まんがの機械チェック（NG 0件にする）。
共通のチェック（tools/gakushu_manga/manga_check.py）に加えて：
 1. 問題データの点・答えが、原作の照合スクリプト（verify_*.py）にある値と同じ（data の source にある照合先）
 2. 答えの値が全部、漫画のどこかに出てくる
 3. 漫画の数（3桁以上・小数）が問題データにあるか、calc（問題データから計算し直して最後の桁まで合う途中の数）か、wrong_values
 4. refs（漫画が名指しする注）の文に、その語がある
 5. 補助線の点（kind が hidden で note つき）が、名前どおりの垂線の足になっている
 6. 電卓版：キー列・画面・表示を計算し直して図と同じ、記憶した点が問題データと同じ、checks が答えと同じ
 7. 図：SVG が問題データから作り直したものと同じ、PNG があり枠と縦横比が同じ、URL がリポジトリの中を指す、枠がコマの中にある
 8. 生成物が台本から作り直したものと同じ
 9. はめ込み方式：画像生成AIが描く文字（吹き出し・ナレーション・絵の中の語）に数字・式・関数の名前がない。式の板の文字が小さすぎない（22px以上）"""
import contextlib
import io
import json
import math
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kcommon import OUT, FIG, REPO, problem, scripts, names, answer_values, make_svg, board_texts, AI_BAN  # noqa: E402
import shiki  # noqa: E402
import build as BLD  # noqa: E402
import calc as CALC  # noqa: E402
import dentaku as DK  # noqa: E402
from manga_core import figs_of, alt_pages  # noqa: E402
from manga_check import common, all_texts, numbers_from  # noqa: E402

VERIFY = {'R8-Q21': 'note-articles-Kijyutsu/R8/Q21/verify_R8_dai21mon_kaiwa.py'}
ORIGINAL = {'R8-Q21': 'note-articles-Kijyutsu/R8/Q21/note_R8_dai21mon_tochi_kaiwa_kaisetsu.md'}


def calc_check(P, calc):
    ns = dict(CALC.NS, **names(P))
    ng, ok = [], set()
    for expr, shown in calc:
        try:
            v = eval(expr, {'__builtins__': {}}, ns)
            want, tol = CALC.parse(shown)
        except Exception as e:  # noqa: BLE001
            ng.append(f'計算「{expr}」→「{shown}」が確かめられない：{e}')
            continue
        d = complex(v) - complex(want)
        if max(abs(d.real), abs(d.imag)) > tol * 1.0001:
            ng.append(f'計算「{expr}」＝{v} が漫画の「{shown}」と合わない')
            continue
        ok.update(re.findall(r'\d+(?:\.\d+)?', shown))
    return ng, ok


def verify_check(P):
    """問題データの座標・答えが、原作の照合スクリプトに同じ数で書いてあるか"""
    ng = []
    src = open(os.path.join(REPO, VERIFY[P['id']]), encoding='utf-8').read()
    for k, v in P['fig']['points'].items():
        if v['kind'] == 'hidden' and v.get('note'):
            continue
        x, y = (f'{c:.2f}' for c in v['xy'])
        if not re.search(rf'P\(\s*{re.escape(x)}\s*,\s*{re.escape(y)}\s*\)', src) and f'{x}, {y}' not in src:
            ng.append(f"点{k} ({x}, {y}) が原作の照合スクリプトにない")
    for a in P['answers']:
        if a['kind'] != 'xy':
            if a['value'] not in src:
                ng.append(f"答え {a['label']}「{a['value']}」が原作の照合スクリプトにない")
            continue
        if f"{a['value'][0]}, {a['value'][1]}" not in src:
            ng.append(f"答え {a['label']} が原作の照合スクリプトにない")
        nm = a['label'].replace('点', '').split('（')[0]
        if [f'{c:.2f}' for c in P['fig']['points'][nm]['xy']] != a['value']:
            ng.append(f"図の点{nm}の座標が答えと違う")
    return ng


def facts_check(P):
    """問題データの facts（土地・時系列・設問・注の仕分け・税額）の数・日付が、原作の会話記事の本文にあるか"""
    ng = []
    art = open(os.path.join(REPO, ORIGINAL[P['id']]), encoding='utf-8').read().replace(',', '')
    def walk(v):
        if isinstance(v, str):
            yield v
        elif isinstance(v, list):
            for x in v:
                yield from walk(x)
    for key, v in P.get('facts', {}).items():
        if key.startswith('_'):
            continue
        for t in walk(v):
            t2 = t.replace(',', '')
            for d in re.findall(r'(?:令和|平成)?\d+年(?:\d+月\d+日)?|\d+月\d+日', t2):
                if d not in art:
                    ng.append(f"facts の日付「{d}」が原作の本文にない：{t}")
            for m in re.findall(r'\d+\.\d+|\d{3,}', t2):
                if m not in art:
                    ng.append(f"facts の数「{m}」が原作の本文にない：{t}")
            for m in re.findall(r'(?:問題文|調査図素図)の注\d', t2):
                if m not in art:
                    ng.append(f"facts の「{m}」が原作の本文にない：{t}")
    return ng


def foot_check(P):
    """J′ のような補助線の点：名前の点（′を除いた点）から、直線DIへの垂線の足か（台本の図の線 D–L′ の上）"""
    ng = []
    z = names(P)
    for k, v in P['fig']['points'].items():
        if v['kind'] == 'hidden' and v.get('note') and '垂線の足' in v['note']:
            base = z[k.replace('′', '')]
            d, i = z['D'], z['I']
            u = (i - d) / abs(i - d)
            foot = d + ((base - d) / u).real * u
            if abs(foot - z[k]) > 0.001:
                ng.append(f"補助線の点{k}が垂線の足 {foot:.3f} と違う")
    return ng


def dk_check(M, P):
    ng = []
    dk = M['dentaku']
    pts = {k: complex(*v['xy']) for k, v in P['fig']['points'].items()}
    run, _ = DK.run(dk['steps'], {})
    for st in run:
        if st.get('point') and abs(st['value'] - pts[st['point']]) > 1e-9:
            ng.append(f"電卓版の点{st['point']}の数が問題データと違う")
    for _, pg in alt_pages(dk):
        for p in pg['panels']:
            f = p.get('fig')
            if f and f['kind'] == 'keys':
                want = [dict(keys=r['keys'], screen=r['screen'], display=r['display']) if f['screen'] else dict(keys=r['keys'])
                        for r in run if r['title'] in f['steps']]
                if want != f['rows'] or tuple(f['rect']) != DK.keys_rect(want, y=f['rect'][1]):
                    ng.append(f"電卓版の図 {f['name']} のキー・表示が計算し直したものと違う")
    vals = answer_values(P)
    for title, expr, want in dk['checks']:
        r = next((x for x in run if x['title'] == title), None)
        if r is None:
            ng.append(f'電卓版の checks の手順「{title}」がない')
            continue
        g = eval(expr, {'__builtins__': {}}, dict(v=r['value'], r2=lambda x: f'{x:.2f}'))
        if g != want or any(w not in vals for w in want.split(',')):
            ng.append(f'電卓版の「{title}」の結果 {g} が答え {want} と違う（または答えにない）')
    return ng


ng = []
for M in scripts():
    tag = M['id']
    P = problem(M['problem'])
    sub, base = M['dir'], M['base']
    md = open(os.path.join(OUT, sub, base + '.md'), encoding='utf-8').read()
    pr = open(os.path.join(OUT, sub, base + '_prompts.md'), encoding='utf-8').read()
    ng += common(tag, M['pages'], md, pr, fig_dir=FIG, max_pages=24)
    altp, dkp = [], []
    alt = M.get('betsukai')
    if alt:
        altp = [p for _, p in alt_pages(alt)]
        ng += [x.replace(tag + ':', tag + ' 別解:') for x in common(tag, altp, fig_dir=FIG, max_pages=24) if 'ページ数' not in x]
        for k, p in alt_pages(alt):
            if not 1 <= k <= alt['total'] or f"## 別解 {k}ページ目：{p['caption']}" not in pr or f"Draw page {k} of {alt['total']}" not in pr:
                ng.append(f"{tag}: 別解の{k}ページ目がプロンプトにないか、版のページの外")
    dk = M.get('dentaku')
    if dk:
        dkp = [p for _, p in alt_pages(dk)]
        ng += [x.replace(tag + ':', tag + ' 電卓版:') for x in common(tag, dkp, fig_dir=FIG, max_pages=24) if 'ページ数' not in x]
        if [k for k, _ in alt_pages(dk)] != list(range(1, dk['total'] + 1)):
            ng.append(f"{tag}: 電卓版のページ番号が連番でない")
        for k, p in alt_pages(dk):
            if f"## {dk['label']} {k}ページ目：{p['caption']}" not in pr or f"Draw page {k} of {dk['total']}" not in pr:
                ng.append(f"{tag}: プロンプトに電卓版 {k}ページ目がない")
        ng += [f"{tag}: {x}" for x in dk_check(M, P)]
    ng += [f"{tag}: {x}" for x in verify_check(P) + foot_check(P) + facts_check(P)]
    allp = M['pages'] + altp + dkp
    for t in all_texts(allp):
        if re.search(AI_BAN, t):
            ng.append(f"{tag}: 画像生成AIに描かせる文字に数字・式がある（式の板に移す）：{t}")
    for k, _, f in figs_of(allp):
        if f['kind'] == 'shiki' and shiki.font_size(f) < 22:
            ng.append(f"{tag}: 式の板 {f['name']} の文字が小さい（{shiki.font_size(f):.1f}px）")
    for pg in allp:
        for p in pg['panels']:
            if p.get('fig') and p.get('box'):
                x, y, w, h = p['fig']['rect']
                x0, y0, x1, y1 = p['box']
                if not (x0 <= x and y0 <= y and x + w <= x1 and y + h <= y1):
                    ng.append(f"{tag}: 図 {p['fig']['name']} の枠がコマの外に出る")
    txt = '\n'.join(all_texts(M['pages']) + board_texts(M['pages']))
    txt_all = '\n'.join(all_texts(allp) + board_texts(allp))
    for v in answer_values(P, M.get('answers')):
        if v not in txt:
            ng.append(f"{tag}: 答え「{v}」が漫画（本文）にない")
    wrong = M.get('wrong_values', [])
    for v in wrong:
        if v in answer_values(P):
            ng.append(f"{tag}: wrong_values に答えと同じ数「{v}」")
        if v not in json.dumps(P.get('wrong', {}), ensure_ascii=False):
            ng.append(f"{tag}: wrong_values の「{v}」が問題データの wrong（原作の誤答）にない")
    c_ng, c_ok = calc_check(P, M.get('calc', []))
    ng += [f"{tag}: {x}" for x in c_ng]
    for _, shown in M.get('calc', []):
        if shown not in txt_all:
            ng.append(f"{tag}: calc の「{shown}」が漫画にない（使わない計算は消す）")
    bp = [dict(panels=[dict(words=board_texts(allp))])]      # 式の板の数も同じ物差しで確かめる
    ng += [f"{tag}: {x}" for x in numbers_from(allp + bp, json.dumps(P, ensure_ascii=False), allow=list(wrong) + sorted(c_ok) + M.get('consts', []))]
    for sec, i, w in M.get('refs', []):
        if w not in P['text'][sec][i]:
            ng.append(f"{tag}: {sec} の{i}に「{w}」がない")
    for k, _, f in figs_of(allp):
        sp = os.path.join(FIG, f['name'] + '.svg')
        if not os.path.exists(sp) or open(sp, encoding='utf-8').read() != make_svg(f, P):
            ng.append(f"{tag}: 図 {f['name']}.svg が問題データから作り直したものと違う（build.py を流す）")
        if 'raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/' + f['name'] + '.png' not in pr:
            ng.append(f"{tag}: プロンプトに図 {f['name']} のURLがない")
    files = [f"{sub}/{base}{x}" for x in ('.md', '_prompts.md', '-codex-instructions.md')]
    before = {f: open(os.path.join(OUT, f), encoding='utf-8').read() for f in files}
    with contextlib.redirect_stdout(io.StringIO()):
        new = BLD.build(M, with_fig=False)
    for f, v in new.items():
        if before.get(f) != v:
            ng.append(f"{tag}: {f} が台本から作り直したものと違った（build.py を流して作り直した）")
print('NG', len(ng))
print('\n'.join(ng))
sys.exit(1 if ng else 0)
