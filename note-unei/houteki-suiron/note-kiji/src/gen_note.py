#!/usr/bin/env python3
"""並べ比べ図のnote記事（年度・問ごと）を作る。

形（2026-12-10 ユーザー決定）：タイトル → 問題文 → 図5枚 → 正解 → 全肢解説への案内 → 使い方の記事への案内（共通のURL） → 全肢解説への誘導。
  タイトル：【土地家屋調査士試験】令和8年度 第1問_並べ比べ図〜副題〜
  副題は年度別の解説記事の見出し画像の問いかけ（答えを出さない形）から取る。
  無料で公開。Instagram用の「問い→答え」2枚は使わない。

使い方：python3 gen_note.py R08     （NGが1件でもあれば書き出さない）
入力：note-articles/<年度>-mondai/qNN-*.md（問題文の引用・正解・補足表示・副題）
      ../../format/data/<年度>/<年度>-QNN-<肢>.json（枠の〇×）
      ../../out_claude/<年度>/<年度>-QNN-<肢>.png（図）
出力：../<年度>/qNN.md と ../<年度>/README.md（手で直さない）
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
HS = os.path.join(ROOT, 'note-unei', 'houteki-suiron')
NENDO = {'R08': ('令和8年度', 'r8-mondai')}
for _i in range(1, 8):
    NENDO[f'R{_i:02d}'] = ('令和元年度' if _i == 1 else f'令和{_i}年度', f'r{_i}-mondai')
for _i in range(17, 31):
    NENDO[f'H{_i}'] = (f'平成{_i}年度', f'h{_i}-mondai')
KANA = 'アイウエオ'

# 正解の下に「※法令の変更…」がない古い形の改題記事に、並べ比べ記事だけで足す1文（年度別の記事は変えない。2026-12-11 ユーザー承認）
HOSOKU_OVERRIDE = {
    ('H18', 6): '※法令の変更に合わせて、問題文を改めています。現行の不動産登記事務取扱手続準則第5条後段により、現行法では肢オも正しい記述となりました。',
    ('H18', 10): '※法令の変更に合わせて、問題文を改めています。令和2年4月1日施行の民法改正で旧第105条が削除され、現行法では肢イも正しい記述となりました。',
    ('H19', 12): '※法令の変更に合わせて、問題文を改めています。令和5年4月1日施行の民法改正で共有物の管理のきまりが変わり、現行法では肢オが正しい記述となりました。',
    ('H21', 20): '※法令の変更に合わせて、判定の日を令和8年4月1日に改めています。成年年齢の引下げにより、現行法では肢アも誤りとなりました。',
    ('H23', 17): '※法令の変更に合わせて、問題文を改めています。令和5年4月1日施行の民法改正で共有物の管理のきまりが変わり、現行法では肢アが誤りとなりました。',
    ('H24', 20): '※法令の変更に合わせて、問題文を改めています。令和2年8月1日施行の改正で懲戒権者が法務大臣に一元化され、現行法では肢オも誤りとなりました。',
    ('H26', 8): '※法令の変更に合わせて、肢アを現行の不動産登記令第7条第1項第1号（会社法人等番号）に改めています（正誤は変わりません）。',
    ('H28', 1): '※法令の変更に合わせて、令和2年4月1日施行の民法改正に沿って肢ウ・エの言葉（「中断」→「更新」など）を改めています（正誤は変わりません）。',
}
NG_WORDS = ['出題当時', '判決日', '最判', '最高裁判所', '演習', '回答した', '間違えた回数']

USAGE = """並べ比べ図の見方と使い方は、こちらの記事で説明しています。

https://note.com/cool_lilac6617/n/n5648b28bb581"""


def midashi(k):
    # 語句を選ぶ問の図（ア正／ア誤）は、どちらの語句を入れた文かを見出しに書く
    if k.endswith('正'):
        return f'{k[:-1]}（正しい語句を入れた文）'
    if k.endswith('誤'):
        return f'{k[:-1]}（誤った語句を入れた文）'
    return k


def norm(t):
    t = t.translate(str.maketrans('０１２３４５６７８９', '0123456789'))
    return t.translate(str.maketrans('①②③④⑤', '12345'))


def parse_article(path):
    s = open(path, encoding='utf-8').read()
    lines = s.split('\n')
    # 問題文の引用：出題年度の行の後、最初の --- まで
    i = next(k for k, l in enumerate(lines) if l.startswith('**出題年度'))
    j = next(k for k in range(i + 1, len(lines)) if lines[k].strip() == '---')
    # 引用（>）の行だけを使う。年度別の記事が出題年度の行の下に置いた注（※…）は、
    # 記事の別の箇所（「イ補足」など）を指すので、並べ比べ図の記事には写さない（2026-12-11 監査）
    quote = '\n'.join(l for l in lines[i + 1:j] if l.startswith('>') or not l.strip()).strip('\n')
    shutsudai = lines[i]
    m = re.search(r'^\*\*正解：(.+?)\*\*$', s, re.M)
    seikai = m.group(0)
    kumi = set(re.findall(r'[アイウエオ]', m.group(1).split('の組合せ')[0]))
    # 正解の後ろの補足表示（あれば）
    # 正解の直後は「空行→---→空行→※法令の変更…」の形なので、次の見出し・確認事項までを見る（2026-12-11 監査）
    after = s[m.end():]
    stop = re.search(r'^(## |\*\*確認事項)', after, re.M)
    after = after[:stop.start()] if stop else after
    hosoku = '\n'.join(l for l in after.split('\n') if l.startswith('※法令の変更')).strip()
    # 副題：見出し画像プロンプトの Line 1・Line 2 の次の行（なければ ② 総論の Title）
    l1 = l2 = None
    sec = None
    for k, l in enumerate(lines):
        if l.startswith('## '):
            sec = l
        if not sec or not sec.startswith('## 見出し画像プロンプト'):
            continue
        if l1 is None and 'Line 1 ' in l:
            l1 = lines[k + 1].strip()
        elif l1 is not None and l2 is None and l.startswith('Line 2'):
            l2 = lines[k + 1].strip()
            break
    fukudai, src = (l1 or '') + (l2 or ''), '見出し画像の問いかけ'
    if not fukudai:
        sec = None
        for k, l in enumerate(lines):
            if l.startswith('## '):
                sec = l
            if sec and sec.startswith('## インフォグラフィック プロンプト（問題全体）') and l.startswith('Title'):
                fukudai, src = lines[k + 1].strip(), '総論の図解のタイトル'
                break
    return dict(quote=quote, shutsudai=shutsudai, seikai=seikai, kumi=kumi,
                hosoku=hosoku, fukudai=fukudai, fsrc=src)


def build(code):
    label, adir = NENDO[code]
    ng, out, warn, horyu = [], {}, [], []
    for n in range(1, 21):
        arts = glob.glob(os.path.join(ROOT, 'note-articles', adir, f'q{n:02d}-*.md'))
        if len(arts) != 1:
            ng.append(f'第{n}問：解説記事が{len(arts)}本'); continue
        a = parse_article(arts[0])
        if (code, n) in HOSOKU_OVERRIDE:
            if a['hosoku']:
                ng.append(f'第{n}問：記事に補足表示があるのに上書きの1文もある')
            a['hosoku'] = HOSOKU_OVERRIDE[(code, n)]
        if not any(l.startswith('>') for l in a['quote'].split('\n')):
            ng.append(f'第{n}問：問題文の引用が見つからない')
        if not a['fukudai'] or len(a['fukudai']) > 40:
            ng.append(f'第{n}問：副題が取れない（{a["fukudai"][:40]}）')
        elif not a['fukudai'].endswith('？'):
            warn.append(f'第{n}問：副題が問いかけの形でない（{a["fukudai"]}、{a["fsrc"]}から）')
        sei = set()
        shis = sorted({os.path.basename(f)[len(f'{code}-Q{n:02d}-'):-4]
                       for f in glob.glob(os.path.join(HS, 'out_claude', code, f'{code}-Q{n:02d}-*.png'))},
                      key=lambda x: ((KANA + 'カキクケコ12345①②③④⑤⑥⑦⑧⑨⑩').find(x[0]), x[1:] == '誤', x))  # ⑥〜⑩も番号順に（2026-12-11 監査）
        if not shis:
            ng.append(f'第{n}問：図がない')
        for k in shis:
            jp = os.path.join(HS, 'format', 'data', code, f'{code}-Q{n:02d}-{k}.json')
            png = os.path.join(HS, 'out_claude', code, f'{code}-Q{n:02d}-{k}.png')
            if not os.path.exists(jp) or not os.path.exists(png):
                ng.append(f'第{n}問{k}：データか図がない'); continue
            d = json.load(open(jp, encoding='utf-8'))
            if all(r['ok'] for r in d['rows']):
                sei.add(k)
            if (d.get('hikkake') is None) != all(r['ok'] for r in d['rows']):
                ng.append(f'第{n}問{k}：ひっかけの型と枠の〇×が合わない')
            if norm(k[0]) not in norm(a['quote']):
                ng.append(f'第{n}問：問題文に肢{k}がない')
        # 正しいものの組合せ／誤っているものの組合せ
        if shis and all(len(x) == 1 and x in KANA for x in shis) and a['kumi'] and '組合せ' in a['seikai']:
            # 図の〇×は肢の文そのものの正誤。問い方（正しいもの／誤っているもの／できないもの…）で
            # 正解の組合せはそのものか、その残りになる。どちらでもなければ保留。
            if sei not in (a['kumi'], set(shis) - a['kumi']):
                horyu.append(f'第{n}問：図で正しい肢{sorted(sei)}が、記事の正解（{a["seikai"].strip("*")}）とも、その残りとも合わない')
                continue
            stem = next(l for l in a['quote'].split('\n') if l.startswith('>'))
            neg = sei != a['kumi']
            mm = re.search(r'うち[，,、](.*?)組合せ', stem)
            ask = mm.group(1) if mm else stem
            if neg != bool(re.search(r'誤っ|誤り|誤った|できない|ないもの|しないもの|要しない|必要がない|不要|でないもの', ask)):
                warn.append(f'第{n}問：問い方と照合の向きを目で確かめる（{"残り" if neg else "そのもの"}で一致）：{stem[:70]}')
        elif shis == list(KANA) and re.search(r'([0-9０-５])個', a['seikai']):
            cnt = int(norm(re.search(r'([0-9０-５])個', a['seikai']).group(1)))
            if cnt not in (len(sei), 5 - len(sei)):
                horyu.append(f'第{n}問：図で正しい肢{sorted(sei)}の数が、記事の正解（{a["seikai"].strip("*")}）と合わない')
                continue
        else:
            warn.append(f'第{n}問：組合せの形でないので正解との自動照合を省いた（{a["seikai"].strip("*")}）')
        title = f'【土地家屋調査士試験】{label} 第{n}問_並べ比べ図〜{a["fukudai"]}〜'
        figs = '\n\n'.join(
            f'### {midashi(k)}\n\n> 📷 **画像挿入：並べ比べ図（{label} 第{n}問 {k}）**（`{code}-Q{n:02d}-{k}.png`）'
            for k in shis)
        hos = f'\n\n{a["hosoku"]}' if a['hosoku'] else ''
        body = f"""## {title}

{a['shutsudai']}

{a['quote']}

---

{figs}

---

{a['seikai']}{hos}

各肢の理由を詳しく読みたい方は、{label} 第{n}問の全肢解説をどうぞ。

★（全肢解説の記事のリンク）

---

{USAGE}"""
        for w in NG_WORDS:
            if w in body.replace(a['quote'], ''):
                ng.append(f'第{n}問：本文に書かない語「{w}」')
        rel = os.path.relpath(arts[0], ROOT)
        memo = f"""# 投稿メモ（noteには貼らない）

- タイトル：{title}
- 公開：無料（`../00-kousei-an.md` の決定）
- 図：`note-unei/houteki-suiron/out_claude/{code}/` の `{code}-Q{n:02d}-ア.png`〜`{code}-Q{n:02d}-オ.png`（📷の位置に1枚ずつ。Instagram用の2枚は使わない）
- 使い方の記事（`../00-tsukaikata.md`）のnoteのリンクは全記事共通で本文に入っている
- 本文の★に、全肢解説（`{rel}`）のnoteのリンクを貼る
- このファイルは `src/gen_note.py` の生成物（手で直さない）

## 本文

{body}

---

**確認事項（noteには貼らない）**

- 問題文・正解の行・副題（{a['fsrc']}）は、年度別の解説記事 `{rel}` から写しました。
- 図の〇×から出した正しい肢と、記事の正解が一致することを機械で確かめました。正誤・結論は変えていません。
"""
        if code == 'R08':  # noqa
            memo += '- 正解番号は、年度別の解説記事と同じく予備校の解答速報による暫定のものです。法務省の公式の正答が公表されたら、照合してください。\n'
        out[n] = (title, memo)
    if ng:
        print('NG', len(ng)); print('\n'.join(ng)); sys.exit(1)
    od = os.path.join(HS, 'note-kiji', code); os.makedirs(od, exist_ok=True)
    for n, (t, m) in out.items():
        open(os.path.join(od, f'q{n:02d}.md'), 'w', encoding='utf-8').write(m)
    idx = [f'# 並べ比べ図のnote記事　{label}', '', '`src/gen_note.py` の生成物（手で直さない）。', '',
           '| 問 | タイトル | ファイル |', '|---|---|---|']
    idx += [f'| 第{n}問 | {t} | `q{n:02d}.md` |' for n, (t, _) in out.items()]
    open(os.path.join(od, 'README.md'), 'w', encoding='utf-8').write('\n'.join(idx) + '\n')
    print(f'{code}: NG 0件、{len(out)}本を書き出しました')
    for w in warn:
        print('  注意', w)
    for w in horyu:
        print('  保留（書き出さない）', w)
    return horyu


if __name__ == '__main__':
    for c in sys.argv[1:] or ['R08']:
        build(c)
