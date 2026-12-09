# 令和8年度 第21問（土地） 計算編　K点の出し方 学習まんがの画像プロンプト

記事：`r8-q21-k-manga.md`。問題データ：`note-articles-Kijyutsu/manga/data/R8-Q21.json`（座標・答えはここから。原作の照合スクリプトと同じ値）。全16ページ、1ページ＝1枚（1024×1536）。
はめ込み方式：図・計算式・数・電卓のキーと表示は、Claude が作った正確な画像（`fig/`）。画像生成AIには白い枠を空けさせ、生成後に `tools/gakushu_manga/paste_fig.py` で貼る（吹き出し・ナレーションには数字も式も入れていない）。

ChatGPT・Codexには、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。「鳥が先生、女性が生徒です。名前は画像に書かないでください」と添えてから、1ページずつ貼る。2ページ目からは同じチャットで続ける。

ファイル名：`記述式漫画_R8-Q21-K_p01.png`〜`_p16.png`、見出し画像 `記述式漫画_R8-Q21-K_見出し_note.png`／`_見出し_IG.png`。

## 差し込む図（Claudeが作った正確な図。描き直させない）

| ページ | 図のファイル | 置く枠（x, y, 幅, 高さ px） | URL |
|---|---|---|---|
| 2 | `R8-Q21-K_mondai.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_mondai.png |
| 3 | `R8-Q21-K_b_chakugan1.png` | 40, 84, 944, 818 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_chakugan1.png |
| 4 | `R8-Q21-K_b_chakugan2.png` | 40, 84, 944, 691 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_chakugan2.png |
| 5 | `R8-Q21-K_b_tsumazuki_L.png` | 40, 326, 944, 448 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_tsumazuki_L.png |
| 6 | `R8-Q21-K_L.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_L.png |
| 6 | `R8-Q21-K_b_L.png` | 40, 793, 944, 467 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_L.png |
| 7 | `R8-Q21-K_b_tsumazuki_K.png` | 40, 326, 944, 615 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_tsumazuki_K.png |
| 8 | `R8-Q21-K_zentai.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_zentai.png |
| 8 | `R8-Q21-K_b_zentai.png` | 40, 793, 944, 344 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_zentai.png |
| 9 | `R8-Q21-K_houkou_a.png` | 40, 84, 448, 314 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_a.png |
| 9 | `R8-Q21-K_houkou_b.png` | 536, 84, 448, 314 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_b.png |
| 9 | `R8-Q21-K_b_houkou.png` | 40, 446, 944, 476 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_houkou.png |
| 10 | `R8-Q21-K_b_tan.png` | 40, 84, 944, 781 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_tan.png |
| 11 | `R8-Q21-K_b_shiki.png` | 40, 84, 944, 644 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_shiki.png |
| 12 | `R8-Q21-K_b_x.png` | 40, 84, 944, 688 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_x.png |
| 13 | `R8-Q21-K_b_y.png` | 40, 84, 944, 738 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_y.png |
| 14 | `R8-Q21-K_kotae.png` | 40, 436, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_kotae.png |
| 14 | `R8-Q21-K_b_kensan.png` | 40, 1145, 944, 351 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_kensan.png |
| 15 | `R8-Q21-K_b_tejun.png` | 40, 40, 944, 960 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_tejun.png |
| 16 | `R8-Q21-K_matome.png` | 40, 40, 944, 836 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_matome.png |
| 別解8 | `R8-Q21-K_b_betsu1.png` | 40, 84, 944, 470 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_betsu1.png |
| 別解9 | `R8-Q21-K_hojosen.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_hojosen.png |
| 別解9 | `R8-Q21-K_b_betsu2.png` | 40, 793, 944, 344 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_betsu2.png |
| 別解10 | `R8-Q21-K_b_betsu3.png` | 40, 84, 944, 818 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_betsu3.png |
| 別解11 | `R8-Q21-K_b_betsu4.png` | 40, 84, 944, 772 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_betsu4.png |
| 別解12 | `R8-Q21-K_b_betsu5.png` | 40, 84, 944, 561 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_betsu5.png |
| 電卓版2 | `R8-Q21-K_b_dk1.png` | 40, 40, 944, 457 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk1.png |
| 電卓版2 | `R8-Q21-K_dk_kioku.png` | 40, 545, 944, 355 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_kioku.png |
| 電卓版3 | `R8-Q21-K_b_dk2.png` | 40, 40, 944, 438 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk2.png |
| 電卓版3 | `R8-Q21-K_dk_L.png` | 40, 526, 944, 474 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_L.png |
| 電卓版4 | `R8-Q21-K_b_dk3a.png` | 40, 40, 944, 457 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk3a.png |
| 電卓版4 | `R8-Q21-K_b_dk3b.png` | 40, 545, 944, 296 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk3b.png |
| 電卓版5 | `R8-Q21-K_b_dk4.png` | 40, 40, 944, 329 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk4.png |
| 電卓版5 | `R8-Q21-K_dk_a.png` | 40, 417, 944, 279 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_a.png |
| 電卓版6 | `R8-Q21-K_b_dk5.png` | 40, 40, 944, 426 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk5.png |
| 電卓版6 | `R8-Q21-K_dk_b.png` | 40, 514, 944, 279 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_b.png |
| 電卓版7 | `R8-Q21-K_b_dk6.png` | 40, 40, 944, 329 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk6.png |
| 電卓版7 | `R8-Q21-K_dk_bunshi.png` | 40, 417, 944, 279 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_bunshi.png |
| 電卓版8 | `R8-Q21-K_b_dk7.png` | 40, 40, 944, 426 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk7.png |
| 電卓版8 | `R8-Q21-K_dk_waru.png` | 40, 514, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_waru.png |
| 電卓版9 | `R8-Q21-K_b_dk8.png` | 40, 40, 944, 457 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk8.png |
| 電卓版9 | `R8-Q21-K_dk_jitsubu_x.png` | 40, 545, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_jitsubu_x.png |
| 電卓版10 | `R8-Q21-K_b_dk9.png` | 40, 40, 944, 457 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk9.png |
| 電卓版10 | `R8-Q21-K_dk_kake.png` | 40, 545, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_kake.png |
| 電卓版11 | `R8-Q21-K_dk_jitsubu_y.png` | 40, 84, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_jitsubu_y.png |
| 電卓版11 | `R8-Q21-K_b_dk10.png` | 40, 349, 944, 296 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk10.png |
| 電卓版12 | `R8-Q21-K_b_dk_tsumazuki.png` | 40, 326, 944, 583 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_b_dk_tsumazuki.png |
| 電卓版13 | `R8-Q21-K_dk_matome.png` | 40, 40, 944, 766 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_matome.png |

図の枠は白いまま空けさせる（画像生成AIに図・式・数を描かせない）。生成したら必ず `tools/gakushu_manga/paste_fig.py` で正確な図を枠に貼る。

## 1ページ目：扉：K点を求める

ねらい：問いを1枚の絵で見せ、生徒が自信満々で罠に向かう姿で興味を引く。

```
Draw page 1 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): Title page. The student sits at a study desk holding a big question card, smiling confidently. The bird teacher peeks in from the right edge with narrowed eyes. Large title lettering at the top in dark navy with the key word on a yellow highlighter band; the question is written on the card.
      panel position (page pixels): x 24–1000, y 24–1276
      characters: student at center-left (large), teacher peeking from the right edge
      words inside the drawing (exactly these, nothing else): 「K点を求める」、「K点の座標を求めなさい」
PANEL 2 (row 2, full width): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      panel position (page pixels): x 24–1000, y 1292–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「K点の座標を探します！」
      - speech bubble from the TEACHER (tail points at the teacher): 「……どこにも書いてないわよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 2ページ目：図で見る：K点とL点はどこ？

ねらい：問題の図（正確な図）で、座標のある点と、座標が省略されたK点・L点を見分ける。

```
Draw page 2 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_mondai.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–761
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_mondai.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「甲土地と乙土地」
PANEL 2 (row 2, full width): The teacher points up at the figure with one wing; the student leans in.
      panel position (page pixels): x 24–1000, y 777–1276
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「黒丸は座標がある点。赤い白丸は？」
      - speech bubble from the STUDENT (tail points at the student): 「KとL。座標が省略されてます」
PANEL 3 (row 3, full width): The student scratches her head, puzzled.
      panel position (page pixels): x 24–1000, y 1292–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「どこから手をつければ……」
      - speech bubble from the TEACHER (tail points at the teacher): 「決め方は必ず注にあるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 3ページ目：着眼点①：注の文を図形の言葉に訳す

ねらい：調査図素図の注4を、日本語のまま眺めずに図形の言葉に訳すと「2直線の交点」になることをつかむ。

```
Draw page 3 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_chakugan1.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–918
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x818 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_chakugan1.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「注の文を図形の言葉に訳す」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 934–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「直線上が二つ……交点だ！」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。訳せば型が見えるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 4ページ目：着眼点②：条件を2つ数え、芋づるでたどる

ねらい：点は条件2つで決まること、条件に座標のない点が混ざれば先に出すこと（芋づる）を見せ、計算の順番を決める。

```
Draw page 4 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_chakugan2.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–791
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x691 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_chakugan2.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「条件を数えて、芋づるでたどる」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 807–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「Lの座標がない！先にLだ」
      - speech bubble from the TEACHER (tail points at the teacher): 「余白に矢印で書いておくの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 5ページ目：つまずき：L点の向き

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 5 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_tsumazuki_L.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 4 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, left half): The student points at the question card confidently.
      panel position (page pixels): x 24–504, y 24–294
      characters: student only
      - speech bubble from the STUDENT (tail points at the student): 「Hから斜めに進みます！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–790
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x448 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_tsumazuki_L.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 806–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「注を読んで。どこから、どの向き？」
      - speech bubble from the STUDENT (tail points at the student): 「Mから、X軸方向……真北！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 6ページ目：L点：Mから真北に6.05m

ねらい：LのX座標を先に決め、そのX座標になるHI上の点としてLを出す。

```
Draw page 6 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_L.png」、「R8-Q21-K_b_L.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–761
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_L.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「HI上で、Mの真北の点がL」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 777–1276
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x467 pixels with its top-left corner at x=40, y=793 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_L.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student points up at the figure; the teacher nods.
      panel position (page pixels): x 24–1000, y 1292–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「Mの真北だから、Yが同じ！」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。Y座標はMと同じね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 7ページ目：つまずき：ほとんど真南

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 7 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_tsumazuki_K.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 4 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, left half): The student points at the question card confidently.
      panel position (page pixels): x 24–504, y 24–294
      characters: student only
      - speech bubble from the STUDENT (tail points at the student): 「Jの真南でDIと交わる点！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–957
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x615 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_tsumazuki_K.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 973–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「LとJの差を見て。本当に真南？」
      - speech bubble from the STUDENT (tail points at the student): 「少し傾いてる……」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 8ページ目：交点①：全体像

ねらい：交点を出す道すじ（方向角 → tan ＋ i → X → Y → 確かめ）を、計算に入る前に見せる。

```
Draw page 8 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_zentai.png」、「R8-Q21-K_b_zentai.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–761
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_zentai.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「直線JLと直線DIが交わる点がK」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 777–1153
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x344 pixels with its top-left corner at x=40, y=793 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_zentai.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student points up at the figure; the teacher nods.
      panel position (page pixels): x 24–1000, y 1169–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「求めるのはXとYの二つ」
      - speech bubble from the TEACHER (tail points at the teacher): 「だから線の式も二本使うの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 9ページ目：交点②：2本の向きを方向角で表す

ねらい：直線JLと直線DIを「通る点と方向角」で表す。方向角は北（X軸）から時計回り。

```
Draw page 9 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_houkou_a.png」、「R8-Q21-K_houkou_b.png」、「R8-Q21-K_b_houkou.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 4 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, left half): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–504, y 24–414
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 448x314 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_houkou_a.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「J→Lの向きがα」
PANEL 2 (row 1, right half): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 520–1000, y 24–414
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 448x314 pixels with its top-left corner at x=536, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_houkou_b.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「D→Iの向きがβ」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 430–938
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x476 pixels with its top-left corner at x=40, y=446 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_houkou.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The student points at the figures; the teacher nods.
      panel position (page pixels): x 24–1000, y 954–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「マイナスの角でもいいの？」
      - speech bubble from the TEACHER (tail points at the teacher): 「ひと回り足した向きと同じよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 10ページ目：交点③：方向角を tan ＋ i に直す

ねらい：方向角を tan(方向角) ＋ i に直し、tan は Yの差 ÷ Xの差で検算できることを見せる。

```
Draw page 10 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_tan.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–881
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x781 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_tan.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「方向角を傾きに直す」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 897–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「傾きは引き算と割り算で確かめられる！」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。だから検算が楽なの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 11ページ目：交点④：直線の式から X の式へ

ねらい：直線の式を2本書き、Y を消して X の式を作る。点に tan ＋ i を掛けると右辺が実部に出ることを見せる。

```
Draw page 11 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_shiki.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–744
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x644 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_shiki.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「直線の式からXの式へ」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 760–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「点に掛けるだけで右辺が出る！」
      - speech bubble from the TEACHER (tail points at the teacher): 「だから i を足しておくの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 12ページ目：交点⑤：X を電卓で出す

ねらい：X の式を分数の形と「入力 → 表示」の3行で示し、最後に実部を取る。

```
Draw page 12 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_x.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–788
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x688 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_x.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「Xを電卓で出す」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 804–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「虚部は使わず、実部がX」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。分数ひとつで済むの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 13ページ目：交点⑥：Y を計算してK点

ねらい：求めた X を、傾きの小さい直線JLの式に入れて Y を出し、四捨五入してK点にする。

```
Draw page 13 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_y.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–838
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x738 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_y.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「YからK点へ」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 854–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「K点の座標が出た！」
      - speech bubble from the TEACHER (tail points at the teacher): 「注のとおり四捨五入ね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 14ページ目：答えの図：K点を確かめる

ねらい：求めたK点を正確な図で確かめ、t（線分の内側か）とDI上の検算で安心して書けることを見せる。

```
Draw page 14 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_kotae.png」、「R8-Q21-K_b_kensan.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): The student compares two cards; the teacher nods.
      panel position (page pixels): x 24–1000, y 24–360
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「真南の点より、だいぶ北！」
      - speech bubble from the TEACHER (tail points at the teacher): 「ほとんど、ではだめなのよ」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 376–1113
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=436 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_kotae.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「求めたK点を図で確かめる」
PANEL 3 (row 3, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 1129–1512
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x351 pixels with its top-left corner at x=40, y=1145 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_kensan.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 15ページ目：本番で手が止まったら

ねらい：初めて見る形でも手が動く6つの手順と、3分で浮かばなければ続けるか移るかを決めることを見せる。

```
Draw page 15 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_tejun.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–1016
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x960 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_tejun.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 1032–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「三分考えて浮かばなかったら？」
      - speech bubble from the TEACHER (tail points at the teacher): 「続けるか移るか、その場で決めて」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 16ページ目：まとめ：K点のポイント

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 16 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_matome.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–892
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x836 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_matome.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      panel position (page pixels): x 24–1000, y 908–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「注を訳せば型が見える！」
      - speech bubble from the TEACHER (tail points at the teacher): 「本番もまず注を抜き出すのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

# 別解：補助線と三角形の面積の比で t を出す

別解の版は全15ページ。本文の8〜13ページ目（交点の全体像と、方向角・tan ＋ i の計算）を、直線DIを延ばしてJ・Lから垂線を下ろし、高さの比（三角形の面積の比）で K ＝ J ＋ (L − J) × t の t を出す5ページ（別解の版の8〜12ページ目）に差し替えた版。1〜7ページ目は本文の1〜7ページ目、13〜15ページ目は本文の14〜16ページ目と同じ画像を使う。式を忘れても補助線1本で作り直せる。

別解のページ（8・9・10・11・12ページ目。番号は別解の版の中の番号）。ファイル名は `記述式漫画_R8-Q21-K_別解_p08.png` の形。

## 別解 8ページ目：別解①：K ＝ J ＋ t × (L − J)

ねらい：KをJからLへ t だけ進んだ点と考え、t を出せばよいことをつかむ。

```
Draw page 8 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_betsu1.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–570
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x470 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_betsu1.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「KはJからLへ進んだ途中の点」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 586–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「tさえ分かればKが出る？」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。補助線で作るの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 別解 9ページ目：別解②：直線DIへの垂線を引く

ねらい：直線DIを延ばし、JとLから垂線を下ろすと、JK：KL が高さの比になることを見せる。

```
Draw page 9 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_hojosen.png」、「R8-Q21-K_b_betsu2.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–761
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_hojosen.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「DIを延ばしてJ・Lから垂線」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 777–1153
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x344 pixels with its top-left corner at x=40, y=793 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_betsu2.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student points up at the figure; the teacher nods.
      panel position (page pixels): x 24–1000, y 1169–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「高さはどう出すの？」
      - speech bubble from the TEACHER (tail points at the teacher): 「三角形の面積で比べるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 別解 10ページ目：別解③：高さの比は面積の比

ねらい：底辺が同じDIなら面積の比は高さの比。面積の2倍を Conjg の積の i の係数で出す。

```
Draw page 10 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_betsu3.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–918
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x818 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_betsu3.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「底辺が同じなら、面積の比は高さの比」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 934–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「符号が逆。JとLは反対側」
      - speech bubble from the TEACHER (tail points at the teacher): 「だからJLはDIをまたぐの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 別解 11ページ目：別解④：t を出してK点

ねらい：大きさの比で t を作り、K ＝ J ＋ (L − J) × t でK点を出す。

```
Draw page 11 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_betsu4.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–872
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x772 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_betsu4.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「比から t を作ってK点へ」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 888–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「本文と同じK点！」
      - speech bubble from the TEACHER (tail points at the teacher): 「四捨五入すれば同じね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 別解 12ページ目：別解⑤：交点の式とのつながり

ねらい：分母の 88.9943 が交点の式 Conjg(L − J) × (I − D) の i の係数と同じで、交点の式は高さの比を1行にしたものだと見せる。

```
Draw page 12 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_betsu5.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–661
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x561 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_betsu5.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「交点の式は、高さの比を一行にしたもの」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 677–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「式を忘れても作り直せる！」
      - speech bubble from the TEACHER (tail points at the teacher): 「補助線と面積の比でね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

# 電卓版：L点とK点を電卓（F-789SG）で出す

電卓版は全13ページの単独で読む版。本文と同じ式（L点は比、K点は点と方向角・tan ＋ i）を、記述式の記事と同じ関数電卓（キヤノン F-789SG。複素数モード、角度は度）のキー・画面の式・表示で見せる。キーと画面の図は、Claude が式を計算し直して作った正確な図。

電卓版のページ（1・2・3・4・5・6・7・8・9・10・11・12・13ページ目。番号は電卓版の版の中の番号）。ファイル名は `記述式漫画_R8-Q21-K_電卓版_p01.png` の形。

## 電卓版 1ページ目：扉：電卓でK点を出す

ねらい：問いを1枚の絵で見せ、生徒が自信満々で罠に向かう姿で興味を引く。

```
Draw page 1 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): Title page. The student sits at a study desk holding a big question card, smiling confidently. The bird teacher peeks in from the right edge with narrowed eyes. Large title lettering at the top in dark navy with the key word on a yellow highlighter band; the question is written on the card.
      panel position (page pixels): x 24–1000, y 24–1276
      characters: student at center-left (large), teacher peeking from the right edge
      words inside the drawing (exactly these, nothing else): 「電卓でK点を出す」、「L点とK点を、キーを押す順で」
PANEL 2 (row 2, full width): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      panel position (page pixels): x 24–1000, y 1292–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「K点も電卓で一気に！」
      - speech bubble from the TEACHER (tail points at the teacher): 「押す順、言えるかしら？」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 2ページ目：電卓①：4つの点を記憶

ねらい：複素数モード・角度は度にして、H・I・D・J を A・C・D・F に記憶する。

```
Draw page 2 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk1.png」、「R8-Q21-K_dk_kioku.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–513
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x457 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk1.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 529–916
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x355 pixels with its top-left corner at x=40, y=545 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_kioku.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 932–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「JはFに入れるのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「Jのキーはないからよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 3ページ目：電卓②：L点を出して記憶

ねらい：L ＝ H ＋ (I − H) × 6.05 ÷ 12.48 を押し、四捨五入した値を打ち直して B に記憶する。

```
Draw page 3 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk2.png」、「R8-Q21-K_dk_L.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–494
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x438 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk2.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 510–1016
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x474 pixels with its top-left corner at x=40, y=526 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_L.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 1032–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「丸めた値を記憶するのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「答えと同じ値で続けるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 4ページ目：電卓③：計算の道すじと記憶の使い道

ねらい：このあとの式と、記憶 X・Y・E に何を入れるかを先に見せる（記憶の X は座標の X ではない）。

```
Draw page 4 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk3a.png」、「R8-Q21-K_b_dk3b.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–513
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x457 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk3a.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 529–857
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x296 pixels with its top-left corner at x=40, y=545 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk3b.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student points at the formulas; the teacher raises one wing in warning.
      panel position (page pixels): x 24–1000, y 873–1513
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「式の文字がそのままキー！」
      - speech bubble from the TEACHER (tail points at the teacher): 「記憶のXは座標のXじゃないわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 5ページ目：電卓④：a を X に記憶

ねらい：α を arg で出し、tan ＋ i にして記憶 X に入れる。かっこを2つ閉じる。

```
Draw page 5 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk4.png」、「R8-Q21-K_dk_a.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–385
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x329 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk4.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 401–712
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x279 pixels with its top-left corner at x=40, y=417 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_a.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 728–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「閉じかっこを二つ押すのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「関数二つ分よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 6ページ目：電卓⑤：b を Y に記憶

ねらい：β も同じ手順で tan ＋ i にして記憶 Y に入れる。

```
Draw page 6 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk5.png」、「R8-Q21-K_dk_b.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–482
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x426 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk5.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 498–809
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x279 pixels with its top-left corner at x=40, y=514 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_b.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 825–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「bも同じ手順ね」
      - speech bubble from the TEACHER (tail points at the teacher): 「本文の検算と同じ数になるわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 7ページ目：電卓⑥：分子 F × X − D × Y

ねらい：分子 J × a − D × b を、記憶の文字のまま押す。

```
Draw page 7 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk6.png」、「R8-Q21-K_dk_bunshi.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–385
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x329 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk6.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 401–712
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x279 pixels with its top-left corner at x=40, y=417 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_bunshi.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 728–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「式のとおりに押すだけ」
      - speech bubble from the TEACHER (tail points at the teacher): 「掛け算が先。かっこは要らないわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 8ページ目：電卓⑦：(X − Y) で割る

ねらい：答えが出たまま ÷ を押すと Ans に続けて計算できることと、(X − Y) のかっこを見せる。

```
Draw page 8 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk7.png」、「R8-Q21-K_dk_waru.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–482
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x426 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk7.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 498–747
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x217 pixels with its top-left corner at x=40, y=514 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_waru.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 763–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「かっこは必ず付けるのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「付けないと別の計算になるわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 9ページ目：電卓⑧：実部を E に記憶

ねらい：Real（実部）で交点の X 座標を取り出し、記憶 E に入れる。

```
Draw page 9 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk8.png」、「R8-Q21-K_dk_jitsubu_x.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–513
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x457 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk8.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 529–778
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x217 pixels with its top-left corner at x=40, y=545 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_jitsubu_x.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 794–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「Eに入れておくのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「次のYで使うのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 10ページ目：電卓⑨：(E − F) × X

ねらい：交点の Y は、傾きの小さい JL の線から (E − J) × a で出す。

```
Draw page 10 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk9.png」、「R8-Q21-K_dk_kake.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–513
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x457 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk9.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 529–778
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x217 pixels with its top-left corner at x=40, y=545 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_kake.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student presses keys on a scientific calculator; the teacher watches and nods.
      panel position (page pixels): x 24–1000, y 794–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「虚部は使わない？」
      - speech bubble from the TEACHER (tail points at the teacher): 「使わないわ。実部だけ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 11ページ目：電卓⑩：実部が Y、K点が出る

ねらい：Real で交点の Y 座標を取り出し、小数第3位を四捨五入してK点にする。

```
Draw page 11 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_dk_jitsubu_y.png」、「R8-Q21-K_b_dk10.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 3 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–317
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x217 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_jitsubu_y.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「実部が交点のY座標」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 333–661
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x296 pixels with its top-left corner at x=40, y=349 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk10.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student cheers with the calculator raised; the teacher smiles.
      panel position (page pixels): x 24–1000, y 677–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「K点が出た！」
      - speech bubble from the TEACHER (tail points at the teacher): 「本文の答えと同じね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 12ページ目：つまずき：記憶のXと座標のX

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 12 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_b_dk_tsumazuki.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 4 panels in 3 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, left half): The student points at the question card confidently.
      panel position (page pixels): x 24–504, y 24–294
      characters: student only
      - speech bubble from the STUDENT (tail points at the student): 「記憶のXに交点のXを入れる？」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–925
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x583 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_b_dk_tsumazuki.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 941–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「記憶のXには何を入れた？」
      - speech bubble from the STUDENT (tail points at the student): 「aでした！座標じゃない」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 電卓版 13ページ目：まとめ：電卓でK点を出す順

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 13 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-K_dk_matome.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. 2 panels in 2 rows. Each panel's exact position is given in page pixels; keep those borders. Inside a panel with a paste-in rectangle, draw nothing but a plain white background.

## 3. Panels
PANEL 1 (row 1, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 24–822
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x766 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-K_dk_matome.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      panel position (page pixels): x 24–1000, y 838–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「キーの順が言える！」
      - speech bubble from the TEACHER (tail points at the teacher): 「本番もこの順よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 見出し画像（note用 1280×670）

```
Create a landscape note.com header image for a Japanese educational comic article, exactly 1280x670 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「記述式　漫画で解説」; line 2 large, the key word in reddish orange 「令和8年度 第21問 K点」; subtitle in a light-blue rounded band 「K点は2直線の交点」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a land survey map with two straight boundary lines crossing, boundary stakes, and a calculator on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```

## 見出し画像（Instagram用 1080×1440）

```
Create a portrait Instagram (3:4) header image for a Japanese educational comic article, exactly 1080x1440 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「記述式　漫画で解説」; line 2 large, the key word in reddish orange 「令和8年度 第21問 K点」; subtitle in a light-blue rounded band 「K点は2直線の交点」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a land survey map with two straight boundary lines crossing, boundary stakes, and a calculator on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```
