# 令和8年度 第21問（土地） 申請書編　本人確認情報と、分合筆の申請書 学習まんがの画像プロンプト

記事：`r8-q21-shinsei-manga.md`。問題データ：`note-articles-Kijyutsu/manga/data/R8-Q21.json`（座標・答えはここから。原作の照合スクリプトと同じ値）。全15ページ、1ページ＝1枚（1024×1536）。
はめ込み方式：図・計算式・数・電卓のキーと表示は、Claude が作った正確な画像（`fig/`）。画像生成AIには白い枠を空けさせ、生成後に `tools/gakushu_manga/paste_fig.py` で貼る（吹き出し・ナレーションには数字も式も入れていない）。

ChatGPT・Codexには、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。「鳥が先生、女性が生徒です。名前は画像に書かないでください」と添えてから、1ページずつ貼る。2ページ目からは同じチャットで続ける。

ファイル名：`記述式漫画_R8-Q21-S_p01.png`〜`_p15.png`、見出し画像 `記述式漫画_R8-Q21-S_見出し_note.png`／`_見出し_IG.png`。

## 差し込む図（Claudeが作った正確な図。描き直させない）

| ページ | 図のファイル | 置く枠（x, y, 幅, 高さ px） | URL |
|---|---|---|---|
| 2 | `R8-Q21-S_b_tsumazuki_a.png` | 40, 326, 944, 674 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_a.png |
| 3 | `R8-Q21-S_b_tsumazuki_shorui.png` | 40, 326, 944, 497 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_shorui.png |
| 4 | `R8-Q21-S_b_dai1ran.png` | 40, 84, 944, 622 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_dai1ran.png |
| 5 | `R8-Q21-S_menseki.png` | 40, 84, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_menseki.png |
| 5 | `R8-Q21-S_b_ro.png` | 40, 793, 944, 224 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_ro.png |
| 6 | `R8-Q21-S_b_tsumazuki_i.png` | 40, 326, 944, 485 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_i.png |
| 7 | `R8-Q21-S_b_tsumazuki_gappitsu.png` | 40, 326, 944, 478 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_gappitsu.png |
| 8 | `R8-Q21-S_b_tsumazuki_juusho.png` | 40, 326, 944, 674 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_juusho.png |
| 9 | `R8-Q21-S_b_shikibetsu.png` | 40, 84, 944, 350 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_shikibetsu.png |
| 10 | `R8-Q21-S_b_tsumazuki_kigou.png` | 40, 326, 944, 615 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_kigou.png |
| 11 | `R8-Q21-S_b_tsumazuki_tenpu.png` | 40, 326, 944, 352 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_tenpu.png |
| 12 | `R8-Q21-S_b_tsumazuki_genin.png` | 40, 326, 944, 589 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_tsumazuki_genin.png |
| 13 | `R8-Q21-S_b_hyouji.png` | 40, 84, 944, 525 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_hyouji.png |
| 14 | `R8-Q21-S_b_shinsei.png` | 40, 84, 944, 612 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_b_shinsei.png |
| 15 | `R8-Q21-S_matome.png` | 40, 40, 944, 821 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-S_matome.png |

図の枠は白いまま空けさせる（画像生成AIに図・式・数を描かせない）。生成したら必ず `tools/gakushu_manga/paste_fig.py` で正確な図を枠に貼る。

## 1ページ目：扉：申請書を埋める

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
      words inside the drawing (exactly these, nothing else): 「申請書を埋める」、「本人確認情報と、分合筆の申請書」
PANEL 2 (row 2, full width): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      panel position (page pixels): x 24–1000, y 1292–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「住所は登記記録のとおり！」
      - speech bubble from the TEACHER (tail points at the teacher): 「いつの登記記録かしら」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 2ページ目：つまずき：問一の（ア）は？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 2 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_a.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「本人だから「所有者」！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–1016
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x674 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_a.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 1032–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「何の代わりに出す情報？」
      - speech bubble from the STUDENT (tail points at the student): 「登記識別情報……名義人だ！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 3ページ目：つまずき：身分証明の書類は？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 3 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_shorui.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「保険証も入ります！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–839
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x497 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_shorui.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 855–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「一枚で足りる書類は？」
      - speech bubble from the STUDENT (tail points at the student): 「第一号の書類だけです！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 4ページ目：第1欄（問1）の答え

ねらい：問1の4つの空欄を、条文の順のとおりに埋める。

```
Draw page 4 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_dai1ran.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–722
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x622 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_dai1ran.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「問一は知識」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 738–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「条文の順に並べるだけ！」
      - speech bubble from the TEACHER (tail points at the teacher): 「最初の登記では使わないけどね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 5ページ目：（ロ）の三角形の面積

ねらい：三角形は1つの頂点から出る2本の辺だけで面積が出る。宅地は小数第2位未満を切り捨てる。

```
Draw page 5 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_menseki.png」、「R8-Q21-S_b_ro.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x661 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_menseki.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「甲土地から切り離す三角形が（ロ）」
PANEL 2 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 777–1033
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x224 pixels with its top-left corner at x=40, y=793 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_ro.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (row 3, full width): The student points up at the figure; the teacher nods.
      panel position (page pixels): x 24–1000, y 1049–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「三角形は一行で済む！」
      - speech bubble from the TEACHER (tail points at the teacher): 「頂点一つから辺二本よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 6ページ目：つまずき：（イ）は引き算？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 6 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_i.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「残りだから引き算です！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–827
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x485 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_i.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 843–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「分筆後の地積はどう出すの？」
      - speech bubble from the STUDENT (tail points at the student): 「それぞれ座標で……！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 7ページ目：つまずき：合筆後の乙土地は？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 7 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_gappitsu.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「座標で計算し直します！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–820
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x478 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_gappitsu.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 836–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「乙土地を測り直す登記？」
      - speech bubble from the STUDENT (tail points at the student): 「違う……登記記録に足す！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 8ページ目：つまずき：申請人の住所は？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 8 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_juusho.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「登記記録の住所で書きます！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–1016
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x674 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_juusho.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 1032–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「申請の日、登記記録の住所は？」
      - speech bubble from the STUDENT (tail points at the student): 「もう今の住所だ！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 9ページ目：なくした乙土地の分は？

ねらい：合筆の登記識別情報は1筆の分で足りるので、なくした乙土地の分も、その代わりの本人確認情報も要らない。

```
Draw page 9 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_shikibetsu.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–450
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x350 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_shikibetsu.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「一筆の分で足りる」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 466–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「だから問一の情報は不要！」
      - speech bubble from the TEACHER (tail points at the teacher): 「甲土地の分で足りるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 10ページ目：つまずき：記号欄はどれ？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 10 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_kigou.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「甲区二番のイです！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–957
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x615 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_kigou.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 973–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「イで取ったのは何分の一？」
      - speech bubble from the STUDENT (tail points at the student): 「二分の一……エも要る！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 11ページ目：つまずき：添付書類はこれで全部？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 11 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_tenpu.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「測量図・識別情報・委任状で全部！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–694
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x352 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_tenpu.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 710–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「委任状の押印は誰の印？」
      - speech bubble from the STUDENT (tail points at the student): 「印鑑証明書が要る！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 12ページ目：つまずき：（ロ）の原因は？

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 12 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_tsumazuki_genin.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      - speech bubble from the STUDENT (tail points at the student): 「「分筆して合併する部分」！」
PANEL 2 (row 1, right half): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      panel position (page pixels): x 520–1000, y 24–294
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (row 2, full width): A plain panel with a white background; only the paste-in rectangle is inside it.
      panel position (page pixels): x 24–1000, y 310–931
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x589 pixels with its top-left corner at x=40, y=326 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_tsumazuki_genin.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 4 (row 3, full width): The teacher points at the board; the student sweats and leans back in surprise.
      panel position (page pixels): x 24–1000, y 947–1512
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「（ロ）は地番をもらう？」
      - speech bubble from the STUDENT (tail points at the student): 「もらわない……分割だ！」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 13ページ目：土地の表示の5行

ねらい：分合筆の土地の表示を5行で書く。変わるのは地番・地積・原因で、（ロ）は地番の欄が符号だけ。

```
Draw page 13 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_hyouji.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–625
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x525 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_hyouji.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「分合筆は五行」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 641–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「変わる欄を一つも落とさない」
      - speech bubble from the TEACHER (tail points at the teacher): 「それで申請書は完成よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 14ページ目：申請書のほかの欄

ねらい：登記の目的・添付書類・記号・申請人・登録免許税を1枚にそろえる。

```
Draw page 14 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_b_shinsei.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–712
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x612 pixels with its top-left corner at x=40, y=84 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_b_shinsei.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「残りの欄」
PANEL 2 (row 2, full width): The student and the teacher talk at a whiteboard.
      panel position (page pixels): x 24–1000, y 728–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「全部の欄がそろった！」
      - speech bubble from the TEACHER (tail points at the teacher): 「時系列が効いたでしょう」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 15ページ目：まとめ：申請書編のポイント

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 15 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

PASTE-IN RECTANGLES ON THIS PAGE: 「R8-Q21-S_matome.png」 (exact images pasted in afterward by a script; you only keep their rectangles plain white and empty).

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
      panel position (page pixels): x 24–1000, y 24–877
      PASTE-IN RECTANGLE (critical): keep a plain white, completely empty rectangle exactly 944x821 pixels with its top-left corner at x=40, y=40 of the page. Draw NOTHING inside it: no lines, letters, numbers, symbols, frames, characters, hands, bubbles, or shading. The exact image 「R8-Q21-S_matome.png」 made in advance will be pasted into it afterward by a script, so anything drawn there will be covered. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 2 (row 2, full width): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      panel position (page pixels): x 24–1000, y 893–1512
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「欄ごとに根拠が言える！」
      - speech bubble from the TEACHER (tail points at the teacher): 「次は図面編よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. NUMBERS AND FORMULAS ARE PASTED LATER (critical): every number, coordinate, formula, calculator key, and figure on this page is in exact images that will be pasted into the white rectangles after you draw. Do not write any digit, decimal, formula, math symbol, coordinate, or calculator key anywhere on the page yourself.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; every paste-in rectangle is plain white and empty with nothing drawn in or over it; no digits or formulas anywhere; fully opaque. Deliver the first image as it is.
```

## 見出し画像（note用 1280×670）

```
Create a landscape note.com header image for a Japanese educational comic article, exactly 1280x670 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「記述式　漫画で解説」; line 2 large, the key word in reddish orange 「令和8年度 第21問 申請書」; subtitle in a light-blue rounded band 「欄ごとに根拠を言う」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a blank land registration application form, an identity card, a registry certificate with highlighted rows, and a pencil on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```

## 見出し画像（Instagram用 1080×1440）

```
Create a portrait Instagram (3:4) header image for a Japanese educational comic article, exactly 1080x1440 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「記述式　漫画で解説」; line 2 large, the key word in reddish orange 「令和8年度 第21問 申請書」; subtitle in a light-blue rounded band 「欄ごとに根拠を言う」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a blank land registration application form, an identity card, a registry certificate with highlighted rows, and a pencil on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```
