#!/usr/bin/env python3
"""並べ比べ図のnote記事（年度・問ごと）を作る。

形（2026-12-10 ユーザー決定）：タイトル → 使い方 → 問題文 → 図5枚 → 正解 → 全肢解説への誘導。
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
KANA = 'アイウエオ'
NG_WORDS = ['出題当時', '判決', '昭和', '演習', '回答した', '間違えた回数']

USAGE = """### この記事の使い方

択一式の肢は、条文の言葉を少しだけ入れ替えて作られています。期間を変える、主語を変える、条文にない「できない」を足す……。読み流すと、どこが変わったのか気づけません。

そこでこの記事では、1つの肢を**5つの枠**に分けて、左に条文（判例の考え方）、右に肢の言葉を並べた「並べ比べ図」で確かめます。

- **どんなとき**（どんな場面か）
- **誰が**（誰がするのか、誰の話か）
- **何を**（何を取得する・申請するのか）
- **いつまでに**（期間・期限・数字）
- **義務か**（しなければならない／できる／できない、という結論）

使い方は3つの手順です。

1. **先に自分で決める**：問題文を読んで、肢ごとに〇か×か、×ならどこがおかしいかを一言メモします。図には答えがそのまま出ているので、図を見る前に決めてください。
2. **図で確かめる**：図の右の列（肢の言葉）を、左の列（条文の言葉）と枠ごとに見比べます。枠が1つでも×（赤）なら、その肢は誤りです。赤い字が、すり替えられた言葉です。
3. **理由を突き合わせる**：自分のメモと、赤くなった枠が同じかを見ます。〇×が合っていても、理由の枠が違っていたら、その枠をもう一度確かめてください。

図の右の列に「（書かれていない）」とあるのは、肢がその枠に触れていないという意味です。触れていない枠は、正誤に関係しません。誤りの肢の図のいちばん下には、すり替えの種類（**ひっかけの型**）を1行で書いています。

※ 根拠の条文・判例は、令和8年時点の法令に基づいています。"""


def parse_article(path):
    s = open(path, encoding='utf-8').read()
    lines = s.split('\n')
    # 問題文の引用：出題年度の行の後、最初の --- まで
    i = next(k for k, l in enumerate(lines) if l.startswith('**出題年度'))
    j = next(k for k in range(i + 1, len(lines)) if lines[k].strip() == '---')
    quote = '\n'.join(lines[i + 1:j]).strip('\n')
    shutsudai = lines[i]
    m = re.search(r'^\*\*正解：(.+?)\*\*$', s, re.M)
    seikai = m.group(0)
    kumi = set(re.findall(r'[アイウエオ]', m.group(1).split('の組合せ')[0]))
    # 正解の後ろの補足表示（あれば）
    after = s[m.end():].split('\n---')[0]
    hosoku = '\n'.join(l for l in after.split('\n') if l.startswith('※法令の変更')).strip()
    # 副題：見出し画像プロンプトの Line 1・Line 2 の次の行
    l1 = l2 = None
    for k, l in enumerate(lines):
        if l1 is None and 'Line 1 ' in l:
            l1 = lines[k + 1].strip()
        elif l1 is not None and l2 is None and l.startswith('Line 2'):
            l2 = lines[k + 1].strip()
            break
    return dict(quote=quote, shutsudai=shutsudai, seikai=seikai, kumi=kumi,
                hosoku=hosoku, fukudai=(l1 or '') + (l2 or ''))


def build(code):
    label, adir = NENDO[code]
    ng, out = [], {}
    for n in range(1, 21):
        arts = glob.glob(os.path.join(ROOT, 'note-articles', adir, f'q{n:02d}-*.md'))
        if len(arts) != 1:
            ng.append(f'第{n}問：解説記事が{len(arts)}本'); continue
        a = parse_article(arts[0])
        if not a['quote'].startswith('>'):
            ng.append(f'第{n}問：問題文の引用が見つからない')
        if not a['fukudai'].endswith('？'):
            ng.append(f'第{n}問：副題が問いかけの形でない（{a["fukudai"]}）')
        sei = set()
        for k in KANA:
            jp = os.path.join(HS, 'format', 'data', code, f'{code}-Q{n:02d}-{k}.json')
            png = os.path.join(HS, 'out_claude', code, f'{code}-Q{n:02d}-{k}.png')
            if not os.path.exists(jp) or not os.path.exists(png):
                ng.append(f'第{n}問{k}：データか図がない'); continue
            d = json.load(open(jp, encoding='utf-8'))
            if all(r['ok'] for r in d['rows']):
                sei.add(k)
            if (d.get('hikkake') is None) != all(r['ok'] for r in d['rows']):
                ng.append(f'第{n}問{k}：ひっかけの型と枠の〇×が合わない')
            if k not in a['quote']:
                ng.append(f'第{n}問：問題文に肢{k}がない')
        # 正しいものの組合せ／誤っているものの組合せ
        ayamari = '誤っているもの' in a['quote']
        want = (set(KANA) - a['kumi']) if ayamari else a['kumi']
        if sei != want:
            ng.append(f'第{n}問：図の正しい肢{sorted(sei)}と記事の正解{sorted(want)}が合わない')
        title = f'【土地家屋調査士試験】{label} 第{n}問_並べ比べ図〜{a["fukudai"]}〜'
        figs = '\n\n'.join(
            f'### {k}\n\n> 📷 **画像挿入：並べ比べ図（{label} 第{n}問 {k}）**（`{code}-Q{n:02d}-{k}.png`）'
            for k in KANA)
        hos = f'\n\n{a["hosoku"]}' if a['hosoku'] else ''
        body = f"""## {title}

{a['shutsudai']}

{USAGE}

---

{a['quote']}

---

{figs}

---

{a['seikai']}{hos}

各肢の理由を詳しく読みたい方は、{label} 第{n}問の全肢解説をどうぞ。
★（全肢解説の記事のリンク）"""
        for w in NG_WORDS:
            if w in body.replace(a['quote'], ''):
                ng.append(f'第{n}問：本文に書かない語「{w}」')
        rel = os.path.relpath(arts[0], ROOT)
        memo = f"""# 投稿メモ（noteには貼らない）

- タイトル：{title}
- 公開：無料（`../00-kousei-an.md` の決定）
- 図：`note-unei/houteki-suiron/out_claude/{code}/` の `{code}-Q{n:02d}-ア.png`〜`{code}-Q{n:02d}-オ.png`（📷の位置に1枚ずつ。Instagram用の2枚は使わない）
- 本文の★に、全肢解説（`{rel}`）のnoteのリンクを貼る
- このファイルは `src/gen_note.py` の生成物（手で直さない）

## 本文

{body}

---

**確認事項（noteには貼らない）**

- 問題文・正解の行・副題（見出し画像の問いかけ）は、年度別の解説記事 `{rel}` から写しました。
- 図の〇×から出した正しい肢と、記事の正解が一致することを機械で確かめました。正誤・結論は変えていません。
"""
        if code == 'R08':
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


if __name__ == '__main__':
    for c in sys.argv[1:] or ['R08']:
        build(c)
