# 令和8年度 第21問（土地） 全体像編　何がいつ起き、何の登記をするか 学習まんがの画像プロンプト

記事：`r8-q21-zentai-manga.md`。問題データ：`note-articles-Kijyutsu/manga/data/R8-Q21.json`（座標・答えはここから。原作の照合スクリプトと同じ値）。全15ページ、1ページ＝1枚（1024×1536）。
はめ込み方式：図・計算式・数・電卓のキーと表示は、Claude が作った正確な画像（`fig/`）。画像生成AIには白い枠を空けさせ、生成後に `tools/gakushu_manga/paste_fig.py` で貼る（吹き出し・ナレーションには数字も式も入れていない）。

ChatGPT・Codexには、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。「鳥が先生、女性が生徒です。名前は画像に書かないでください」と添えてから、1ページずつ貼る。2ページ目からは同じチャットで続ける。

ファイル名：`記述式漫画_R8-Q21-Z_p01.png`〜`_p15.png`、見出し画像 `記述式漫画_R8-Q21-Z_見出し_note.png`／`_見出し_IG.png`。

## 差し込む図（Claudeが作った正確な図。描き直させない）

| ページ | 図のファイル | 置く枠（x, y, 幅, 高さ px） | URL |
|---|---|---|---|
| 2 | `R8-Q21-Z_zentai.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_zentai.png |
| 3 | `R8-Q21-Z_b_tochi.png` | 40, 84, 944, 544 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_tochi.png |
| 4 | `R8-Q21-Z_b_jikei1.png` | 40, 84, 944, 586 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_jikei1.png |
| 5 | `R8-Q21-Z_b_jikei2.png` | 40, 84, 944, 440 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_jikei2.png |
| 6 | `R8-Q21-Z_b_toi.png` | 40, 84, 944, 750 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_toi.png |
| 7 | `R8-Q21-Z_b_zahyou.png` | 40, 84, 944, 747 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_zahyou.png |
| 8 | `R8-Q21-Z_b_chuu1.png` | 40, 40, 944, 426 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_chuu1.png |
| 8 | `R8-Q21-Z_b_chuu2.png` | 40, 514, 944, 657 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_chuu2.png |
| 9 | `R8-Q21-Z_b_tsumazuki_ken.png` | 40, 326, 944, 484 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_tsumazuki_ken.png |
| 10 | `R8-Q21-Z_touki1.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_touki1.png |
| 10 | `R8-Q21-Z_b_touki1.png` | 40, 793, 944, 283 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_touki1.png |
| 11 | `R8-Q21-Z_b_tsumazuki_chimoku.png` | 40, 326, 944, 674 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_tsumazuki_chimoku.png |
| 12 | `R8-Q21-Z_zu_8gatsu.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_zu_8gatsu.png |
| 12 | `R8-Q21-Z_b_c_matanai.png` | 40, 793, 944, 314 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_c_matanai.png |
| 13 | `R8-Q21-Z_b_tsumazuki_hissuu.png` | 40, 326, 944, 592 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_tsumazuki_hissuu.png |
| 14 | `R8-Q21-Z_touki2.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_touki2.png |
| 14 | `R8-Q21-Z_b_touki2.png` | 40, 793, 944, 417 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_b_touki2.png |
| 15 | `R8-Q21-Z_matome.png` | 40, 40, 944, 734 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-Z_matome.png |

図の枠は白いまま空けさせる（画像生成AIに図・式・数を描かせない）。生成したら必ず `tools/gakushu_manga/paste_fig.py` で正確な図を枠に貼る。

## 1ページ目：扉：全体を整理する

ねらい：問いを1枚の絵で見せ、生徒が自信満々で罠に向かう姿で興味を引く。

```
Draw page 1 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      words inside the drawing (exactly these, nothing else): 「全体を整理する」、「電卓の前に、何がいつ起きたか」
PANEL 2 (row 2, full width): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      panel position (page pixels): x 24–1000, y 1292–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「すぐ座標を計算します！」
      - speech bubble from the TEACHER (tail points at the teacher): 「先に並べるものがあるわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 2ページ目：図で見る：甲土地と乙土地

ねらい：北を上にして座標どおりに描き直すと、く字の筆界と、売る部分の形が見える。

```
Draw page 2 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_zentai.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_zentai.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「北を上にして座標どおりに」
PANEL 2 (row 2, full width): The teacher points up at the figure with one wing; the student leans in, eyes wide.
      panel position (page pixels): x 24–1000, y 777–1276
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「西が甲土地、東が乙土地」
      - speech bubble from the STUDENT (tail points at the student): 「間の筆界が「く」の字！」
PANEL 3 (row 3, full width): The student traces the bold line in the air; the teacher nods.
      panel position (page pixels): x 24–1000, y 1292–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「売るのは、太い線より東ですね」
      - speech bubble from the TEACHER (tail points at the teacher): 「とがった先を切り落とす線よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 3ページ目：土地の登記記録

ねらい：本件の2筆を、地番・地目・地積・使い方で押さえる。乙土地の家庭菜園は、あとの合筆の制限で効く。

```
Draw page 3 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_tochi.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–644
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x544 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_tochi.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「本件の二筆」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 660–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「乙土地は家庭菜園なんですね」
      - speech bubble from the TEACHER (tail points at the teacher): 「登記記録の地目も見ておくの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 4ページ目：時系列①：相続から表題登記まで

ねらい：持分の取得と住所の変更が、あとの申請書（記号欄・申請人の住所）につながることを予告する。

```
Draw page 4 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_jikei1.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–686
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x586 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_jikei1.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「相続から表題登記まで」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 702–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「持分を二回で取ったんですね」
      - speech bubble from the TEACHER (tail points at the teacher): 「申請書の記号欄で効くわよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 5ページ目：時系列②：売買から二つの登記まで

ねらい：売買契約のあとに登記が2回あり、その間にC点の筆界が決まることを見せる。

```
Draw page 5 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_jikei2.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–540
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x440 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_jikei2.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「売買から二つの登記まで」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 556–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「登記が二回もある！」
      - speech bubble from the TEACHER (tail points at the teacher): 「間にC点の話が挟まるのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 6ページ目：設問との対応

ねらい：問1〜問5が、1本の時系列のどこに当たるかを先に決める。

```
Draw page 6 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_toi.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–850
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x750 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_toi.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「設問と時系列をつなぐ」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 866–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「問二と問三は最初の登記！」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。並べれば迷わないの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 7ページ目：座標の一覧を眺める

ねらい：座標が同じ点の組から、真東向きの線と、点がどの線の上にあるかを読む。

```
Draw page 7 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_zahyou.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–847
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x747 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_zahyou.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「数が同じ点を探す」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 863–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「同じ数の点は一直線！」
      - speech bubble from the TEACHER (tail points at the teacher): 「描き直す前のいい手がかりよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 8ページ目：注の仕分け

ねらい：番号がかぶる2系統の注を、言い分けて仕分ける。

```
Draw page 8 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_chuu1.png」、「R8-Q21-Z_b_chuu2.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x426 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_chuu1.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 498–1187
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x657 pixels with its top-left corner at x=40, y=514 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_chuu2.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student sorts two stacks of note cards; the teacher points at each stack.
      panel position (page pixels): x 24–1000, y 1203–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「番号がかぶってる！」
      - speech bubble from the TEACHER (tail points at the teacher): 「どっちの注か、必ず言うの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 9ページ目：つまずき：最初の登記は何件？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 9 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_tsumazuki_ken.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「分筆と合筆の二件です！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–826
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x484 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_tsumazuki_ken.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 842–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「税が一番少ないのは？」
      - speech bubble from the STUDENT (tail points at the student): 「分合筆の一件です！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 10ページ目：最初の登記：三角形を乙土地へ

ねらい：甲土地の三角形を切り離して乙土地と一筆にまとめる。三角形は地番をもらわないまま移る。

```
Draw page 10 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_touki1.png」、「R8-Q21-Z_b_touki1.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_touki1.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「三角形が甲土地から乙土地へ」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 777–1092
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x283 pixels with its top-left corner at x=40, y=793 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_touki1.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student points up at the figure; the teacher nods.
      panel position (page pixels): x 24–1000, y 1108–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「分けて、すぐ合わせる！」
      - speech bubble from the TEACHER (tail points at the teacher): 「だから一件で済むのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 11ページ目：つまずき：家庭菜園は畑？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 11 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_tsumazuki_chimoku.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「畑だから合筆できません！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–1016
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x674 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_tsumazuki_chimoku.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 1032–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「畑として耕すと書いてある？」
      - speech bubble from the STUDENT (tail points at the student): 「書いてません。庭続きです」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 12ページ目：なぜC点を待たずに申請できた？

ねらい：分合筆の地積測量図は分筆される甲土地だけを描くので、まだ決まっていないC点が要らないことを見せる。

```
Draw page 12 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_zu_8gatsu.png」、「R8-Q21-Z_b_c_matanai.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_zu_8gatsu.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「最初の登記の地積測量図は甲土地だけ」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 777–1123
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x314 pixels with its top-left corner at x=40, y=793 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_c_matanai.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student compares the two figures; the teacher nods.
      panel position (page pixels): x 24–1000, y 1139–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「C点はあとの登記で要る！」
      - speech bubble from the TEACHER (tail points at the teacher): 「だから先に申請できたの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 13ページ目：つまずき：あとの登記は何筆？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 13 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_b_tsumazuki_hissuu.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「東と西の二筆に分けます！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–934
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x592 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_tsumazuki_hissuu.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 950–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「二つの三角形、つながってる？」
      - speech bubble from the STUDENT (tail points at the student): 「離れてる……三筆だ！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 14ページ目：あとの登記：三角形は別々の筆

ねらい：離れた2つの三角形は1筆にできず、売る部分と合わせて3筆に分ける。地番の付け方は図面編で扱う。

```
Draw page 14 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_touki2.png」、「R8-Q21-Z_b_touki2.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_touki2.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「売る部分と、離れた三角形二つ」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 777–1226
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x417 pixels with its top-left corner at x=40, y=793 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_b_touki2.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student points up at the figure; the teacher nods.
      panel position (page pixels): x 24–1000, y 1242–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「三角形は別々のまま残る」
      - speech bubble from the TEACHER (tail points at the teacher): 「離れた土地は一筆にできないわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 15ページ目：まとめ：全体像のポイント

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 15 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-Z_matome.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–790
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x734 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-Z_matome.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      panel position (page pixels): x 24–1000, y 806–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「並べてから解けば迷わない！」
      - speech bubble from the TEACHER (tail points at the teacher): 「次は計算編。K点よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 見出し画像（note用 1280×670）

```
Create a landscape note.com header image for a Japanese educational comic article, exactly 1280x670 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「記述式　漫画で解説」; line 2 large, the key word in reddish orange 「令和8年度 第21問 全体像」; subtitle in a light-blue rounded band 「何がいつ、何の登記か」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a land survey map with two neighboring lots and a bent boundary, a timeline of dated sticky notes, and a calculator set aside on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```

## 見出し画像（Instagram用 1080×1440）

```
Create a portrait Instagram (3:4) header image for a Japanese educational comic article, exactly 1080x1440 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「記述式　漫画で解説」; line 2 large, the key word in reddish orange 「令和8年度 第21問 全体像」; subtitle in a light-blue rounded band 「何がいつ、何の登記か」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a land survey map with two neighboring lots and a bent boundary, a timeline of dated sticky notes, and a calculator set aside on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```
