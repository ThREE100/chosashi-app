# 毎日ドリル 第18日（夜）記述式 PM-18 学習まんがの画像プロンプト

記事：`day018-pm-manga.md`。問題：`daily-drill/evening/problems/PM-18.json`（座標・答えはここから）。全14ページ、1ページ＝1枚（1024×1536）。
図は Claude が問題データから作った正確な図（`fig/`）。漫画の中にそのまま置かせ、画像生成AIに描き直させない。

ChatGPT・Codexには、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。「鳥が先生、女性が生徒です。名前は画像に書かないでください」と添えてから、1ページずつ貼る。2ページ目からは同じチャットで続ける。

ファイル名：`毎晩ドリル漫画_Day018_p01.png`〜`_p14.png`、見出し画像 `毎晩ドリル漫画_Day018_見出し_note.png`／`_見出し_IG.png`。

## 差し込む図（Claudeが作った正確な図。描き直させない）

| ページ | 図のファイル | 置く枠（x, y, 幅, 高さ px） | URL |
|---|---|---|---|
| 2 | `PM-18_heimen.png` | 159, 110, 706, 520 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_heimen.png |
| 4 | `PM-18_menseki.png` | 159, 110, 706, 520 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_menseki.png |
| 10 | `PM-18_hyou_toh.png` | 40, 110, 944, 349 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_hyou_toh.png |
| 11 | `PM-18_hyou_bld.png` | 40, 110, 944, 276 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_hyou_bld.png |
| 12 | `PM-18_hyou_shiki.png` | 40, 110, 944, 219 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_hyou_shiki.png |
| 13 | `PM-18_kansei.png` | 93, 110, 838, 1150 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_kansei.png |

図のあるページは、その図のPNGも添付してから貼る。生成された画像で図が崩れたら、`tools/gakushu_manga/paste_fig.py` で正確な図を枠に貼り直す。

## 1ページ目：扉：区分建物表題登記

ねらい：問いを1枚の絵で見せ、生徒が自信満々で罠に向かう姿で興味を引く。

```
Draw page 1 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      words inside the drawing (exactly these, nothing else): 「区分建物表題登記」、「二世帯の建物の申請書は？」
PANEL 2 (wide short strip across the bottom): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「（イ）は7.85×8.05で63.19！」
      - speech bubble from the TEACHER (tail points at the teacher): 「……専有部分は何で測る？」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 2ページ目：問題の場面

ねらい：寸法の表を図にして、建物の形と界壁の位置をつかむ。

```
Draw page 2 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-18_heimen.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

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
      FIGURE SLOT (critical): the attached image 「PM-18_heimen.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_heimen.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 706x520 pixels with its top-left corner at x=159, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「界壁で西と東に分かれる」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the result is highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「全体 14.00 × 8.05（壁心）」、「界壁は西の外壁から東へ7.85」、「壁の厚さ 0.20」、「1階・2階とも同じ形」
PANEL 3 (short strip, bottom): The student points at the figure; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「西が（イ）、東が（ロ）よ」
      - speech bubble from the STUDENT (tail points at the student): 「玄関も階段も別々ですね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 3ページ目：つまずき：壁心と内法

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 3 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      - speech bubble from the STUDENT (tail points at the student): 「（イ）は7.85×8.05で63.19！」
PANEL 2 (small, top right): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (very large, bottom two thirds): The teacher holds up a giant card toward the reader; the student, on the left, sweats and leans back in surprise. On the card, a wall cross-section with a center line and an inner face line; the inner line is traced in blue.
      characters: student left, teacher right, both medium size
      - speech bubble from the TEACHER (tail points at the teacher): 「区分建物の専有部分は？」
      - speech bubble from the STUDENT (tail points at the student): 「壁の内側線で測る……」
      words inside the drawing (exactly these, nothing else): 「一棟の建物：壁心」、「専有部分：内法」、「中心から内側の面まで0.10」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 4ページ目：床面積：専有部分

ねらい：図の実線（壁心）から0.10を両側で引いて青の点線（内法）にし、掛け算して切り捨てる。

```
Draw page 4 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-18_menseki.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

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
      FIGURE SLOT (critical): the attached image 「PM-18_menseki.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_menseki.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 706x520 pixels with its top-left corner at x=159, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「壁心 − 0.20 ＝ 内法」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the result is highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「（イ）7.85 − 0.20 ＝ 7.65、8.05 − 0.20 ＝ 7.85」、「7.65 × 7.85 ＝ 60.0525 → 60.05」、「（ロ）14.00 − 7.85 − 0.20 ＝ 5.95」、「5.95 × 7.85 ＝ 46.7075 → 46.70」
PANEL 3 (short strip, bottom): The student points at the figure; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「1階も2階も同じ？」
      - speech bubble from the TEACHER (tail points at the teacher): 「同じ形だから同じ数よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 5ページ目：敷地権の割合

ねらい：規約がないので、専有部分の床面積の割合で書く。注の3のとおり100倍して約分しない。

```
Draw page 5 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top 65 percent): A clean whiteboard with short lines in dark navy; the key words are highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「床面積の割合」
      words inside the drawing (exactly these, nothing else): 「（イ）60.05 × 2 ＝ 120.10」、「（ロ）46.70 × 2 ＝ 93.40」、「合計 213.50」、「→ 21350分の12010・21350分の9340」
PANEL 2 (wide, bottom): The student nods while taking notes; the teacher raises one wing.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「2分の1ずつじゃない？」
      - speech bubble from the TEACHER (tail points at the teacher): 「規約がないなら床面積の割合よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 6ページ目：登記の目的

ねらい：「登記の目的」の欄に何を書くかと、その理由をつかむ。

```
Draw page 6 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top 65 percent): A clean whiteboard: the field name in a small gray box at the top, then the answer in large dark navy letters, one item per line; the answer lines are highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「根拠：令別表十二の項・法第48条」
      words inside the drawing (exactly these, nothing else): 「【登記の目的】」、「区分建物表題登記」
PANEL 2 (wide, bottom): The student asks with her pencil raised; the teacher answers with one wing pointing at the board.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「1個ずつ申請する？」
      - speech bubble from the TEACHER (tail points at the teacher): 「2個を併せて申請するの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 7ページ目：添付情報

ねらい：「添付情報」の欄に何を書くかと、その理由をつかむ。

```
Draw page 7 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top 65 percent): A clean whiteboard: the field name in a small gray box at the top, then the answer in large dark navy letters, one item per line; the answer lines are highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「根拠：令別表十二の項・令第7条」
      words inside the drawing (exactly these, nothing else): 「【添付情報】」、「建物図面」、「各階平面図」、「所有権証明情報」、「住所証明情報」、「代理権限証明情報」
PANEL 2 (wide, bottom): The student asks with her pencil raised; the teacher answers with one wing pointing at the board.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「規約証明情報は？」
      - speech bubble from the TEACHER (tail points at the teacher): 「規約がないから要らないの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 8ページ目：申請人（表題部所有者となる者）の住所・氏名

ねらい：「申請人（表題部所有者となる者）の住所・氏名」の欄に何を書くかと、その理由をつかむ。

```
Draw page 8 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top 65 percent): A clean whiteboard: the field name in a small gray box at the top, then the answer in large dark navy letters, one item per line; the answer lines are highlighted in yellow.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「根拠：法第47条」
      words inside the drawing (exactly these, nothing else): 「【申請人（表題部所有者となる者）の住所・氏名】」、「B市C町二丁目3番4号　山本和夫」
PANEL 2 (wide, bottom): The student asks with her pencil raised; the teacher answers with one wing pointing at the board.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「健一さんも申請人？」
      - speech bubble from the TEACHER (tail points at the teacher): 「建築主の和夫さんだけよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 9ページ目：書き写す欄

ねらい：問題文に書いてあるとおりに写す欄をまとめて確かめる。

```
Draw page 9 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top 65 percent): A clean whiteboard with two short blocks, each with a small gray field-name box and the text in dark navy.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「問題文のとおりに写す」
      words inside the drawing (exactly these, nothing else): 「【申請日・提出先】」、「令和8年10月26日申請　A地方法務局」、「【代理人（住所・氏名）】」、「A市D町一丁目2番3号　土地家屋調査士　斉藤一郎」
PANEL 2 (wide, bottom): The student copies carefully from the question sheet; the teacher nods.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「ここは写すだけですね」
      - speech bubble from the TEACHER (tail points at the teacher): 「そう。写し間違いだけ注意」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 10ページ目：一棟の建物と敷地の表示

ねらい：「一棟の建物の表示」の表の行ごとの書き方をつかむ。

```
Draw page 10 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-18_hyou_toh.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (large, top): A clean panel with only the attached exact figure (a part of the application form) in it.
      FIGURE SLOT (critical): the attached image 「PM-18_hyou_toh.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_hyou_toh.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x349 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「敷地は14番だけ（15番は規約がない）」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the values are highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「所在：A市B町二丁目14番地」、「構造：木造かわらぶき2階建」、「床面積（㎡）：1階　112.70　2階　112.70」、「【敷地権の目的である土地の表示】」、「符号：1」、「所在及び地番：A市B町二丁目14番」、「地目：宅地」、「地積（㎡）：330.58」
PANEL 3 (short strip, bottom): The student points at the highlighted row; the teacher explains.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「一棟も内法？」
      - speech bubble from the TEACHER (tail points at the teacher): 「一棟は壁心で14.00×8.05よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 11ページ目：区分した建物の表示

ねらい：「区分した建物の表示」の表の行ごとの書き方をつかむ。

```
Draw page 11 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-18_hyou_bld.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (large, top): A clean panel with only the attached exact figure (a part of the application form) in it.
      FIGURE SLOT (critical): the attached image 「PM-18_hyou_bld.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_hyou_bld.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x276 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「家屋番号は登記官が付ける」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the values are highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「【（イ）の行】」、「種類：居宅」、「構造：木造かわらぶき2階建」、「床面積（㎡）：1階部分　60.05　2階部分　60.05」、「原因及びその日付：令和8年10月9日新築」、「【（ロ）の行】」、「種類：居宅」、「構造：木造かわらぶき2階建」、「床面積（㎡）：1階部分　46.70　2階部分　46.70」、「原因及びその日付：令和8年10月9日新築」
PANEL 3 (short strip, bottom): The student points at the highlighted row; the teacher explains.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「日付は引渡しの日？」
      - speech bubble from the TEACHER (tail points at the teacher): 「工事完了の10月9日よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 12ページ目：敷地権の表示

ねらい：「敷地権の表示」の表の行ごとの書き方をつかむ。

```
Draw page 12 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-18_hyou_shiki.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.

## 3. Panels
PANEL 1 (large, top): A clean panel with only the attached exact figure (a part of the application form) in it.
      FIGURE SLOT (critical): the attached image 「PM-18_hyou_shiki.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_hyou_shiki.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x219 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「注の3：約分しない」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the values are highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「【（イ）の行】」、「符号：1」、「敷地権の種類：所有権」、「敷地権の割合：21350分の12010」、「原因及びその日付：令和8年10月9日敷地権」、「【（ロ）の行】」、「符号：1」、「敷地権の種類：所有権」、「敷地権の割合：21350分の9340」、「原因及びその日付：令和8年10月9日敷地権」
PANEL 3 (short strip, bottom): The student points at the highlighted row; the teacher explains.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「敷地権の日付は？」
      - speech bubble from the TEACHER (tail points at the teacher): 「新築の日に敷地権になるの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 13ページ目：答えの完成形

ねらい：記入を終えた申請書の全体を、正確な図で見直す。

```
Draw page 13 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-18_kansei.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one very large panel holding an exact figure filling most of the page, and a short strip at the bottom.

## 3. Panels
PANEL 1 (very large, top): A clean panel with only the attached exact figure (the completed application form) in it.
      FIGURE SLOT (critical): the attached image 「PM-18_kansei.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-18_kansei.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 838x1150 pixels with its top-left corner at x=93, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「記入し終えた申請書」
PANEL 2 (short strip, bottom): The student holds up her finished sheet; the teacher gives a small nod.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「全部うまった！」
      - speech bubble from the TEACHER (tail points at the teacher): 「一棟と専有部分の数を見比べて」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 14ページ目：まとめ：この問題のポイント

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 14 of 14 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

## 1. Art style and characters
Clean, warm, friendly flat digital illustration in the same style as the bird teacher's character sheets: simple outlines, soft pastel colors, expressive manga reactions (sweat drops, sparkle eyes, speed lines) used lightly. Do not imitate any existing manga series, its characters, gadgets, or logos.
THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions.
THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each.
Only these two characters appear. Legal parties written as full-width letters (Ａ, Ｂ, Ｃ) are NOT characters: draw them as small faceless flat pictograms in one light gray-blue, each with a small round tag holding its letter. They never speak in speech bubbles.
NO NAMES: never write any character's name or role word anywhere (no トリ先生, no 先生, no 生徒, no 藍子, no name tags). Who speaks is shown only by the character and the tail of the bubble.

## 2. Page layout
Reading order: left to right, top to bottom (horizontal Japanese text). Panel borders are dark navy, with clear white gutters. Two panels: one large panel filling the top two thirds, and one wide panel at the bottom.

## 3. Panels
PANEL 1 (large, top two thirds): A large summary board. At the top the heading この問題のポイント on a yellow highlighter band. Below, a checklist with blue check marks, one line each.
      words inside the drawing (exactly these, nothing else): 「この問題のポイント」、「専有部分は内法、一棟は壁心」、「2個の区分建物を併せて申請」、「割合は床面積の割合で約分しない」、「敷地権は建物がある14番だけ」、「申請人は建築主の山本和夫」
PANEL 2 (wide, bottom): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「壁心の罠、もう平気！」
      - speech bubble from the TEACHER (tail points at the teacher): 「区分建物は内法と覚えるのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 見出し画像（note用 1280×670）

```
Create a landscape note.com header image for a Japanese educational comic article, exactly 1280x670 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「毎晩ドリル　漫画で解説」; line 2 large, the key word in reddish orange 「区分建物表題登記の申請書」; subtitle in a light-blue rounded band 「二世帯なら2個の区分建物」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a two-story house for two families divided by a party wall running north to south, with a floor plan and an application form on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```

## 見出し画像（Instagram用 1080×1440）

```
Create a portrait Instagram (3:4) header image for a Japanese educational comic article, exactly 1080x1440 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「毎晩ドリル　漫画で解説」; line 2 large, the key word in reddish orange 「区分建物表題登記の申請書」; subtitle in a light-blue rounded band 「二世帯なら2個の区分建物」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a two-story house for two families divided by a party wall running north to south, with a floor plan and an application form on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```
