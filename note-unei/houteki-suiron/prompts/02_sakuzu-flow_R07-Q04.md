# 作図ガイドの判定の流れ図（データから作る）　令和7年度 第4問

5肢で共有する1本の流れ図。ノード・分岐・行き先は `src/data_flow.py` のデータから書き出した。分岐はすべて「はい・いいえ」の2本で行き先があり、前に戻る矢印がないこと、各肢の道をたどった結論から出した正誤がバンクと一致することを機械で確かめた。既存の記事（`note-articles/r7-mondai/q04-chizu-teisei.md`）の⑤は変えていない。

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

Title line 1: 「地図訂正は誰がどこまで直せるか」
Title line 2: 「不動産登記規則第16条　申出・職権・却下を1本の流れ図で」
Subtitle: 「令和7年度 第4問」

ONE shared flowchart (判定の流れ図) for all five choices ア〜オ, read from top to bottom. Two vertical lanes:
the LEFT lane (wide, about 70% of the width) is the route of 所有者の側 (the 申出), the RIGHT lane (about 30%) is the
route of 登記官 (職権). Every arrow goes downward or sideways; NO arrow ever goes back up to an earlier box (no loop).
Every diamond has exactly two outgoing arrows, はい and いいえ, and each goes to its own box written below.
Diamonds contain short text on at most two lines; enlarge the diamond rather than shrinking the text below 26 px.

Boxes and arrows (draw exactly these, with exactly this text). The names START, B0, P1, D1, D2, D3, M1, M2, E12,
E13_2, E13_6 and E15 are only labels used in this instruction to connect the boxes: NEVER draw these names.
  START (rounded rectangle, top centre): 「地図の区画・地番に誤りがある」 → arrow down to B0.
  B0 (diamond): 「誰が直す？」. Two arrows: to the RIGHT labelled 「登記官」 → E15; DOWN/LEFT labelled 「所有者の側」 → P1. (These two arrows are both drawn in dark grey, not blue/red, because this diamond is a choice of route, not a yes/no test.)
  E15 (rounded rectangle, right column, blue outline): 「職権で訂正できる」 with a small grey reference 「15項」 under it
  P1 (rectangle, left column): 「申出は『できる』（義務も期限もない）」 with a small grey reference 「1項」 under it → arrow down to D1.
  D1 (diamond): 「申し出る人は、表題部所有者・所有権の登記名義人・その一般承継人か」 with a small grey reference 「1項」 under it. Arrow labelled 「はい」 in blue → D2; arrow labelled 「いいえ」 in red → E13_2.
  D2 (diamond): 「地積にも錯誤があるか」 with a small grey reference 「2項」 under it. Arrow labelled 「はい」 in blue → M2; arrow labelled 「いいえ」 in red → M1.
  D3 (diamond): 「直すと、ほかの土地の区画も動くか」 with a small grey reference 「13項6号」 under it. Arrow labelled 「はい」 in blue → E13_6; arrow labelled 「いいえ」 in red → E12.
  E13_2 (rounded rectangle (end), red outline): 「却下（申出の権限がない）」 with a small grey reference 「13項2号」 under it
  M2 (rectangle, blue outline): 「地積更正の登記の申請と併せて申し出る」 with a small grey reference 「2項」 under it → arrow down to D3
  M1 (rectangle, blue outline): 「申出だけでできる」 with a small grey reference 「1項」 under it → arrow down to D3
  E13_6 (rounded rectangle (end), red outline): 「却下（申出では直せない）」 with a small grey reference 「13項6号」 under it
  E12 (rounded rectangle (end), blue outline): 「誤りがあれば訂正される」 with a small grey reference 「12項」 under it

CHOICE TAGS: five small pill-shaped tags, each with a white fill and a thick outline, pinned to the flowchart with a
short thin leader line. The pill shows the 肢 name in bold and the short label after it:
  Tag 「肢ア」 with the short label 「義務？期限？」: pinned next to the box 「申出は『できる』（義務も期限もない）」
  Tag 「肢イ」 with the short label 「職権でも直せる？」: pinned on the 「登記官」 arrow leaving the diamond 「誰が直す？」
  Tag 「肢ウ」 with the short label 「地積が合っていたら？」: pinned on the 「いいえ」 arrow leaving the diamond 「地積にも錯誤があるか」
  Tag 「肢エ」 with the short label 「ほかの土地も動くなら？」: pinned on the 「はい」 arrow leaving the diamond 「直すと、ほかの土地の区画も動くか」
  Tag 「肢オ」 with the short label 「共有者の1人だけで？」: pinned on the 「はい」 arrow leaving the diamond 「申し出る人は、表題部所有者・所有権の登記名義人・その一般承継人か」
Do NOT draw ○ or × on the tags (the answer is not shown on this chart; the reader follows the route).

The boxes reached by a route that ends in 却下 have a red outline; the boxes where the correction can go ahead
have a blue outline. No people or characters.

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
mismatch/いいえ everywhere, that there is no figure number and no footer. Confirm the header is the fixed block described in HEADER LOCK (three centred lines of 62 / 45 / 35 px at y = 80 / 148 / 204 px, no 午後の部 or 午前の部, no empty gap or band, first card at y = 245 px). Confirm every diamond has exactly two outgoing arrows (はい in blue, いいえ in red) and no arrow points back upward.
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

Title line 1: 「地図訂正は誰がどこまで直せるか」
Title line 2: 「不動産登記規則第16条　申出・職権・却下を1本の流れ図で」
Subtitle: 「令和7年度 第4問」

ONE shared flowchart (判定の流れ図) for all five choices ア〜オ, read from top to bottom. Two vertical lanes:
the LEFT lane (wide, about 70% of the width) is the route of 所有者の側 (the 申出), the RIGHT lane (about 30%) is the
route of 登記官 (職権). Every arrow goes downward or sideways; NO arrow ever goes back up to an earlier box (no loop).
Every diamond has exactly two outgoing arrows, はい and いいえ, and each goes to its own box written below.
Diamonds contain short text on at most two lines; enlarge the diamond rather than shrinking the text below 26 px.

Boxes and arrows (draw exactly these, with exactly this text). The names START, B0, P1, D1, D2, D3, M1, M2, E12,
E13_2, E13_6 and E15 are only labels used in this instruction to connect the boxes: NEVER draw these names.
  START (rounded rectangle, top centre): 「地図の区画・地番に誤りがある」 → arrow down to B0.
  B0 (diamond): 「誰が直す？」. Two arrows: to the RIGHT labelled 「登記官」 → E15; DOWN/LEFT labelled 「所有者の側」 → P1. (These two arrows are both drawn in dark grey, not blue/red, because this diamond is a choice of route, not a yes/no test.)
  E15 (rounded rectangle, right column, blue outline): 「職権で訂正できる」 with a small grey reference 「15項」 under it
  P1 (rectangle, left column): 「申出は『できる』（義務も期限もない）」 with a small grey reference 「1項」 under it → arrow down to D1.
  D1 (diamond): 「申し出る人は、表題部所有者・所有権の登記名義人・その一般承継人か」 with a small grey reference 「1項」 under it. Arrow labelled 「はい」 in blue → D2; arrow labelled 「いいえ」 in red → E13_2.
  D2 (diamond): 「地積にも錯誤があるか」 with a small grey reference 「2項」 under it. Arrow labelled 「はい」 in blue → M2; arrow labelled 「いいえ」 in red → M1.
  D3 (diamond): 「直すと、ほかの土地の区画も動くか」 with a small grey reference 「13項6号」 under it. Arrow labelled 「はい」 in blue → E13_6; arrow labelled 「いいえ」 in red → E12.
  E13_2 (rounded rectangle (end), red outline): 「却下（申出の権限がない）」 with a small grey reference 「13項2号」 under it
  M2 (rectangle, blue outline): 「地積更正の登記の申請と併せて申し出る」 with a small grey reference 「2項」 under it → arrow down to D3
  M1 (rectangle, blue outline): 「申出だけでできる」 with a small grey reference 「1項」 under it → arrow down to D3
  E13_6 (rounded rectangle (end), red outline): 「却下（申出では直せない）」 with a small grey reference 「13項6号」 under it
  E12 (rounded rectangle (end), blue outline): 「誤りがあれば訂正される」 with a small grey reference 「12項」 under it

CHOICE TAGS: five small pill-shaped tags, each with a white fill and a thick outline, pinned to the flowchart with a
short thin leader line. The pill shows the 肢 name in bold and the short label after it:
  Tag 「肢ア」 with the short label 「義務？期限？」: pinned next to the box 「申出は『できる』（義務も期限もない）」
  Tag 「肢イ」 with the short label 「職権でも直せる？」: pinned on the 「登記官」 arrow leaving the diamond 「誰が直す？」
  Tag 「肢ウ」 with the short label 「地積が合っていたら？」: pinned on the 「いいえ」 arrow leaving the diamond 「地積にも錯誤があるか」
  Tag 「肢エ」 with the short label 「ほかの土地も動くなら？」: pinned on the 「はい」 arrow leaving the diamond 「直すと、ほかの土地の区画も動くか」
  Tag 「肢オ」 with the short label 「共有者の1人だけで？」: pinned on the 「はい」 arrow leaving the diamond 「申し出る人は、表題部所有者・所有権の登記名義人・その一般承継人か」
Do NOT draw ○ or × on the tags (the answer is not shown on this chart; the reader follows the route).

The boxes reached by a route that ends in 却下 have a red outline; the boxes where the correction can go ahead
have a blue outline. No people or characters.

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
mismatch/いいえ everywhere, that there is no figure number and no footer. Confirm the header is the fixed block described in HEADER LOCK (three centred lines of 62 / 45 / 35 px at y = 80 / 148 / 204 px, no 午後の部 or 午前の部, no empty gap or band, first card at y = 245 px). Confirm every diamond has exactly two outgoing arrows (はい in blue, いいえ in red) and no arrow points back upward.
```
