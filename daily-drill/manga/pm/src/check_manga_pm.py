"""毎日ドリル（夜）の学習まんがの機械チェック（NG 0件にする）。
共通のチェックに加えて、問題データ（PM-NN.json）との照合：
 1. 答え（answers）の値が全部、漫画のどこかに出てくる（落としていない）
 2. 漫画の数（3桁以上・小数・角度の数）が問題データの中にある。例外は wrong_values（わざと見せる誤り。答えと同じ数は入れない）と、
    calc（計算の途中の数。calc.py が問題データから計算し直して、漫画の文字と最後の桁まで合うものだけ）
 3. refs（漫画が名指しする【条件】【注】の番号）の文に、その語がある
 4. 問題の図の求める点の座標が答えと同じ（図とデータの食い違いがない）
 5. 図：fig/ の SVG が問題データから作り直したものと同じ、PNG があり枠と縦横比が同じ、URL がリポジトリの中を指す
 6. 生成物が台本から作り直したものと同じ"""
import contextlib
import io
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OUT, FIG, problem, scripts, points, answer_values, ref_text  # noqa: E402
import build_manga_pm as BLD  # noqa: E402
import figs  # noqa: E402
import calc as CALC  # noqa: E402
from manga_core import figs_of, alt_pages  # noqa: E402
import dentaku as DK  # noqa: E402
from manga_check import common, all_texts, numbers_from  # noqa: E402

def DK_CHECK(M):
    """電卓版：キー列・画面・表示を dentaku.py で計算し直し、キーの図と、記憶した点の数を問題データと、
    台本の checks（[(手順の名前, 式, 答え)]。式は v＝その手順の値）を答えと照らす。"""
    import math
    ng = []
    dk = M['dentaku']
    P = problem(M['problem'])
    pts = points(P)
    run, _ = DK.run(dk['steps'], {})
    for st in run:
        if st.get('point'):
            xy = pts[st['point']]
            if abs(st['value'] - complex(*xy)) > 1e-9:
                ng.append(f"電卓版の点{st['point']}の数が問題データ {xy} と違う")
    for _, pg in alt_pages(dk):
        for p in pg['panels']:
            f = p.get('fig')
            if f and f['kind'] == 'keys':
                want = [dict(keys=r['keys'], screen=r['screen'], display=r['display']) if f['screen'] else dict(keys=r['keys'])
                        for r in run if r['title'] in f['steps']]
                if want != f['rows'] or tuple(f['rect']) != DK.keys_rect(want, y=f['rect'][1]):
                    ng.append(f"電卓版の図 {f['name']} のキー・表示が計算し直したものと違う")
    vals = answer_values(P)
    if not dk.get('checks'):
        ng.append('電卓版に checks（答えとの照合）がない')
    for title, expr, want in dk.get('checks', []):
        r = next((x for x in run if x['title'] == title), None)
        if r is None:
            ng.append(f'電卓版の checks の手順「{title}」がない')
            continue
        got = eval(expr, {'__builtins__': {}}, dict(v=r['value'], floor2=lambda x: math.floor(x * 100 + 1e-9) / 100, r2=lambda x: f'{x:.2f}', abs=abs))
        g = got if isinstance(got, str) else f'{got:.2f}'
        if g != want or want not in vals:
            ng.append(f'電卓版の「{title}」の結果 {g} が答え {want} と違う（または答えにない）')
    return ng


ng = []
for M in scripts():
    tag = f"Day{M['day']:03d}"
    P = problem(M['problem'])
    if P['day'] != M['day']:
        ng.append(f"{tag}: 問題 {M['problem']} の日（{P['day']}）が台本と違う")
    base = f"day{M['day']:03d}-pm-manga"
    md = open(os.path.join(OUT, base + '.md'), encoding='utf-8').read()
    pr = open(os.path.join(OUT, base + '_prompts.md'), encoding='utf-8').read()
    ng += common(tag, M['pages'], md, pr, fig_dir=FIG, max_pages=24)
    alt = M.get('betsukai')
    altp = [p for _, p in alt_pages(alt)]
    if alt:
        ng += [x.replace(tag + ':', tag + ' 別解:') for x in common(tag, altp, fig_dir=FIG, max_pages=24) if 'ページ数' not in x]
        for k, p in alt_pages(alt):
            tot = alt.get('total', len(M['pages']))
            if not 1 <= k <= tot:
                ng.append(f"{tag}: 別解の{k}ページ目が別解の版のページの外")
            if f"## 別解 {k}ページ目：{p['caption']}" not in pr or f"Draw page {k} of {tot}" not in pr:
                ng.append(f"{tag}: プロンプトに別解 {k}ページ目がない")
    dk = M.get('dentaku')
    dkp = [p for _, p in alt_pages(dk)]
    if dk:
        ng += [x.replace(tag + ':', tag + ' 電卓版:') for x in common(tag, dkp, fig_dir=FIG, max_pages=24) if 'ページ数' not in x]
        if [k for k, _ in alt_pages(dk)] != list(range(1, dk['total'] + 1)):
            ng.append(f"{tag}: 電卓版のページ番号が1〜{dk['total']}の連番でない")
        for k, p in alt_pages(dk):
            if f"## {dk['label']} {k}ページ目：{p['caption']}" not in pr or f"Draw page {k} of {dk['total']}" not in pr:
                ng.append(f"{tag}: プロンプトに電卓版 {k}ページ目がない")
        ng += [f"{tag}: {x}" for x in DK_CHECK(M)]
    allp = M['pages'] + altp + dkp
    txt = '\n'.join(all_texts(M['pages']))
    txt_all = '\n'.join(all_texts(allp))
    vals = answer_values(P)
    for v in vals:
        if v not in txt:
            ng.append(f"{tag}: 答え「{v}」が漫画にない")
    wrong = M.get('wrong_values', [])
    for v in wrong:
        if v in vals:
            ng.append(f"{tag}: wrong_values に答えと同じ数「{v}」")
    c_ng, c_ok = CALC.check(P, M.get('calc', []))
    ng += [f"{tag}: {x}" for x in c_ng]
    for _, shown in M.get('calc', []):
        if shown not in txt_all:
            ng.append(f"{tag}: calc の「{shown}」が漫画にない（使わない計算は消す）")
    ng += [f"{tag}: {x}" for x in numbers_from(allp, json.dumps(P, ensure_ascii=False), allow=list(wrong) + sorted(c_ok) + M.get('consts', []))]
    for sec, i, w in M.get('refs', []):
        if w not in ref_text(P, sec, i):
            ng.append(f"{tag}: 【{sec}】の{i}に「{w}」がない")
    for a in P.get('answers', []):
        if a['kind'] == 'xy' and P.get('fig'):
            nm = a['label'].replace('点', '')
            xy = P['fig']['points'].get(nm, {}).get('xy')
            if xy and [f"{c:.2f}" for c in xy] != a['value']:
                ng.append(f"{tag}: 図の点{nm}の座標 {xy} が答え {a['value']} と違う")
    for k, _, f in figs_of(allp):
        if f['rect'][1] + f['rect'][3] > 1270:   # 下の会話の帯の場所を残す（ページは1024×1536）
            ng.append(f"{tag}: 図 {f['name']} が下にはみ出す（下端 {f['rect'][1] + f['rect'][3]}px。図を分けるか小さくする）")
        sp = os.path.join(FIG, f['name'] + '.svg')
        if not os.path.exists(sp) or open(sp, encoding='utf-8').read() != figs.make_svg(f, P):
            ng.append(f"{tag}: 図 {f['name']}.svg が問題データから作り直したものと違う（build_manga_pm.py を流す）")
        if f['name'] + '.png' not in pr or 'raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/' + f['name'] + '.png' not in pr:
            ng.append(f"{tag}: プロンプトに図 {f['name']} のファイル名・URLがない")
    before = {f: open(os.path.join(OUT, f), encoding='utf-8').read() for f in (base + '.md', base + '_prompts.md', base + '-codex-instructions.md', base + '-chatgpt-github-instructions.md')}
    with contextlib.redirect_stdout(io.StringIO()):
        new = BLD.build(M, with_fig=False)
    for f, v in new.items():
        if before.get(f) != v:
            ng.append(f"{tag}: {f} が台本から作り直したものと違った（build_manga_pm.py を流して作り直した）")
print('NG', len(ng))
print('\n'.join(ng))
sys.exit(1 if ng else 0)
