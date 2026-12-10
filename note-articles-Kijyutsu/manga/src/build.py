"""過去問 記述式の学習まんが：台本（src/ep_*.py）から、図（fig/）・note記事・画像プロンプト・Codex/ChatGPT用の貼り付け文を作る。
使い方：python3 note-articles-Kijyutsu/manga/src/build.py [--nofig] [--zip <出力先>]（生成物は手で直さない）
はめ込み方式：画像生成AIには図・式・数を描かせず、白い枠を空けさせる。あとで paste_fig.py が fig/ の PNG を貼る。
--zip を付けると、手で Codex に渡すための ZIP（プロンプト・図・paste_fig.py・指示文）を出力先に作る。"""
import glob
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kcommon import OUT, FIG, REL, problem, scripts, fig_rel, fig_url, make_svg, answers_of  # noqa: E402
from manga_core import prompts_md, figs_of, alt_pages  # noqa: E402
import instr as INSTR  # noqa: E402

KATA = 'note-articles-Kijyutsu/manga/KATA.md'


def article(M, P):
    L = [f"## 【土地家屋調査士試験】{M['nendo']}第{M['toi']}問_漫画で解説", '',
         f"**出題：{P['title']}　{M['hen']}**", '', M['intro'], '',
         f"原作は会話形式の解説記事（{M['gensaku']}）です。問題を先に解いてから、漫画を読んでください。", '', '---', '']
    for k, p in enumerate(M['pages'], 1):
        L += [f"> 【画像挿入】{k}ページ目：{p['caption']}", '']
    for alt in [M.get('betsukai'), M.get('dentaku')]:
        if not alt:
            continue
        lb = alt.get('label', '別解')
        L += ['---', '', f"### {alt['title']}", '', alt['note'], '']
        for k, p in alt_pages(alt):
            L += [f"> 【画像挿入】{lb} {k}ページ目：{p['caption']}", '']
    L += ['---', '', '### 答え（文字で確かめたい人へ）', '', '| 求めるもの | 答え |', '|---|---|']
    for a in answers_of(P, M.get('answers')):
        L.append(f"| {a['label']} | X {a['value'][0]}　Y {a['value'][1]} |" if a['kind'] == 'xy' else f"| {a['label']} | {a['value']} |")
    L += ['', '### 解き方', ''] + [f"{i}. {s}" for i, s in enumerate(M['steps'], 1)] + ['']
    return '\n'.join(L)


def all_figs(M):
    pages = M['pages'] + [pg for key in ('betsukai', 'dentaku') for _, pg in (M.get(key) or {}).get('pages', [])]
    out = []
    for pg in pages:
        for p in pg['panels']:
            if p.get('fig') and p['fig']['name'] not in [f['name'] for f in out]:
                out.append(p['fig'])
    return out


def write_figs(M, P):
    from playwright.sync_api import sync_playwright
    os.makedirs(FIG, exist_ok=True)
    with sync_playwright() as pw:
        exe = glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') + glob.glob('/opt/pw-browsers/chromium')
        br = pw.chromium.launch(executable_path=exe[0]) if exe else pw.chromium.launch()
        pg = br.new_page()
        for f in all_figs(M):
            svg = make_svg(f, P)
            open(os.path.join(FIG, f['name'] + '.svg'), 'w', encoding='utf-8').write(svg)
            w, h = f['rect'][2] * 2, f['rect'][3] * 2
            pg.set_viewport_size({'width': w, 'height': h})
            sized = svg.replace('<svg ', '<svg width="%d" height="%d" preserveAspectRatio="xMidYMid meet" ' % (w, h), 1)
            pg.set_content('<html><body style="margin:0;background:#fff"><div style="width:%dpx;height:%dpx">%s</div></body></html>' % (w, h, sized))
            pg.screenshot(path=os.path.join(FIG, f['name'] + '.png'), clip={'x': 0, 'y': 0, 'width': w, 'height': h})
            print('図', f['name'], f'{w}×{h}')
        br.close()


def build(M, with_fig=True):
    P = problem(M['problem'])
    if with_fig:
        write_figs(M, P)
    fp = f"記述式漫画_{M['id']}"
    sub = M['dir']                       # 例 R8/Q21
    base = M['base']                     # 例 r8-q21-k-manga
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    pr = prompts_md(f"{P['title']} {M['hen']} 学習まんがの画像プロンプト",
                    [f"記事：`{base}.md`。問題データ：`note-articles-Kijyutsu/manga/data/{M['problem']}.json`（座標・答えはここから。原作の照合スクリプトと同じ値）。全{len(M['pages'])}ページ、1ページ＝1枚（1024×1536）。",
                     "はめ込み方式：図・計算式・数・電卓のキーと表示は、Claude が作った正確な画像（`fig/`）。画像生成AIには白い枠を空けさせ、生成後に `tools/gakushu_manga/paste_fig.py` で貼る（吹き出し・ナレーションには数字も式も入れていない）。"],
                    M['pages'], fp, M['header'], M['header_scene'], url_of=fig_url, alt=[a for a in (M.get('betsukai'), M.get('dentaku')) if a], blank=True)
    cx = INSTR.codex(M, f"{P['title']} {M['hen']}", f"{REL}{sub}/{base}_prompts.md", fp, KATA)
    out = {f"{sub}/{base}.md": article(M, P), f"{sub}/{base}_prompts.md": pr, f"{sub}/{base}-codex-instructions.md": cx}
    for k, v in out.items():
        open(os.path.join(OUT, k), 'w', encoding='utf-8').write(v)
    return out


if __name__ == '__main__':
    for M in scripts():
        build(M, with_fig='--nofig' not in sys.argv)
        print(M['id'], len(M['pages']), 'ページ')
        if '--zip' in sys.argv:
            d = sys.argv[sys.argv.index('--zip') + 1]
            pre = os.path.join(OUT, M['dir'], M['base'])
            zp, nf = INSTR.pack(M, d, pre + '_prompts.md', pre + '-codex-instructions.md', FIG,
                                os.path.join(OUT, '..', '..', 'tools', 'gakushu_manga', 'paste_fig.py'), f"記述式漫画_{M['id']}")
            print('ZIP', zp, f'図{nf}枚')
