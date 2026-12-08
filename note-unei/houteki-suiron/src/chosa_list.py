"""調査事項のまとめ（../CHOSA.md）の付録を作る。

使い方：python3 note-unei/houteki-suiron/src/chosa_list.py
  年度別の並べ比べ図のデータ（src/nendo/）のうち、枠に「判例」「先例」「実務」の札がある肢
  （＝条文の言葉を note-articles/laws/ の原文から切り出していない肢）を、調べ方の区分ごとに
  ../CHOSA_furoku.md に書き出す。データ・記事は変えない。生成物は手で直さない。

区分
  A 判例 …………………… 札に「判例」がある。裁判所の判例検索などで判決の原文を確かめる。
  B 先例・通達・実務 … 見出しの論点に法令の名前がない、または札が「実務」。通達・先例集・登記研究で確かめる。
  C 条文名あり …………… 見出しの論点に法令の名前がある（年度ファイルの書き方で札が「先例」になっているだけのものが多い）。
                          まず手元の note-articles/laws/ の原文で確かめられる。
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'nendo'))
import gen_nendo as g  # noqa: E402

YEARS = ['R08', 'R07', 'R06', 'R05', 'R04', 'R03', 'R02', 'R01'] + [f'H{n}' for n in range(30, 16, -1)]
STATUTE = re.compile(r'(民法|区分所有法|調査士法|準則|規則|令別表|令第|不動産登記令|不動産登記法|法第|登録免許税法|筆界特定法)')
OUT = os.path.join(HERE, '..', 'CHOSA_furoku.md')


def cell(s):
    return (s or '').replace('|', '｜').replace('\n', ' ')


def conclusion(c):
    for r in c['rows']:
        if r['kind'] in ('added', 'changed') and r.get('note'):
            return r['note']
    for r in c['rows']:
        if r['slot'] == '何を' and r['law']:
            return r['law']
    return ''


def main():
    tiers = {'A': [], 'B': [], 'C': []}
    for y in YEARS:
        texts, truth = g.load_questions(y)
        for c in g.load_cards(y):
            srcs = {r['src'] for r in c['rows'] if r['law'] is not None} - {'law'}
            if not srcs:
                continue
            n = int(c['q'][1:])
            row = {'y': g.year_label(y), 'id': f"{y}-{c['q']}-{c['label']}", 'q': n, 'l': c['label'],
                   'truth': truth.get((n, c['label'])), 'title': c['title'], 'topic': c['topic'],
                   'text': texts.get(n, {}).get(c['label'], ''), 'concl': conclusion(c),
                   'src': '・'.join(sorted(srcs))}
            if any(x.startswith('判例') for x in srcs):
                tiers['A'].append(row)
            elif '実務' in srcs or not STATUTE.search(c['topic']):
                tiers['B'].append(row)
            else:
                tiers['C'].append(row)

    tf = {True: '正', False: '誤', None: '？'}
    L = ['# 調査事項のまとめ 付録：札（判例・先例・実務）のある肢の一覧', '',
         '`src/chosa_list.py` で作る（手で直さない）。本文は `CHOSA.md`。', '',
         '- 「正誤」は一問一答バンク（令和8年度は記事の暫定の正解）。「図の結論」は並べ比べ図に書いた結論で、記事の解説を短くしたもの（原文は未確認）。',
         '- 調べ終わった肢は、本文 `CHOSA.md` の「調べた結果の記録」に書く（この付録には書かない）。', '',
         f"件数：A 判例 {len(tiers['A'])}肢／B 先例・通達・実務 {len(tiers['B'])}肢／C 条文名あり {len(tiers['C'])}肢", '']
    heads = {'A': 'A 判例（判決の原文を確かめる）',
             'B': 'B 先例・通達・実務（通達・先例集・登記研究で確かめる）',
             'C': 'C 条文名あり（まず手元の note-articles/laws/ で確かめる）'}
    for k in 'ABC':
        L += [f'## {heads[k]}', '']
        cur = None
        for r in tiers[k]:
            if r['y'] != cur:
                cur = r['y']
                L += ['', f'### {cur}', '']
                if k == 'C':
                    L += ['| 肢 | 正誤 | 見出し | 論点 |', '|---|---|---|---|']
                else:
                    L += ['| 肢 | 正誤 | 論点 | 肢の文 | 図の結論 |', '|---|---|---|---|---|']
            if k == 'C':
                L.append(f"| 第{r['q']}問{r['l']} | {tf[r['truth']]} | {cell(r['title'])} | {cell(r['topic'])} |")
            else:
                L.append(f"| 第{r['q']}問{r['l']} | {tf[r['truth']]} | {cell(r['topic'])} | {cell(r['text'])} | {cell(r['concl'])} |")
        L.append('')
    open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print({k: len(v) for k, v in tiers.items()}, '->', os.path.relpath(OUT))
    return tiers


if __name__ == '__main__':
    main()
