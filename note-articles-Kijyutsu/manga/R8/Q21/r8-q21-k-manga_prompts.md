# 令和8年度 第21問（土地） 計算編　K点の出し方 学習まんがの画像プロンプト

記事：`r8-q21-k-manga.md`。問題データ：`note-articles-Kijyutsu/manga/data/R8-Q21.json`（座標・答えはここから。原作の照合スクリプトと同じ値）。全16ページ、1ページ＝1枚（1024×1536）。
図は Claude が問題データから作った正確な図（`fig/`）。漫画の中にそのまま置かせ、画像生成AIに描き直させない。

ChatGPT・Codexには、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。「鳥が先生、女性が生徒です。名前は画像に書かないでください」と添えてから、1ページずつ貼る。2ページ目からは同じチャットで続ける。

ファイル名：`記述式漫画_R8-Q21-K_p01.png`〜`_p16.png`、見出し画像 `記述式漫画_R8-Q21-K_見出し_note.png`／`_見出し_IG.png`。

## 差し込む図（Claudeが作った正確な図。描き直させない）

| ページ | 図のファイル | 置く枠（x, y, 幅, 高さ px） | URL |
|---|---|---|---|
| 2 | `R8-Q21-K_mondai.png` | 40, 110, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_mondai.png |
| 6 | `R8-Q21-K_L.png` | 158, 110, 708, 496 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_L.png |
| 8 | `R8-Q21-K_zentai.png` | 158, 110, 708, 496 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_zentai.png |
| 9 | `R8-Q21-K_houkou_a.png` | 40, 110, 464, 325 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_a.png |
| 9 | `R8-Q21-K_houkou_b.png` | 520, 110, 464, 325 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_b.png |
| 14 | `R8-Q21-K_kotae.png` | 40, 380, 944, 661 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_kotae.png |
| 別解9 | `R8-Q21-K_hojosen.png` | 158, 110, 708, 496 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_hojosen.png |
| 電卓版2 | `R8-Q21-K_dk_kioku.png` | 40, 380, 944, 355 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_kioku.png |
| 電卓版3 | `R8-Q21-K_dk_L.png` | 40, 380, 944, 474 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_L.png |
| 電卓版5 | `R8-Q21-K_dk_a.png` | 40, 380, 944, 279 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_a.png |
| 電卓版6 | `R8-Q21-K_dk_b.png` | 40, 380, 944, 279 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_b.png |
| 電卓版7 | `R8-Q21-K_dk_bunshi.png` | 40, 380, 944, 279 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_bunshi.png |
| 電卓版8 | `R8-Q21-K_dk_waru.png` | 40, 380, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_waru.png |
| 電卓版9 | `R8-Q21-K_dk_jitsubu_x.png` | 40, 380, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_jitsubu_x.png |
| 電卓版10 | `R8-Q21-K_dk_kake.png` | 40, 380, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_kake.png |
| 電卓版11 | `R8-Q21-K_dk_jitsubu_y.png` | 40, 110, 944, 217 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_jitsubu_y.png |

図のあるページは、その図のPNGも添付してから貼る。生成された画像で図が崩れたら、`tools/gakushu_manga/paste_fig.py` で正確な図を枠に貼り直す。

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
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one very large title panel filling the top three quarters of the page, and one wide short strip panel across the bottom.

## 3. Panels
PANEL 1 (very large, top three quarters): Title page. The student sits at a study desk holding a big question card, smiling confidently. The bird teacher peeks in from the right edge with narrowed eyes. Large title lettering at the top in dark navy with the key word on a yellow highlighter band; the question is written on the card.
      characters: student at center-left (large), teacher peeking from the right edge
      words inside the drawing (exactly these, nothing else): 「K点を求める」、「問2　K点の座標を求めなさい」
PANEL 2 (wide short strip across the bottom): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「K点の座標を探します！」
      - speech bubble from the TEACHER (tail points at the teacher): 「……どこにも書いてないわよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 2ページ目：図で見る：K点とL点はどこ？

ねらい：問題の図（正確な図）で、座標のある点と、座標が省略されたK点・L点を見分ける。

```
Draw page 2 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_mondai.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: one tall panel filling the top 60 percent of the page holding an exact figure, a wide panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (tall, top 60 percent): A clean panel with only the attached exact figure in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_mondai.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_mondai.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x661 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「甲土地2番19と乙土地2番42」
PANEL 2 (wide, middle): The teacher points up at the figure with one wing; the student leans in.
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「黒丸は座標がある点。赤い白丸は？」
      - speech bubble from the STUDENT (tail points at the student): 「KとL。座標が省略されてます」
PANEL 3 (short strip, bottom): The student scratches her head, puzzled.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「どこから手をつければ……」
      - speech bubble from the TEACHER (tail points at the teacher): 「決め方は必ず注にあるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 3ページ目：着眼点①：注の文を図形の言葉に訳す

ねらい：調査図素図の注4を、日本語のまま眺めずに図形の言葉に訳すと「2直線の交点」になることをつかむ。

```
Draw page 3 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels stacked vertically: two wide whiteboard panels and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「調査図素図の注4」
      words inside the drawing (exactly these, nothing else): 「K点は、J点とL点を結ぶ直線上で、」、「かつ、D点とI点を結ぶ直線上の点」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「図形の言葉に訳すと」
      words inside the drawing (exactly these, nothing else): 「直線JLの上　＋　直線DIの上」、「→ 2直線の交点」
PANEL 3 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「直線上が2つ……交点だ！」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。訳せば型が見えるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 4ページ目：着眼点②：条件を2つ数え、芋づるでたどる

ねらい：点は条件2つで決まること、条件に座標のない点が混ざれば先に出すこと（芋づる）を見せ、計算の順番を決める。

```
Draw page 4 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels stacked vertically: two wide whiteboard panels and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「点はXとYの2つ。条件も2つ」
      words inside the drawing (exactly these, nothing else): 「K：JL上 ＋ DI上 → 交点」、「L：HI上 ＋ MからX軸方向に6.05m」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「求める点から逆にたどる」
      words inside the drawing (exactly these, nothing else): 「K ← L ← H・I・M」
PANEL 3 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「Lの座標がない！先にLだ」
      - speech bubble from the TEACHER (tail points at the teacher): 「余白に矢印で書いておくの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 5ページ目：つまずき：L点の向き

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 5 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: two small panels side by side on top, and one very large panel filling the bottom two thirds.

## 3. Panels
PANEL 1 (small, top left): The student points at the question card confidently.
      characters: student only
      - speech bubble from the STUDENT (tail points at the student): 「Hから斜めに6.05m進みます！」
PANEL 2 (small, top right): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (very large, bottom two thirds): The teacher holds up a giant card toward the reader; the student, on the left, sweats and leans back in surprise. On the card, a point M with a straight arrow pointing up (north), drawn in blue.
      characters: student left, teacher right, both medium size
      - speech bubble from the TEACHER (tail points at the teacher): 「注5を読んで。どこから、どの向き？」
      - speech bubble from the STUDENT (tail points at the student): 「Mから、X軸方向……真北！」
      words inside the drawing (exactly these, nothing else): 「調査図素図の注5」、「M点からX軸方向に6.05m」、「X軸方向 ＝ 北」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 6ページ目：L点：Mから真北に6.05m

ねらい：LのX座標を先に決め、そのX座標になるHI上の点としてLを出す。

```
Draw page 6 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_L.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (large, top): A clean panel with only the attached exact figure in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_L.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_L.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 708x496 pixels with its top-left corner at x=158, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「HI上で、Mの真北の点がL」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「HからIでXは12.48増える」
      words inside the drawing (exactly these, nothing else): 「LのX ＝ 486.05 ＋ 6.05 ＝ 492.10」、「L ＝ H ＋ (I − H) × 6.05 ÷ 12.48」、「＝ 492.10 ＋ 491.3098…i」
PANEL 3 (short strip, bottom): The student points at the figure; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「L (492.10, 491.31)！」
      - speech bubble from the TEACHER (tail points at the teacher): 「Mの真北。Y座標が同じね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 7ページ目：つまずき：ほとんど真南

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 7 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: two small panels side by side on top, and one very large panel filling the bottom two thirds.

## 3. Panels
PANEL 1 (small, top left): The student points at the question card confidently.
      characters: student only
      - speech bubble from the STUDENT (tail points at the student): 「Jの真南でDIと交わる点！」
PANEL 2 (small, top right): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (very large, bottom two thirds): The teacher holds up a giant card toward the reader; the student, on the left, sweats and leans back in surprise. On the card, a nearly vertical line from J to L that leans slightly, and a dotted straight-down line from J for comparison, both in blue.
      characters: student left, teacher right, both medium size
      - speech bubble from the TEACHER (tail points at the teacher): 「L − J を見て。本当に真南？」
      - speech bubble from the STUDENT (tail points at the student): 「東に1.15ずれてる……」
      words inside the drawing (exactly these, nothing else): 「L − J ＝ −18.68 − 1.15i」、「JLは真南ではない」、「真南に下ろすとJLから外れる」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 8ページ目：交点①：全体像

ねらい：交点を出す道すじ（方向角 → tan ＋ i → X → Y → 確かめ）を、計算に入る前に見せる。

```
Draw page 8 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_zentai.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (large, top): A clean panel with only the attached exact figure in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_zentai.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_zentai.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 708x496 pixels with its top-left corner at x=158, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「直線JLと直線DIが交わる点がK」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「交点の道すじ」
      words inside the drawing (exactly these, nothing else): 「① 方向角　② tan ＋ i　③ X　④ Y」、「⑤ 図と検算で確かめる」
PANEL 3 (short strip, bottom): The student points at the figure; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「未知数はXとYの2つ」
      - speech bubble from the TEACHER (tail points at the teacher): 「だから線の式も2本使うの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 9ページ目：交点②：2本の向きを方向角で表す

ねらい：直線JLと直線DIを「通る点と方向角」で表す。方向角は北（X軸）から時計回り。

```
Draw page 9 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_houkou_a.png」、「R8-Q21-K_houkou_b.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: two exact figures side by side on top, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (top left): A clean panel with only the attached exact figure in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_houkou_a.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_a.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 464x325 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「J→Lの向きがα」
PANEL 2 (top right): A clean panel with only the attached exact figure in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_houkou_b.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_b.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 464x325 pixels with its top-left corner at x=520, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「D→Iの向きがβ」
PANEL 3 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「方向角は arg で出す」
      words inside the drawing (exactly these, nothing else): 「α ＝ arg(L − J) ＝ −176°28′37.69″」、「　 ＝ 183°31′22.31″」、「β ＝ arg(I − D) ＝ 161°52′27.48″」
PANEL 4 (short strip, bottom): The student points at the figures; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「マイナスの角でもいいの？」
      - speech bubble from the TEACHER (tail points at the teacher): 「360°足した向きと同じよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 4 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 10ページ目：交点③：方向角を tan ＋ i に直す

ねらい：方向角を tan(方向角) ＋ i に直し、tan は Yの差 ÷ Xの差で検算できることを見せる。

```
Draw page 10 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels stacked vertically: two wide whiteboard panels and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「tan＝Xが1進むとYがどれだけ動くか」
      words inside the drawing (exactly these, nothing else): 「a ＝ tanα ＋ i ＝ 0.0615… ＋ i」、「b ＝ tanβ ＋ i ＝ −0.3273… ＋ i」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「検算」
      words inside the drawing (exactly these, nothing else): 「−1.15 ÷ (−18.68) ＝ 0.0615…」、「4.01 ÷ (−12.25) ＝ −0.3273…」
PANEL 3 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「tanはYの差÷Xの差と同じ！」
      - speech bubble from the TEACHER (tail points at the teacher): 「引き算で確かめられるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 11ページ目：交点④：直線の式から X の式へ

ねらい：直線の式を2本書き、Y を消して X の式を作る。点に tan ＋ i を掛けると右辺が実部に出ることを見せる。

```
Draw page 11 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels stacked vertically: two wide whiteboard panels and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「tan は傾き。直線の式が2本」
      words inside the drawing (exactly these, nothing else): 「Jの線：Y − 492.46 ＝ tanα ×（X − 510.78）」、「Dの線：Y − 490.69 ＝ tanβ ×（X − 510.78）」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「Yを消して、点にa・bを掛ける」
      words inside the drawing (exactly these, nothing else): 「X ＝ Real((J × a − D × b) ÷ (a − b))」、「J × a の実部 ＝ 510.78 × tanα − 492.46」
PANEL 3 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「点に掛けるだけで右辺が出る！」
      - speech bubble from the TEACHER (tail points at the teacher): 「だから ＋ i を付けるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 12ページ目：交点⑤：X を電卓で出す

ねらい：X の式を分数の形と「入力 → 表示」の3行で示し、最後に実部を取る。

```
Draw page 12 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top holding a fraction, a large panel in the middle holding a two-column table, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with a big fraction: the first phrase as the numerator above a horizontal bar and the second phrase as the denominator below it, in dark navy.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「X は、この分数の実部」
      words inside the drawing (exactly these, nothing else): 「J × a − D × b」、「a − b」
PANEL 2 (large, middle): A clean two-column table on a whiteboard. Left column header 入力, right column header 表示. Three rows; the last display is highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「入力」、「表示」、「J × a − D × b」、「196.8775… ＋ 190.9432…i」、「Ans ÷ (a − b)」、「506.2288… ＋ 490.9701…i」、「Real(Ans)」、「506.2288…」
PANEL 3 (short strip, bottom): The student circles the last display; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「虚部は使わず、実部がX」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。分数1つで済むの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 13ページ目：交点⑥：Y を計算してK点

ねらい：求めた X を、傾きの小さい直線JLの式に入れて Y を出し、四捨五入してK点にする。

```
Draw page 13 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels stacked vertically: two wide whiteboard panels and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「Yは傾きの小さいJLの式で」
      words inside the drawing (exactly these, nothing else): 「Y ＝ 492.46 ＋ (X − 510.78) × tanα」、「＝ 492.46 ＋ (−4.5511…) × 0.0615…」、「＝ 492.46 − 0.2801… ＝ 492.1798…」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「小数第3位を四捨五入」
      words inside the drawing (exactly these, nothing else): 「K ＝ 506.23 ＋ 492.18i」
PANEL 3 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「Kは (506.23, 492.18)！」
      - speech bubble from the TEACHER (tail points at the teacher): 「問題文の注3で四捨五入ね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 14ページ目：答えの図：K点を確かめる

ねらい：求めたK点を正確な図で確かめ、t（線分の内側か）とDI上の検算で安心して書けることを見せる。

```
Draw page 14 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_kotae.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a short strip on top, one large panel in the middle holding an exact figure, and a wide panel at the bottom.

## 3. Panels
PANEL 1 (short strip, top): The student compares two cards; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「真南の点より北へ0.86！」
      - speech bubble from the TEACHER (tail points at the teacher): 「ほとんど、ではだめなのよ」
PANEL 2 (large, middle): A clean panel with only the attached exact figure in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_kotae.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_kotae.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x661 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「K（506.23, 492.18）」
PANEL 3 (wide, bottom): A small check card in dark navy; the key phrase highlighted in yellow.
      characters: teacher small at right
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「検算」
      words inside the drawing (exactly these, nothing else): 「JL上 0.24、DI上 0.37 → どちらも内側」、「Conjg(K − D) × (I − D) のiの係数 0.007」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 15ページ目：本番で手が止まったら

ねらい：初めて見る形でも手が動く6つの手順と、3分で浮かばなければ続けるか移るかを決めることを見せる。

```
Draw page 15 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels stacked vertically: one large whiteboard panel and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「6つの手順」
      words inside the drawing (exactly these, nothing else): 「① その点の文を全部抜き出す」、「② 図形の言葉に訳す」、「③ 条件を2つそろえる（芋づる）」、「④ 大きく描いて延ばす・補助線」、「⑤ 型に当てる　⑥ 見当と検算」
PANEL 2 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「3分で浮かばなかったら？」
      - speech bubble from the TEACHER (tail points at the teacher): 「続けるか移るか、その場で決めて」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 16ページ目：まとめ：K点のポイント

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 16 of 16 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large panel filling the top two thirds, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top two thirds): A large summary board. At the top the heading K点のポイント on a yellow highlighter band. Below, a checklist with blue check marks, one line each.
      words inside the drawing (exactly these, nothing else): 「K点のポイント」、「注の文を図形の言葉に訳す」、「条件を2つ数え、K ← L ← H・I・M」、「LはMから真北（X軸方向）に6.05m」、「JLは真南ではない。交点の式で」、「Kは (506.23, 492.18)」
PANEL 2 (wide, bottom): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「注を訳せば型が見える！」
      - speech bubble from the TEACHER (tail points at the teacher): 「本番もまず注を抜き出すのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

# 別解：補助線と三角形の面積の比で t を出す

別解の版は全15ページ。本文の8〜13ページ目（交点の全体像と、方向角・tan ＋ i の計算）を、直線DIを延ばしてJ・Lから垂線を下ろし、高さの比（三角形の面積の比）で K ＝ J ＋ (L − J) × t の t を出す5ページ（別解の版の8〜12ページ目）に差し替えた版。1〜7ページ目は本文の1〜7ページ目、13〜15ページ目は本文の14〜16ページ目と同じ画像を使う。式を忘れても補助線1本で作り直せる。

別解のページ（8・9・10・11・12ページ目。番号は別解の版の中の番号）。ファイル名は `記述式漫画_R8-Q21-K_別解_p08.png` の形。

## 別解 8ページ目：別解①：K ＝ J ＋ t × (L − J)

ねらい：KをJからLへ t だけ進んだ点と考え、t を出せばよいことをつかむ。

```
Draw page 8 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels stacked vertically: one large whiteboard panel and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「KはJからLへ、全体の何割か」
      words inside the drawing (exactly these, nothing else): 「K ＝ J ＋ t × (L − J)」、「t ＝ JK ÷ JL」
PANEL 2 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「tさえ分かればKが出る？」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。補助線で作るの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 別解 9ページ目：別解②：直線DIへの垂線を引く

ねらい：直線DIを延ばし、JとLから垂線を下ろすと、JK：KL が高さの比になることを見せる。

```
Draw page 9 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_hojosen.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (large, top): A clean panel with only the attached exact figure in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_hojosen.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_hojosen.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 708x496 pixels with its top-left corner at x=158, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「DIを延ばしてJ・Lから垂線」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「相似な直角三角形が2つ」
      words inside the drawing (exactly these, nothing else): 「JK：KL ＝ Jの高さ：Lの高さ」、「＝ 1.68 ： 5.22」
PANEL 3 (short strip, bottom): The student points at the figure; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「高さはどう出すの？」
      - speech bubble from the TEACHER (tail points at the teacher): 「三角形の面積で比べるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 別解 10ページ目：別解③：高さの比は面積の比

ねらい：底辺が同じDIなら面積の比は高さの比。面積の2倍を Conjg の積の i の係数で出す。

```
Draw page 10 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels stacked vertically: one large whiteboard panel and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「面積の2倍 ＝ iの係数」
      words inside the drawing (exactly these, nothing else): 「Conjg(J − D) × (I − D)」、「＝ 7.0977 ＋ 21.6825i」、「Conjg(L − D) × (I − D)」、「＝ 231.3162 − 67.3118i」
PANEL 2 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「符号が逆。JとLは反対側」
      - speech bubble from the TEACHER (tail points at the teacher): 「だからJLはDIをまたぐの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 別解 11ページ目：別解④：t を出してK点

ねらい：大きさの比で t を作り、K ＝ J ＋ (L − J) × t でK点を出す。

```
Draw page 11 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels stacked vertically: one large whiteboard panel and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「t ＝ J側 ÷ 両側の合計」
      words inside the drawing (exactly these, nothing else): 「t ＝ 21.6825 ÷ (21.6825 ＋ 67.3118)」、「＝ 21.6825 ÷ 88.9943 ＝ 0.2436…」、「K ＝ 506.2288… ＋ 492.1798…i」
PANEL 2 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「本文と同じK点！」
      - speech bubble from the TEACHER (tail points at the teacher): 「四捨五入して (506.23, 492.18)」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 別解 12ページ目：別解⑤：交点の式とのつながり

ねらい：分母の 88.9943 が交点の式 Conjg(L − J) × (I − D) の i の係数と同じで、交点の式は高さの比を1行にしたものだと見せる。

```
Draw page 12 of 15 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels stacked vertically: one large whiteboard panel and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「交点の式の分母」
      words inside the drawing (exactly these, nothing else): 「Conjg(L − J) × (I − D) のiの係数」、「＝ −88.9943」
PANEL 2 (short strip, bottom): The student and the teacher talk at the whiteboard.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「式を忘れても作り直せる！」
      - speech bubble from the TEACHER (tail points at the teacher): 「補助線1本と面積2つでね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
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
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one very large title panel filling the top three quarters of the page, and one wide short strip panel across the bottom.

## 3. Panels
PANEL 1 (very large, top three quarters): Title page. The student sits at a study desk holding a big question card, smiling confidently. The bird teacher peeks in from the right edge with narrowed eyes. Large title lettering at the top in dark navy with the key word on a yellow highlighter band; the question is written on the card.
      characters: student at center-left (large), teacher peeking from the right edge
      words inside the drawing (exactly these, nothing else): 「電卓でK点を出す」、「L点とK点を、キーを押す順で」
PANEL 2 (wide short strip across the bottom): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「K点も電卓で一気に！」
      - speech bubble from the TEACHER (tail points at the teacher): 「押す順、言えるかしら？」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 電卓版 2ページ目：電卓①：4つの点を記憶

ねらい：複素数モード・角度は度にして、H・I・D・J を A・C・D・F に記憶する。

```
Draw page 2 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_kioku.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「最初にモードと点を入れる」
      words inside the drawing (exactly these, nothing else): 「複素数モード、角度は度」、「A＝H　C＝I　D＝D　F＝J」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_kioku.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_kioku.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x355 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「JはFに入れるのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「Jのキーはないからよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 3ページ目：電卓②：L点を出して記憶

ねらい：L ＝ H ＋ (I − H) × 6.05 ÷ 12.48 を押し、四捨五入した値を打ち直して B に記憶する。

```
Draw page 3 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_L.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「Lは丸めた値を打ち直す」
      words inside the drawing (exactly these, nothing else): 「L ＝ A ＋ (C − A) × 6.05 ÷ 12.48」、「B＝L（四捨五入した値）」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_L.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_L.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x474 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「492.10 ＋ 491.31i を記憶」
      - speech bubble from the TEACHER (tail points at the teacher): 「答えと同じ値で続けるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 4ページ目：電卓③：計算の道すじと記憶の使い道

ねらい：このあとの式と、記憶 X・Y・E に何を入れるかを先に見せる（記憶の X は座標の X ではない）。

```
Draw page 4 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: two wide whiteboard panels and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「残りの記憶の使い道」
      words inside the drawing (exactly these, nothing else): 「X＝a　Y＝b」、「E＝交点のX座標」
PANEL 2 (wide, middle): A whiteboard with two formulas in dark navy; both are highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「交点のX ＝ Real((F × X − D × Y) ÷ (X − Y))」、「交点のY ＝ Real((E − F) × X)」
PANEL 3 (short strip, bottom): The student points at the formulas; the teacher raises one wing in warning.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「式の文字がそのままキー！」
      - speech bubble from the TEACHER (tail points at the teacher): 「記憶のXは座標のXじゃないわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 電卓版 5ページ目：電卓④：a を X に記憶

ねらい：α を arg で出し、tan ＋ i にして記憶 X に入れる。かっこを2つ閉じる。

```
Draw page 5 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_a.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「a ＝ tan(arg(L − J)) ＋ i」
      words inside the drawing (exactly these, nothing else): 「B − F の向き」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_a.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_a.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x279 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「) を2つ閉じるのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「arg と tan の2つ分よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 6ページ目：電卓⑤：b を Y に記憶

ねらい：β も同じ手順で tan ＋ i にして記憶 Y に入れる。

```
Draw page 6 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_b.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「b ＝ tan(arg(I − D)) ＋ i」
      words inside the drawing (exactly these, nothing else): 「C − D の向き」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_b.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_b.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x279 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「bは −0.3273… ＋ i」
      - speech bubble from the TEACHER (tail points at the teacher): 「本文の検算と同じ数ね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 7ページ目：電卓⑥：分子 F × X − D × Y

ねらい：分子 J × a − D × b を、記憶の文字のまま押す。

```
Draw page 7 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_bunshi.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「分子：J × a − D × b」
      words inside the drawing (exactly these, nothing else): 「F × X − D × Y」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_bunshi.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_bunshi.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x279 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「式のとおりに押すだけ」
      - speech bubble from the TEACHER (tail points at the teacher): 「掛け算が先。かっこは要らないわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 8ページ目：電卓⑦：(X − Y) で割る

ねらい：答えが出たまま ÷ を押すと Ans に続けて計算できることと、(X − Y) のかっこを見せる。

```
Draw page 8 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_waru.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「続けて ÷ を押すと Ans から」
      words inside the drawing (exactly these, nothing else): 「÷ (a − b)」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_waru.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_waru.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x217 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「(X − Y) のかっこは必須ね」
      - speech bubble from the TEACHER (tail points at the teacher): 「ないと Ans ÷ X − Y になるわ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 9ページ目：電卓⑧：実部を E に記憶

ねらい：Real（実部）で交点の X 座標を取り出し、記憶 E に入れる。

```
Draw page 9 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_jitsubu_x.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「実部が交点の X 座標」
      words inside the drawing (exactly these, nothing else): 「Real ＝ 実部（虚部は捨てる）」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_jitsubu_x.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_jitsubu_x.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x217 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「E に入れておくのね」
      - speech bubble from the TEACHER (tail points at the teacher): 「次の Y で使うのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 10ページ目：電卓⑨：(E − F) × X

ねらい：交点の Y は、傾きの小さい JL の線から (E − J) × a で出す。

```
Draw page 10 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_kake.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a wide whiteboard panel on top, a large panel in the middle holding an exact figure, and a short strip at the bottom.

## 3. Panels
PANEL 1 (wide, top): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「交点のYはJLの線から」
      words inside the drawing (exactly these, nothing else): 「(交点のX − J) × a」
PANEL 2 (large, middle): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_kake.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_kake.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x217 pixels with its top-left corner at x=40, y=380 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
PANEL 3 (short strip, bottom): The student presses keys on a scientific calculator; the teacher watches and nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「虚部は使わない？」
      - speech bubble from the TEACHER (tail points at the teacher): 「使わないわ。実部だけ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 11ページ目：電卓⑩：実部が Y、K点が出る

ねらい：Real で交点の Y 座標を取り出し、小数第3位を四捨五入してK点にする。

```
Draw page 11 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「R8-Q21-K_dk_jitsubu_y.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: a large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (large, top): A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.
      FIGURE SLOT (critical): the attached image 「R8-Q21-K_dk_jitsubu_y.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_dk_jitsubu_y.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x217 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「実部が交点の Y 座標」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the key part is highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「K ＝ 506.23 ＋ 492.18i」、「小数第3位を四捨五入」
PANEL 3 (short strip, bottom): The student cheers with the calculator raised; the teacher smiles.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「K点が出た！」
      - speech bubble from the TEACHER (tail points at the teacher): 「本文の答えと同じね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 電卓版 12ページ目：つまずき：記憶のXと座標のX

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 12 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: two small panels side by side on top, and one very large panel filling the bottom two thirds.

## 3. Panels
PANEL 1 (small, top left): The student points at the question card confidently.
      characters: student only
      - speech bubble from the STUDENT (tail points at the student): 「記憶のXに交点のXを入れる？」
PANEL 2 (small, top right): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (very large, bottom two thirds): The teacher holds up a giant card toward the reader; the student, on the left, sweats and leans back in surprise. On the card, three labeled memory boxes in blue.
      characters: student left, teacher right, both medium size
      - speech bubble from the TEACHER (tail points at the teacher): 「記憶のXには何を入れた？」
      - speech bubble from the STUDENT (tail points at the student): 「aでした！座標じゃない」
      words inside the drawing (exactly these, nothing else): 「記憶 X ＝ a（tanα ＋ i）」、「記憶 Y ＝ b（tanβ ＋ i）」、「交点のX座標は E」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 電卓版 13ページ目：まとめ：電卓でK点を出す順

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 13 of 13 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large panel filling the top two thirds, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top two thirds): A large summary board. At the top the heading 電卓でK点を出す順 on a yellow highlighter band. Below, a checklist with blue check marks, one line each.
      words inside the drawing (exactly these, nothing else): 「電卓でK点を出す順」、「H・I を記憶し L を出して B に」、「D・J を D・F に記憶」、「tan(arg(…)) ＋ i を X・Y に」、「F × X − D × Y、÷ (X − Y)、Real → E」、「(E − F) × X の実部が Y」
PANEL 2 (wide, bottom): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「キーの順が言える！」
      - speech bubble from the TEACHER (tail points at the teacher): 「本番もこの順よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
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
