# ChatGPT用プロンプト（全文入り・A版）令和8年度 第1問 イ　note用（1080×1920）

試作を重ねた最後の版（ひっかけの型は太い赤枠・26pxの太字、左右のマスは同じ366px）。

```
Create a Japanese-language infographic, 1080x1920 pixels, portrait 9:16 (a tall explainer graphic for a note article), clean flat-design style with soft pastel
colors, rounded boxes, thin dark outlines, generous white space, and large legible text.

FORMAT (note用): the canvas is 1080x1920 pixels. Keep every text and every shape inside a margin of 54 px on the left and right and 72 px at the top and bottom;
fill the margin with the opaque background only. The layout must fit the canvas height: shrink the
illustrations and the gaps, never the text, and never let any text run outside its box.

HEADER LOCK (critical): the header is a fixed block of exactly TWO centred lines at the top, measured on a 1080 px wide canvas (the pixel values are the same for every canvas height), in a heavy rounded Japanese gothic (Noto Sans JP Black / ExtraBold style), near-black (#1A1A1A) on the plain cream background (#F7F3EE). Do not draw a band, frame or box behind the header, and do not draw any other title.
  Line 1 = the Subtitle (the year, question number and 肢 only, e.g. 令和8年度 第1問 ア; never write 午後の部 or 午前の部): font size 35 px, vertical centre at y = 70 px.
  Line 2 = the Topic line: font size 26 px (the SAME size as the text inside the full-text box below; still heavy weight), one line only (never wrap it); vertical centre at y = 116 px.
  The line pitch is 46 px; the two lines are tightly stacked with no empty gap. The header block runs from y = 52 px to y = 130 px, and the full-text box of the 肢 starts at y = 150 px. There is NO empty band above line 1 and NO empty band under line 2. Do not enlarge any header line to fill space.

Subtitle (header line 1): 「令和8年度 第1問 イ」
Topic (header line 2): 「民法第162条・第187条　占有の承継と時効の期間」

FULL TEXT BOX: directly under the header (no chips, no arrows, no flow diagram, no question title), one wide rounded box
with a thin grey (#8A8F96) outline and white fill, the full width between the margins. Above its top-left corner, a small
grey label 「肢の全文」. Inside the box, the full text of the 肢 in 26 px regular dark text (#1A1A1A), left-aligned, as ONE continuous paragraph
with NO line breaks of its own: let it wrap naturally at the right edge of the box, filling each line to the end (never shrink
the text below 24 px). The paragraph is the following three parts joined with nothing in between:
  「Aは、甲土地がB所有であることを知りながら、平穏に、かつ、公然と、甲土地の自主占有を開始し、その3年後、甲土地がA所有であると過失なく信じたCに対して甲土地を売却して引き渡した。この場合において、Cが、平穏に、かつ、公然と、甲土地の自主占有を開始し、」
  「7年が経過したときは、」 (only this part in bold red #C8432F, inline in the same paragraph, because it is the part that does not match the law; do not start a new line before or after it)
  「Cは、甲土地の所有権を時効により取得することができる。」
Leave a gap of about 24 px under the box.

LAYOUT: under the full-text box, a comparison table of exactly
5 horizontal rows (one rounded card per row, equal gaps of about 12 px). Above the table, two column labels in 30 px bold grey (#5D6B78):
「条文の言葉」 over the left cells and 「肢の言葉」 over the right cells. Do not put any tag, badge or label such as
判例・先例・実務 inside the cells; the column label is the only place that says where the left text comes from.
ROW HEIGHT (critical): the 5 rows together fill ALL the space down to the conclusion strip (the unbroken full-text paragraph and
the 56 px conclusion strip leave extra height; give all of it to the 5 rows). Make the rows the same height when the texts allow it.
Fitting the words comes first: if equal heights would squeeze any text, give the extra height to the rows that need it, so that
every word written for the row (frame name, both cells and the grey note) sits fully inside its card at the given size.
Never cut, shorten or shrink a text to keep the rows equal.
Each row has 4 parts from left to right, with FIXED column widths inside the 972 px row: the frame name in bold (150 px; keep each
frame name on ONE line, e.g. 「どんなとき」 and 「いつまでに」 are never split), the 条文の言葉 text (left cell, 366 px), a large mark ○ or ×
in the middle (90 px), and the 肢 text (right cell, 366 px). The left and right cells are exactly the same width; centre each
column label over its own cell. Text in the cells is about 26 px (note version
may be 30 px); the frame name about 28 px bold. A long cell text wraps inside its cell; never shrink it below 22 px.
Centre the text of each cell vertically in its row.
  Row 「どんなとき」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「自己の占有に前の占有者の占有を併せて主張することができる」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「甲土地がA所有であると過失なく信じたCに対して甲土地を売却して引き渡した」
    small grey note under the 肢 text: 「CはAの占有を引き継いだ」
  Row 「誰が」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「前の占有者の占有を併せて主張する場合には、その瑕疵をも承継する」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「Aは、甲土地がB所有であることを知りながら」
    small grey note under the 肢 text: 「Aの分を足すと、Aの悪意も引き継ぐ」
  Row 「何を」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「他人の物を占有した者は、その所有権を取得する」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「甲土地の所有権を時効により取得」
  Row 「いつまでに」: red (#C8432F) outline and pale red fill, the 肢 text in bold red.
    left cell (条文の言葉): 「二十年間、所有の意思をもって」
    centre mark: a large 「×」 in red
    right cell (肢の言葉): 「7年が経過したときは」
    small grey note under the 肢 text: 「Aの分を足すと20年、Cだけなら10年。7年はどちらにも足りない」
  Row 「義務か」: blue (#2F6FB5) outline and white fill.
    left cell (条文の言葉): 「その所有権を取得する」
    centre mark: a large 「○」 in blue
    right cell (肢の言葉): 「取得することができる」

At the bottom, one SMALL conclusion strip (critical sizes): exactly 56 px tall, the full width between the margins, white fill,
a thick red (#C8432F) outline, corner radius about 12 px. Inside it, one centred line of text in bold red (#C8432F), set in the
same font and the same 26 px size as the paragraph inside the full-text box (bold, but not larger; not a heading style). Each character of this line must be the same height as a character of the full-text paragraph; the whole line is only
about 470 px wide (about 18 characters of that paragraph). Do not enlarge this text or this strip to fill space:
  「ひっかけの型：数字・期間のすり替え」
The rows end just above this strip (a gap of about 16 px), and the strip ends at the bottom margin (y = 1848 px).

No people or characters. Small flat icons are allowed only next to the two column labels (a law book next to 条文の言葉,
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
mismatch/いいえ everywhere, that there is no figure number and no footer. Confirm the full-text box is one unbroken paragraph that wraps only at the box edge, with only 「7年が経過したときは、」 in bold red. Confirm the header is the fixed block described in HEADER LOCK (two centred lines: line 1 = the year, question and 肢 at 35 px, y = 70 px; line 2 = the topic at 26 px, y = 116 px, the same size as the full-text box; no other title, no 午後の部 or 午前の部, no row of chips or arrows under the header; the full-text box comes right under the header). Confirm the table has exactly 5 rows in the given order with every word fully inside its card, the left and right cells the same width (366 px each), each frame name on one line, only the いつまでに row is red, no 判例・先例・実務 tag inside any cell, and the only text under the table is the one conclusion strip. Put the strip next to a line of the full-text paragraph in your mind and compare: its characters must be the same height (bold, but not larger), and the strip must be only 56 px tall; if it is larger, make it smaller and give the freed height to the 5 rows.
```
