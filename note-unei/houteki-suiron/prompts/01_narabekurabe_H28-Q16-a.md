# 並べ比べ図（Instagramの単発図解）　平成28年度 第16問 ア

条文（不動産登記法第47条第2項）と肢を5つの枠に並べ、ずれた枠を赤で示す。正誤は枠の判定から機械で出し、バンクの正誤と一致を確かめた（`src/build.py`）。レイアウトの見本として `out/slot_H28-Q16-ア.png`（HTMLで描いたもの）をChatGPTに一緒に渡すと、配置が安定する。

## note用（1080×1920）

```
Create a Japanese-language infographic, 1080x1920 pixels, portrait 9:16 (a tall explainer graphic for a note article), clean flat-design style with soft pastel
colors, rounded boxes, thin dark outlines, generous white space, and large legible text.

FORMAT (note用): the canvas is 1080x1920 pixels. Keep every text and every shape inside a margin of 54 px on the left and right and 72 px at the top and bottom;
fill the margin with the opaque background only. The layout must fit the canvas height: shrink the
illustrations and the gaps, never the text, and never let any text run outside its box.

HEADER LOCK (critical): the header is a fixed block of exactly THREE centred lines at the top, measured on a 1080 px wide canvas (the pixel values are the same for every canvas height), in a heavy rounded Japanese gothic (Noto Sans JP Black / ExtraBold style), near-black (#1A1A1A) on the plain cream background (#F7F3EE). Do not draw a band, frame or box behind the header.
  Line 1 = the first Title line (the question title): font size 62 px, about 800 px wide (about 74% of the canvas width), vertical centre at y = 80 px. The title must stay on ONE line (never wrap it into two lines): if it would be wider than 990 px, reduce the font size until it fits on that one line (not below 36 px).
  Line 2 = the second Title line (the topic list): font size 45 px, one line only, about 990 px wide (about 92% of the canvas width, left and right ends about 45 px from the edges); if the text would be wider than 990 px, reduce the font size until it fits (not below 36 px), never wrap it; vertical centre at y = 148 px.
  Line 3 = the Subtitle (the year and question number only, e.g. 令和3年度 第3問; never write 午後の部 or 午前の部): font size 35 px, about 330 px wide, vertical centre at y = 204 px.
  The line pitch is 68 px (line 1 to line 2) and 56 px (line 2 to line 3); the three lines are tightly stacked with no empty gap between them. The whole header block runs from y = 48 px (top of line 1) to y = 223 px (bottom of line 3), i.e. about 175 px tall, and the first group header or card starts at y = 245 px. There is NO empty band above line 1 and NO empty band between line 3 and the first group header or card. Do not enlarge any header line to fill space.

Title line 1: 「合併した会社の名義で表題登記？」
Title line 2: 「不動産登記法第47条第2項　表題部所有者は誰か」
Subtitle: 「平成28年度 第16問 ア」

LAYOUT: directly under the header, a row of three small rounded chips joined by arrows (→), reading left to right:
「条文を枠に分ける」 → 「肢を同じ枠に入れる」 → 「ずれた枠を探す」. Each chip text stays on ONE line.

Then a comparison table of exactly 5 horizontal rows (one rounded card per row, equal gaps). Above the table, two
small grey column labels: 「条文の言葉」 over the left cells and 「肢の言葉」 over the right cells.
Each row has 4 parts from left to right: the frame name in bold (about 150 px wide), the law text (left cell),
a large mark ○ or × in the middle, and the 肢 text (right cell). Text in the cells is about 26 px (note version
may be 30 px); the frame name about 28 px bold.
  Row 「どんなとき」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「区分建物である建物を新築した場合において、その所有者について相続その他の一般承継があったとき」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「区分建物である建物を新築した株式会社Ａを株式会社Ｂが吸収合併したとき」
    small grey note under the 肢 text: 「吸収合併は一般承継」
  Row 「誰が」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「相続人その他の一般承継人」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「株式会社Ｂ」
    small grey note under the 肢 text: 「合併したＢは一般承継人なので申請できる」
  Row 「何を」: red (#C8432F) outline and pale red fill, the 肢 text in bold red.
    left cell (条文の言葉): 「被承継人を表題部所有者とする当該建物についての表題登記」
    centre mark: a large 「×」 in red
    right cell (肢の言葉): 「同社を表題部所有者とする区分建物の表題登記」
    small grey note under the 肢 text: 「表題部所有者は新築したＡ（被承継人）。Ｂではない」
  Row 「いつまでに」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「（期限の定めはない）」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「（書かれていない）」
  Row 「義務か」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「表題登記を申請することができる」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「表題登記を申請することができる」

At the bottom, one conclusion box with a thick dark outline, centred text in 3 lines:
  「ずれた枠：何を」
  「ひっかけの型：主語のすり替え」
  「この肢は誤り」 (the word 誤り in red)

No people or characters. Small flat icons are allowed only in the empty corners (a law book next to 条文の言葉,
a question sheet next to 肢の言葉) and must not contain any letters.

COLOR RULE (critical): blue (#2F6FB5) always means はい / matches the law / the procedure goes ahead, and red
(#C8432F) always means いいえ / does not match the law / rejected (却下). In a flowchart, the arrow labelled はい is
blue and the arrow labelled いいえ is red, whatever box it leads to; the outline of each box follows its own meaning. Never use green for はい or for a correct item. Use soft pastel tints of the same
blue and red as card backgrounds; keep the text dark.

NO NUMBERING: do not draw any figure number (図1 etc.), numbered circle or numbered badge anywhere. Do not draw any
footer, account name, URL, hashtag, logo, watermark or call-to-action text.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only — hiragana, katakana, and Jōyō
(regular Japanese) kanji. Do NOT use Simplified Chinese characters or Traditional Chinese characters under any
circumstances, even if a character looks similar; every glyph must match the standard Japanese Jōyō form
stroke-for-stroke. Do NOT render Korean Hangul or any stray or decorative glyphs. Reproduce the exact text strings
given in 「」 in this prompt verbatim — do not paraphrase, translate, summarize, shorten, or substitute any characters, and do
not add any text that is not given in this prompt. Pay special attention to the kanji 誤・訂・錯・記・登・継・権・義・務・却・該,
which have visually similar Simplified Chinese counterparts — always draw the standard Japanese form.

DIAGRAM TEXT RULE (critical): the only text allowed inside the diagram is the specified words (絵の中に入れる文字は、
指定した語だけ). This is an instruction, never text to draw. Inside boxes, diamonds, arrows, papers and icons, render
ONLY the words written in 「」 in this prompt, each one large, clear and exactly as written. Do not invent labels.

BACKGROUND REQUIREMENT: the whole canvas has an opaque, plain cream background (#F7F3EE). No transparency, no
checkerboard, no photo or textured background.

Final check: before finishing, confirm that every Japanese string matches the 「」 text exactly character by
character, that no Simplified or Traditional Chinese glyph appears, that blue means match/はい and red means
mismatch/いいえ everywhere, that there is no figure number and no footer. Confirm the header is the fixed block described in HEADER LOCK (three centred lines of 62 / 45 / 35 px at y = 80 / 148 / 204 px, no 午後の部 or 午前の部, no empty gap or band, first card at y = 245 px). Confirm the table has exactly 5 rows in the given order and only the 何を row is red.
```

## Instagram用（1080×1440）

```
Create a Japanese-language infographic, EXACTLY 1080x1440 pixels, portrait 3:4 (an Instagram feed post; NOT 9:16), clean flat-design style with soft pastel
colors, rounded boxes, thin dark outlines, generous white space, and large legible text.

FORMAT (Instagram用): the canvas is EXACTLY 1080x1440 pixels. Keep every text and every shape inside a margin of 54 px on the left and right and 72 px at the top and bottom;
fill the margin with the opaque background only. The layout must fit the canvas height: shrink the
illustrations and the gaps, never the text, and never let any text run outside its box.

HEADER LOCK (critical): the header is a fixed block of exactly THREE centred lines at the top, measured on a 1080 px wide canvas (the pixel values are the same for every canvas height), in a heavy rounded Japanese gothic (Noto Sans JP Black / ExtraBold style), near-black (#1A1A1A) on the plain cream background (#F7F3EE). Do not draw a band, frame or box behind the header.
  Line 1 = the first Title line (the question title): font size 62 px, about 800 px wide (about 74% of the canvas width), vertical centre at y = 80 px. The title must stay on ONE line (never wrap it into two lines): if it would be wider than 990 px, reduce the font size until it fits on that one line (not below 36 px).
  Line 2 = the second Title line (the topic list): font size 45 px, one line only, about 990 px wide (about 92% of the canvas width, left and right ends about 45 px from the edges); if the text would be wider than 990 px, reduce the font size until it fits (not below 36 px), never wrap it; vertical centre at y = 148 px.
  Line 3 = the Subtitle (the year and question number only, e.g. 令和3年度 第3問; never write 午後の部 or 午前の部): font size 35 px, about 330 px wide, vertical centre at y = 204 px.
  The line pitch is 68 px (line 1 to line 2) and 56 px (line 2 to line 3); the three lines are tightly stacked with no empty gap between them. The whole header block runs from y = 48 px (top of line 1) to y = 223 px (bottom of line 3), i.e. about 175 px tall, and the first group header or card starts at y = 245 px. There is NO empty band above line 1 and NO empty band between line 3 and the first group header or card. Do not enlarge any header line to fill space.

Title line 1: 「合併した会社の名義で表題登記？」
Title line 2: 「不動産登記法第47条第2項　表題部所有者は誰か」
Subtitle: 「平成28年度 第16問 ア」

LAYOUT: directly under the header, a row of three small rounded chips joined by arrows (→), reading left to right:
「条文を枠に分ける」 → 「肢を同じ枠に入れる」 → 「ずれた枠を探す」. Each chip text stays on ONE line.

Then a comparison table of exactly 5 horizontal rows (one rounded card per row, equal gaps). Above the table, two
small grey column labels: 「条文の言葉」 over the left cells and 「肢の言葉」 over the right cells.
Each row has 4 parts from left to right: the frame name in bold (about 150 px wide), the law text (left cell),
a large mark ○ or × in the middle, and the 肢 text (right cell). Text in the cells is about 26 px (note version
may be 30 px); the frame name about 28 px bold.
  Row 「どんなとき」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「区分建物である建物を新築した場合において、その所有者について相続その他の一般承継があったとき」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「区分建物である建物を新築した株式会社Ａを株式会社Ｂが吸収合併したとき」
    small grey note under the 肢 text: 「吸収合併は一般承継」
  Row 「誰が」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「相続人その他の一般承継人」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「株式会社Ｂ」
    small grey note under the 肢 text: 「合併したＢは一般承継人なので申請できる」
  Row 「何を」: red (#C8432F) outline and pale red fill, the 肢 text in bold red.
    left cell (条文の言葉): 「被承継人を表題部所有者とする当該建物についての表題登記」
    centre mark: a large 「×」 in red
    right cell (肢の言葉): 「同社を表題部所有者とする区分建物の表題登記」
    small grey note under the 肢 text: 「表題部所有者は新築したＡ（被承継人）。Ｂではない」
  Row 「いつまでに」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「（期限の定めはない）」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「（書かれていない）」
  Row 「義務か」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「表題登記を申請することができる」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「表題登記を申請することができる」

At the bottom, one conclusion box with a thick dark outline, centred text in 3 lines:
  「ずれた枠：何を」
  「ひっかけの型：主語のすり替え」
  「この肢は誤り」 (the word 誤り in red)

No people or characters. Small flat icons are allowed only in the empty corners (a law book next to 条文の言葉,
a question sheet next to 肢の言葉) and must not contain any letters.

COLOR RULE (critical): blue (#2F6FB5) always means はい / matches the law / the procedure goes ahead, and red
(#C8432F) always means いいえ / does not match the law / rejected (却下). In a flowchart, the arrow labelled はい is
blue and the arrow labelled いいえ is red, whatever box it leads to; the outline of each box follows its own meaning. Never use green for はい or for a correct item. Use soft pastel tints of the same
blue and red as card backgrounds; keep the text dark.

NO NUMBERING: do not draw any figure number (図1 etc.), numbered circle or numbered badge anywhere. Do not draw any
footer, account name, URL, hashtag, logo, watermark or call-to-action text.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only — hiragana, katakana, and Jōyō
(regular Japanese) kanji. Do NOT use Simplified Chinese characters or Traditional Chinese characters under any
circumstances, even if a character looks similar; every glyph must match the standard Japanese Jōyō form
stroke-for-stroke. Do NOT render Korean Hangul or any stray or decorative glyphs. Reproduce the exact text strings
given in 「」 in this prompt verbatim — do not paraphrase, translate, summarize, shorten, or substitute any characters, and do
not add any text that is not given in this prompt. Pay special attention to the kanji 誤・訂・錯・記・登・継・権・義・務・却・該,
which have visually similar Simplified Chinese counterparts — always draw the standard Japanese form.

DIAGRAM TEXT RULE (critical): the only text allowed inside the diagram is the specified words (絵の中に入れる文字は、
指定した語だけ). This is an instruction, never text to draw. Inside boxes, diamonds, arrows, papers and icons, render
ONLY the words written in 「」 in this prompt, each one large, clear and exactly as written. Do not invent labels.

BACKGROUND REQUIREMENT: the whole canvas has an opaque, plain cream background (#F7F3EE). No transparency, no
checkerboard, no photo or textured background.

Final check: before finishing, confirm that every Japanese string matches the 「」 text exactly character by
character, that no Simplified or Traditional Chinese glyph appears, that blue means match/はい and red means
mismatch/いいえ everywhere, that there is no figure number and no footer. Confirm the header is the fixed block described in HEADER LOCK (three centred lines of 62 / 45 / 35 px at y = 80 / 148 / 204 px, no 午後の部 or 午前の部, no empty gap or band, first card at y = 245 px). Confirm the table has exactly 5 rows in the given order and only the 何を row is red.
```
