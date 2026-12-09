# 並べ比べ図・全文入り版の試作（令和8年度 第1問 イ）

2026-12-09、ユーザーとの試作で決めた「肢の全文」入りの形。採用が決まったら `src/gen_nendo.py` に入れて全肢に広げる（今は第1問イだけ）。

| ファイル | 中身 |
|---|---|
| `chatgpt_R08-Q01-イ_note.md` | ChatGPT用のプロンプト（note用 1080×1920）。試作を重ねた最後の版を保存したもの |
| `claude_render.py` | Claude（HTML＋Playwright）で描く版。書体・文字の大きさは先頭の CSS で調整する |
| `claude_R08-Q01-イ_note_v1.png` | Claudeで描いた1枚目（ChatGPT用プロンプトのpxをそのまま使った。文字が小さく細い） |
| `claude_R08-Q01-イ_note_v2.png` | 見やすさを上げた2枚目（文字を大きく太く、○×を図形で太く、語の切れ目で改行） |

## ChatGPTで文字の大きさが指定どおりにならない理由（調べた結果）
- ChatGPTの画像は 916×1717 で出てきて、1080×1920 にならない。px の数字はそもそも当てはまらない。
- 大きさは数字ではなく「その文字の役割」で決まる（見出し・帯は大きく描かれる）。横いっぱいの箱に1行・中央寄せ・赤・太字だと、箱を埋めるように文字が大きくなる。
- このため、文字の大きさを細かく決めたい図は Claude（HTML）で描く。

## Claude版の作り方
`python3 note-unei/houteki-suiron/shisaku-zenbun/claude_render.py`（Playwright と Noto Sans CJK JP、改行位置に `budoux` を使う）。

## 書体の比較（2026-12-09）
`python3 claude_render.py <書体>` で書体を変えて描く（noto / bizud / zenmaru / mplusr / klee）。書体のファイルは大きい（全部で約50MB）のでリポジトリには入れず、`fonts/<書体>/` に置く（ユーザーから受け取ったものはプロジェクトの共有フォルダ `houteki-suiron/fonts/` にある。どれも OFL）。
比較の画像：`font_hikaku_5.png`（5書体を並べたもの）、`font_hikaku_kakudai.png`（上半分を原寸で縦に並べたもの）。

## 2026-12-09 書体と列幅の決定
- 書体は **Noto Sans JP** を採用（5書体の比較から。ユーザー決定）。
- 「条文の言葉」「肢の言葉」の列は同じ幅に固定：`grid-template-columns:184px 352px 76px 352px`（行の内幅964px）。`1fr` だと長い語で片側が広がるため px で指定。列見出しにも同じ太さの透明な枠を付けて、見出しの中央を列の中央にそろえる。
