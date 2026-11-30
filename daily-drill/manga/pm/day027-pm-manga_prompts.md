# 毎日ドリル 第27日（夜）記述式 PM-27 学習まんがの画像プロンプト

記事：`day027-pm-manga.md`。問題：`daily-drill/evening/problems/PM-27.json`（座標・答えはここから）。全11ページ、1ページ＝1枚（1024×1536）。
図は Claude が問題データから作った正確な図（`fig/`）。漫画の中にそのまま置かせ、画像生成AIに描き直させない。

ChatGPT・Codexには、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。「鳥が先生、女性が生徒です。名前は画像に書かないでください」と添えてから、1ページずつ貼る。2ページ目からは同じチャットで続ける。

ファイル名：`毎晩ドリル漫画_Day027_p01.png`〜`_p11.png`、見出し画像 `毎晩ドリル漫画_Day027_見出し_note.png`／`_見出し_IG.png`。

## 差し込む図（Claudeが作った正確な図。描き直させない）

| ページ | 図のファイル | 置く枠（x, y, 幅, 高さ px） | URL |
|---|---|---|---|
| 8 | `PM-27_hyou_tochi.png` | 40, 110, 944, 364 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-27_hyou_tochi.png |
| 9 | `PM-27_hyou_shiki.png` | 40, 110, 944, 364 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-27_hyou_shiki.png |
| 10 | `PM-27_kansei.png` | 50, 110, 923, 1150 | https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-27_kansei.png |

図のあるページは、その図のPNGも添付してから貼る。生成された画像で図が崩れたら、`tools/gakushu_manga/paste_fig.py` で正確な図を枠に貼り直す。

## 1ページ目：扉：規約敷地の規約の廃止

ねらい：問いを1枚の絵で見せ、生徒が自信満々で罠に向かう姿で興味を引く。

```
Draw page 1 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      words inside the drawing (exactly these, nothing else): 「規約敷地の規約の廃止」、「駐車場を敷地から外したら？」
PANEL 2 (wide short strip across the bottom): The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「7番2は敷地権消滅！」
      - speech bubble from the TEACHER (tail points at the teacher): 「……持分はなくなった？」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 2ページ目：問題の場面

ねらい：登記記録と事実関係から、7番2の土地がどうなったのかをつかむ。

```
Draw page 2 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「7番2を敷地から外した」
      words inside the drawing (exactly these, nothing else): 「7番1：建物が建っている土地」、「7番2：規約で敷地にした駐車場」、「令和8年9月5日：理事会で議題に」、「令和8年9月30日：集会で規約を廃止」、「令和8年10月15日：売買契約（代金はまだ）」
PANEL 2 (wide, bottom): The student nods while taking notes; the teacher raises one wing.
      characters: student left, teacher right
      - speech bubble from the TEACHER (tail points at the teacher): 「7番2はまだ全員の共有よ」
      - speech bubble from the STUDENT (tail points at the student): 「売ってもいないんですね」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 3ページ目：つまずき：非敷地権

ねらい：生徒が誤答し、先生が止める。読者も一緒に立ち止まる。

```
Draw page 3 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      - speech bubble from the STUDENT (tail points at the student): 「7番2は敷地権消滅！」
PANEL 2 (small, top right): The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.
      characters: teacher only
      - speech bubble from the TEACHER (tail points at the teacher): 「待ちなさい！」
PANEL 3 (very large, bottom two thirds): The teacher holds up a giant card toward the reader; the student, on the left, sweats and leans back in surprise. On the card, a parking lot still held by many owners, with a dotted line cut between it and the condominium building.
      characters: student left, teacher right, both medium size
      - speech bubble from the TEACHER (tail points at the teacher): 「7番2の持分はまだある？」
      - speech bubble from the STUDENT (tail points at the student): 「全員の共有のまま……」
      words inside the drawing (exactly these, nothing else): 「権利は残っている」、「分けて処分できるようになっただけ」、「→ 原因は「非敷地権」」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 4ページ目：登記の目的

ねらい：「登記の目的」の欄に何を書くかと、その理由をつかむ。

```
Draw page 4 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「根拠：令別表十五の項・法第51条」
      words inside the drawing (exactly these, nothing else): 「【登記の目的】」、「区分建物表題部変更登記」
PANEL 2 (wide, bottom): The student asks with her pencil raised; the teacher answers with one wing pointing at the board.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「土地の登記を申請？」
      - speech bubble from the TEACHER (tail points at the teacher): 「敷地権は区分建物の表題部に載るの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 5ページ目：添付情報

ねらい：「添付情報」の欄に何を書くかと、その理由をつかむ。

```
Draw page 5 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「根拠：令別表十五の項・令第7条」
      words inside the drawing (exactly these, nothing else): 「【添付情報】」、「規約廃止証明情報」、「代理権限証明情報」
PANEL 2 (wide, bottom): The student asks with her pencil raised; the teacher answers with one wing pointing at the board.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「売買契約書も？」
      - speech bubble from the TEACHER (tail points at the teacher): 「規約廃止証明情報だけでいいの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 6ページ目：申請人（所有権の登記名義人）の住所・氏名

ねらい：「申請人（所有権の登記名義人）の住所・氏名」の欄に何を書くかと、その理由をつかむ。

```
Draw page 6 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「根拠：法第51条」
      words inside the drawing (exactly these, nothing else): 「【申請人（所有権の登記名義人）の住所・氏名】」、「A市B町六丁目7番1号　岡田良子」
PANEL 2 (wide, bottom): The student asks with her pencil raised; the teacher answers with one wing pointing at the board.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「理事長として申請？」
      - speech bubble from the TEACHER (tail points at the teacher): 「302号室の名義人としてよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 7ページ目：書き写す欄

ねらい：問題文に書いてあるとおりに写す欄をまとめて確かめる。

```
Draw page 7 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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

## 8ページ目：一棟の建物と敷地の表示

ねらい：「敷地権の目的である土地の表示」の表の行ごとの書き方をつかむ。

```
Draw page 8 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-27_hyou_tochi.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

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
      FIGURE SLOT (critical): the attached image 「PM-27_hyou_tochi.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-27_hyou_tochi.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x364 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「名称があるので構造・床面積は空欄」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the values are highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「【符号1の行】」、「符号：1」、「所在及び地番：A市B町六丁目7番1」、「地目：宅地」、「地積（㎡）：820.45」、「【符号2の行】」、「符号：2」、「所在及び地番：A市B町六丁目7番2」、「地目：宅地」、「地積（㎡）：210.30」、「【一棟の建物の表示】」、「所在：A市B町六丁目7番地1」、「建物の名称：Fパレス」
PANEL 3 (short strip, bottom): The student points at the highlighted row; the teacher explains.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「7番2も書くの？」
      - speech bubble from the TEACHER (tail points at the teacher): 「変更前の土地を両方書くの」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 9ページ目：区分した建物と敷地権の表示

ねらい：「敷地権の表示」の表の行ごとの書き方をつかむ。

```
Draw page 9 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-27_hyou_shiki.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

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
      FIGURE SLOT (critical): the attached image 「PM-27_hyou_shiki.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-27_hyou_shiki.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 944x364 pixels with its top-left corner at x=40, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「変わる符号2の行にだけ原因」
PANEL 2 (wide, middle): A whiteboard with short lines in dark navy; the values are highlighted in yellow.
      words inside the drawing (exactly these, nothing else): 「【符号1の行】」、「符号：1」、「敷地権の種類：所有権」、「敷地権の割合：10000分の412」、「【符号2の行】」、「符号：2」、「敷地権の種類：所有権」、「敷地権の割合：10000分の412」、「原因及びその日付：令和8年9月30日非敷地権」、「【区分した建物の表示】」、「家屋番号：7番1の302」、「種類：居宅」、「構造：鉄筋コンクリート造1階建」、「床面積（㎡）：3階部分　72.18」
PANEL 3 (short strip, bottom): The student points at the highlighted row; the teacher explains.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「理事会の9月5日？」
      - speech bubble from the TEACHER (tail points at the teacher): 「規約を廃止した集会の9月30日よ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 3 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 10ページ目：答えの完成形

ねらい：記入を終えた申請書の全体を、正確な図で見直す。

```
Draw page 10 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

ATTACHED FIGURE(S) FOR THIS PAGE: 「PM-27_kansei.png」 (exact diagrams to be pasted in unchanged; they are not character sheets).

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
      FIGURE SLOT (critical): the attached image 「PM-27_kansei.png」 (the same file is at https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-27_kansei.png) is an exact figure made in advance. Inside this panel, keep a white rectangle exactly 923x1150 pixels with its top-left corner at x=50, y=110 of the page, and place that image into the rectangle exactly as it is, scaled to fit the rectangle. Do NOT redraw, retrace, simplify, translate, recolor, crop, flip, or rotate it; keep every line, dot, letter, and number in it unchanged; add nothing inside the rectangle. Characters, bubbles, and narration boxes must stay outside the rectangle.
      narration box (rectangular, cream fill, dark navy text, top-left corner of the panel): 「記入し終えた申請書」
PANEL 2 (short strip, bottom): The student holds up her finished sheet; the teacher gives a small nod.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「全部うまった！」
      - speech bubble from the TEACHER (tail points at the teacher): 「符号1の原因が空欄か見直して」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy. The text inside an attached figure image is part of that image: keep it exactly as it is and do not add to it.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; each attached figure sits unchanged in its rectangle with nothing drawn over it; fully opaque. Deliver the first image as it is.
```

## 11ページ目：まとめ：この問題のポイント

ねらい：結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。

```
Draw page 11 of 11 of a Japanese educational comic (gakushu manga) for adult exam learners. One page only, exactly 1024x1536 pixels (2:3 portrait), full color, fully opaque background.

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
      words inside the drawing (exactly these, nothing else): 「この問題のポイント」、「規約敷地の廃止は区分建物表題部変更登記」、「原因は「非敷地権」（消滅ではない）」、「日付は集会で規約を廃止した9月30日」、「添付は規約廃止証明情報」、「申請人は302号室の岡田良子」
PANEL 2 (wide, bottom): The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.
      characters: student left, teacher right
      - speech bubble from the STUDENT (tail points at the student): 「消滅の罠、もう平気！」
      - speech bubble from the TEACHER (tail points at the teacher): 「権利が残っているかを見るのよ」

## 4. Text rules
The only text on the page is the strings in section 3, each reproduced exactly, character for character, in clear horizontal Japanese lettering large enough to read on a smartphone. No other words, numbers, letters, sound effects written as text, or signs. Cartoon marks ！ and ？ beside faces are decoration. Standard Japanese (Jōyō) kanji forms only, never Simplified or Traditional Chinese variants. Bubbles in one panel are read top to bottom in the listed order. Color meaning: check marks and correct = BLUE, crosses and wrong = RED, emphasis = yellow highlighter, neutral = dark navy.

## 5. Quality check (apply silently while drawing)
Exactly 2 panels in the described layout; every string exactly as written and nothing else; no name or role word; every bubble tail points at its own speaker; the student matches sheets I-01, I-02, I-03 and is drawn in the bird teacher's style; she has exactly two arms and two hands; pictograms have no faces; fully opaque. Deliver the first image as it is.
```

## 見出し画像（note用 1280×670）

```
Create a landscape note.com header image for a Japanese educational comic article, exactly 1280x670 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「毎晩ドリル　漫画で解説」; line 2 large, the key word in reddish orange 「規約敷地の規約を廃止したときの申請書」; subtitle in a light-blue rounded band 「敷地でなくなっても権利は残る」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a condominium building next to a parking lot, with a register sheet and an application form on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```

## 見出し画像（Instagram用 1080×1440）

```
Create a portrait Instagram (3:4) header image for a Japanese educational comic article, exactly 1080x1440 pixels, fully opaque.

TEXT (only these three strings, exactly): line 1 on a pale yellow marker band 「毎晩ドリル　漫画で解説」; line 2 large, the key word in reddish orange 「規約敷地の規約を廃止したときの申請書」; subtitle in a light-blue rounded band 「敷地でなくなっても権利は残る」. No other words, digits, or Latin letters.

CHARACTERS: exactly two. THE TEACHER: the plump, round bird teacher in the attached sheets キャラクターシート_トリ先生_01, _02, _03 (round red glasses, blue shirt, red neckerchief, wings used as hands). Sharp-tongued but caring: exasperated, scolding-yet-warm expressions. Place him lower right of center. THE STUDENT: the young woman in the attached sheets キャラクターシート_I-01, I-02, I-03. Copy her face, hairstyle, hair color, outfit, and proportions from those three sheets exactly; never use the look of any other student character. Redraw her in exactly the same art style as the bird teacher's sheets (same line weight, same flat pastel coloring, same head-to-body ratio) so both look like they come from one comic. Earnest, straightforward, and lively; she falls into the exam writer's traps and reacts big (confident, startled, sweating, realizing, relieved). Correct anatomy: one head, one torso, exactly one left arm and one right arm, two hands with five fingers each. Place her lower left of center. Free, natural poses that fit the topic, different each time; both fully visible, faces clear of the title. No names or role words anywhere.

STYLE: the bird teacher's flat pastel style; the topic scene (a condominium building next to a parking lot, with a register sheet and an application form on a desk) fades softly into the left and right edges with no text in it. Do not imitate any existing manga series.

Final check: only the three strings; standard Japanese kanji; exactly two characters; fully opaque. Deliver the first image as it is.
```
