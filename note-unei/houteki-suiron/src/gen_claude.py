"""並べ比べ図の Claude版（正式・第一優先）を年度ごとにまとめて描く。

使い方：python3 note-unei/houteki-suiron/src/gen_claude.py R07 [R06 ...]   （all で全年度）
  1. gen_nendo.py と同じデータ（src/nendo/<年度>_*.py）を、同じ機械チェックにかける（NGなら その年度は描かない）
  2. 1肢ごとに format/data/<年度>/<年度>-Q<問>-<肢>.json を書き出す（形は format/FORMAT.md の「データの書き方」）
     肢の全文は問題文の原本から写し、赤の枠の肢の言葉を全文の中で **…** で囲む
  3. format/render.py と同じ形（枠名は縦書き）で描き、はみ出し・列幅を確かめて out_claude/<年度>/ に PNG を書き出す
  4. prompts/<年度>/ の各ファイルと README.md の先頭（タイトルの直後）に「Claude版」の案内を入れる（ChatGPT用は予備として後ろに残す）
生成物は手で直さない（データを直して作り直す）。
"""
import json, os, re, sys, glob, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_nendo as G
from gen_nendo import load_cards, load_questions, check, verdict, law_cell, shi_cell, topic_text, col_label, year_label, fname, conclusion
from common import RED
sys.path.insert(0, os.path.join(HERE, '..', 'format'))
import render as R

BASE = os.path.abspath(os.path.join(HERE, '..'))
from gen_nendo import claude_block, MK_S, MK_E


def put_block(path, block):
    t = open(path, encoding='utf-8').read()
    t = re.sub(re.escape(MK_S) + r'.*?' + re.escape(MK_E) + r'\n\n', '', t, flags=re.S)
    head, rest = t.split('\n', 1)          # 1行目＝タイトル
    t = head + '\n\n' + block + '\n\n' + rest.lstrip('\n')
    open(path, 'w', encoding='utf-8').write(t)


import unicodedata
def canon(ch):
    c = unicodedata.normalize('NFKC', ch)
    return {',': '、', '，': '、', '.': '。', '．': '。'}.get(c, c)


def mark(full, phrases):
    """全文の中の phrases（赤の枠の肢の言葉）を **…** で囲む。空白の違いは無視して探す。見つからない言葉を返す"""
    spans, miss = [], []
    for p in phrases:
        # 空白・全角半角・「，」と「、」の違いは無視して探す（問題文とバンクで表記が違う年度がある）
        idx, fc = [], ''
        for i, ch in enumerate(full):
            if ch.isspace():
                continue
            cc = canon(ch)
            fc += cc; idx += [i] * len(cc)   # ㎡ など1字が2字以上になる字も、元の位置に戻せるように
        pc = ''.join(canon(ch) for ch in p if not ch.isspace())
        k = fc.find(pc)
        if k < 0 or not pc:
            miss.append(p); continue
        spans.append((idx[k], idx[k + len(pc) - 1] + 1))
    spans.sort()
    merged = []
    for s, e in spans:
        if merged and s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(e, merged[-1][1]))
        else:
            merged.append((s, e))
    out, i = '', 0
    for s, e in merged:
        out += full[i:s] + '**' + full[s:e] + '**'; i = e
    return out + full[i:], miss


def to_data(y, c, texts):
    n = int(c['q'][1:])
    reds = [r for r in c['rows'] if r['kind'] in RED]
    # 一問一答バンクの文の頭に付いている【不登法】【判例】などの札は問題文にないので外す
    raw = re.sub(r'^【[^】]*】\s*', '', texts[n][c['label']])
    if c.get('hosoku'):
        raw = re.sub(r'^（改）\s*', '', raw)   # 改題したことは補足表示で示すので、バンクの（改）の印は外す
    for a, b in c.get('kai', []):   # 法令の変更に合わせて問題文の言葉を置き換える（gen_nendo の照合と同じ）
        raw = raw.replace(a, b)
    full, miss = mark(raw, [r['shi'] for r in reds if r['shi']])
    cl = conclusion(c)
    return {
        'nendo': year_label(y), 'mon': n, 'shi': c['label'], 'ronten': topic_text(c),
        'hidari': col_label(c), 'zenbun': full,
        'rows': [{'waku': r['slot'], 'ok': r['kind'] not in RED, 'joubun': law_cell(r), 'shi': shi_cell(r),
                  'note': r.get('note') or None} for r in c['rows']],
        'hikkake': cl[0].split('：', 1)[1] if cl else None,
        'hosoku': c.get('hosoku') or None,
    }, miss


JS = '''()=>{const ng=[];
  const rs=document.querySelector('.rows'); if(document.documentElement.scrollHeight>1920||rs.scrollHeight>rs.clientHeight+1) ng.push('縦に収まらない');
  const h2=document.querySelector('.h2'); if(h2.scrollWidth>972) ng.push('論点が1行に入らない（'+h2.scrollWidth+'px）');
  document.querySelectorAll('.row').forEach((r,i)=>{[...r.children].forEach(c=>{if(c.scrollHeight>c.clientHeight+1) ng.push((i+1)+'行目の言葉が枠からはみ出す')})});
  const w=[...document.querySelectorAll('.row')].map(r=>[...r.children].map(c=>Math.round(c.getBoundingClientRect().width)).join(','));
  if(w.some(x=>x!=='COLS')) ng.push('列幅がずれた '+w.join(' '));
  return ng}'''.replace('COLS', R.COLS)


def do_year(y, pg):
    cards = load_cards(y)
    texts, truth = load_questions(y)
    ng = check(y, cards, texts, truth)
    if ng:
        return len(cards), 0, [f'{y} データのチェックNG {len(ng)}件（描かない）：' + ng[0]]
    dd = os.path.join(BASE, 'format', 'data', y); os.makedirs(dd, exist_ok=True)
    od = os.path.join(BASE, 'out_claude', y); os.makedirs(od, exist_ok=True)
    pd = os.path.join(BASE, 'prompts', y)
    bad, ok, shrunk = [], 0, []
    for c in cards:
        f = fname(y, c)
        d, miss = to_data(y, c, texts)
        if miss:
            bad.append(f'{f}: 赤の枠の肢の言葉が全文に見つからない：{miss}')
        e = R.check(d)
        if e:
            bad.append(f'{f}: ' + ' / '.join(e)); continue
        json.dump(d, open(os.path.join(dd, f + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        pg.set_content(R.build(d))
        pg.evaluate('document.fonts.ready.then(()=>1)')
        e = pg.evaluate(JS)
        if e:
            bad.append(f'{f}: ' + ' / '.join(e)); continue
        pg.screenshot(path=os.path.join(od, f + '.png'))
        sh = int(pg.evaluate('document.body.dataset.shrink') or 0)
        if sh:
            shrunk.append(f'{f}(-{sh}px)')
        ok += 1
        mp = os.path.join(pd, f + '.md')
        if os.path.exists(mp):
            put_block(mp, claude_block(y, c))
    rp = os.path.join(pd, 'README.md')
    if os.path.exists(rp):
        put_block(rp, claude_block(y))
    if shrunk:
        print(f'  {y} 文字を縮めて収めた {len(shrunk)}肢：' + '、'.join(shrunk), flush=True)
    return len(cards), ok, bad


def main():
    ys = sys.argv[1:]
    if ys == ['all']:
        ys = sorted({os.path.basename(p).split('_')[0] for p in glob.glob(os.path.join(HERE, 'nendo', '[RH]*_*.py'))})
    from playwright.sync_api import sync_playwright
    exe = (glob.glob('/opt/pw-browsers/chromium') + sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')))[-1]
    allbad = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe)
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        for y in ys:
            n, ok, bad = do_year(y, pg)
            print(f'{y}: {n}肢 描いた {ok} NG {len(bad)}', flush=True)
            for m in bad:
                print('  NG', m, flush=True)
            allbad += bad
        b.close()
    if allbad:
        sys.exit(1)


if __name__ == '__main__':
    main()
