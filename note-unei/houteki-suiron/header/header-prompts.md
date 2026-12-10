# 並べ比べ図のnote記事　見出し画像プロンプト（3案）

`gen_header_prompts.py` の生成物（手で直さない）。2026-12-10、ユーザー指示「女性キャラクター1名、デザインを3つ提案」で作成。

- 人物：キャラクターシート **MC-01〜MC-04**（4枚を添付）。年度別の択一の解説記事・条文の逆引き図鑑シリーズと同じMC。並べ比べ図は年度別の全肢の図なので、その系統に合わせた（人柄記事・オープンクエスチョンの I-01〜03 にする場合は、プロンプトの MC-01〜04 の名前を差し替える）。
- 見出しの文字（3案共通）：1行目「五つの枠で見抜く」／2行目「条文と肢の並べ比べ図」（「並べ比べ図」を赤橙）／副題「どこがずれたら誤りか、ひと目でわかる」。数字・英字は入れない。
- 図の中身（左＝条文・右＝肢、5つの枠、ずれた枠が赤）を、紙・表・板の色だけで見せる。〇×の記号や文字は小物に描かせない（崩れるため）。
- note用 1280×670 と Instagram用 1080×1440（3:4）の2種類（共通ルール 2026-11-05）。

## 記事タイトル案（未決定）

1. 【土地家屋調査士試験】条文と肢の並べ比べ図～五つの枠で見抜くひっかけ～
2. 【土地家屋調査士試験】その肢、条文とどこがずれている？並べ比べ図で確かめる
3. 【土地家屋調査士試験】R8第1問_条文と肢の並べ比べ図（年度・問ごとの記事にする場合）

年度・問ごとの記事にするときは、見出し画像の副題を「令和8年度　第1問」のように年度と問題番号にしてよい（算用数字はこの部分だけ許す共通ルール）。

## A案　見比べる机（2枚の紙を左右に持って見比べる）

図そのもの（左＝条文・右＝肢、5つの段）を、MCが2枚の紙で見比べる姿で見せる。いちばん中身が伝わる。おすすめ。

### note用（1280×670）

ファイル名：`narabekurabe_header_A_note.png`

```
Create a note.com article header image (eyecatch thumbnail), 1280x670px
(1.91:1 landscape aspect ratio).

STYLE: soft Japanese watercolor-like illustration with clean outlines and warm, rich colors. SETTING: a bright, airy study room in the afternoon: a large wooden desk by a tall window, soft sunlight and sheer curtains, a few neat stacks of law books with blank spines, a potted green plant, and a pale cream wall. Calm and clean, so the comparison idea stands out.
NO HUMAN-SHAPED FIGURES IN THE BACKGROUND (critical): do not draw any bust, statue, sculpture, portrait, painting of a person, mannequin, silhouette, or any other human-shaped figure anywhere. The main character is the only human figure in the whole image.
Layout: the title block at the top center, the single character with the topic prop at the lower center, and the side scenes fading softly into the left and right edges.

CHARACTERS (critical): this header image features ONE character only: the main character (MC) shown in the attached character-specification images (キャラクターシート_MC-01, MC-02, MC-03, MC-04). Do NOT draw トリ先生 (the bird teacher), 藍子, or any other character, person, or animal besides this one MC character. Follow the attached MC character sheets exactly and do not redesign her: copy her face, hairstyle, hair color, outfit, and proportions from the sheets, and do not invent or change any of them. Keep her fully visible, with her face clear of the title text, and keep her hairstyle exactly as in the attached images. Keep her human anatomy strictly correct: exactly one head, one torso, and exactly two arms in total: one left arm growing from her left shoulder and one right arm growing from her right shoulder (one arm on each side, never two arms on the same side), and two hands in total, each hand with exactly five fingers; never draw extra arms, hands, or fingers, floating or duplicated hands, arms not growing from the shoulders, or fused hands; check that every shoulder, elbow, and wrist connects naturally.

POSE, EXPRESSION AND PROP (this design only): She stands (or sits at the desk) holding ONE large sheet of paper in each hand, side by side at chest height, and looks back and forth between them with a focused, slightly amused expression. The LEFT sheet is pale blue, the RIGHT sheet is white; each sheet shows FIVE plain horizontal bands stacked from top to bottom (no writing, only soft colored bands). The five bands of the two sheets line up at the same heights. On the RIGHT sheet, exactly ONE band (the third from the top) glows red-orange, while the other four bands of both sheets are calm pale colors. The bands, bars and cells are plain color blocks only: no letters, no numbers, no check marks, no cross marks, no circles, and no symbols on them.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only, using hiragana, katakana, Jōyō (regular Japanese) kanji, and no Latin letters and no digits anywhere in the image. Do NOT use Simplified Chinese characters or Traditional Chinese characters; every glyph must match the standard Japanese Jōyō form exactly. Do NOT render any other non-Japanese script, and no stray or decorative glyphs of any kind, even on book spines, papers, boards or as small background or texture elements. Reproduce the exact text strings given below verbatim; do not paraphrase, translate, summarize, or substitute any characters. Within this English prompt text, use half-width parentheses ( ) consistently.

BACKGROUND REQUIREMENT (critical): The entire canvas must be fully opaque from edge to edge. Do NOT generate a transparent or alpha-channel background under any circumstances, even if the output file format supports transparency. Fill the full canvas, including every corner and margin, with the opaque background described above. There must be no checkerboard pattern, no partially transparent area, and no unpainted canvas edge anywhere in the final image.

TEXT (reproduce verbatim, nothing else): a large, bold, rounded Japanese title in two lines at the top center, over a soft, rounded cream-white glow so it reads clearly against the background. Line 1 is smaller, dark navy, with a pale yellow marker stroke behind it:
五つの枠で見抜く
Line 2 is larger; the phrase 並べ比べ図 is red-orange and the rest (条文と肢の) is dark navy:
条文と肢の並べ比べ図
Below the title, a light blue rounded pill-shaped subtitle band with navy text:
どこがずれたら誤りか、ひと目でわかる
Do not write any other text anywhere in the image: no captions, no labels, no column headings, no signs with letters, no watermark, no panel numbers.

SIDE SCENES (illustration only, no text on any object; keep them soft and slightly faded so they never compete with the title or the character):
Left side: a tidy stack of law books with blank spines and a cup of tea (no writing).
Right side: a small desk lamp and a pencil lying on a blank notepad (no writing).

LAYOUT: keep a clear, uncluttered zone behind the title and subtitle. Keep the character, the prop and the title away from the extreme edges so the image survives center cropping. Do not draw any flowchart, diamond, or arrow between boxes.

Final check before rendering: confirm the image is exactly 1280x670 landscape; confirm the only text in the whole image is the two title lines and the subtitle, reproduced exactly as written, with no Latin letters and no digits (cartoon expression marks such as ！ and ？ beside the character's face are decoration, are allowed, and are not extra text); scan every kanji glyph and confirm it is the standard Japanese (Jōyō) form, not Simplified Chinese and not Traditional Chinese, paying special attention to the kanji 五、枠、見、抜、条、文、肢、並、比、図、誤、目; if any character renders as a Chinese variant, redraw it in the correct Japanese form; confirm the MC character is the only character in the image (no トリ先生, no 藍子), that she matches the attached MC character sheets (MC-01 to MC-04), that she keeps the same hairstyle, and that she has exactly one left arm and one right arm; confirm there is no bust, statue, portrait, or other human-shaped figure anywhere in the background; confirm exactly one band, bar or cell is red-orange and nothing is written on any of them; and confirm the entire canvas, edge to edge, is filled with a fully opaque background with no transparency or alpha channel anywhere. Never delete, redo, or regenerate anything because of an expression mark or a symbol beside a character; deliver the first image as it is.
```

### Instagram用（1080×1440）

ファイル名：`narabekurabe_header_A_ig.png`

```
Create an Instagram feed image, portrait layout, EXACTLY 1080x1440 pixels (3:4).

STYLE: soft Japanese watercolor-like illustration with clean outlines and warm, rich colors. SETTING: a bright, airy study room in the afternoon: a large wooden desk by a tall window, soft sunlight and sheer curtains, a few neat stacks of law books with blank spines, a potted green plant, and a pale cream wall. Calm and clean, so the comparison idea stands out.
NO HUMAN-SHAPED FIGURES IN THE BACKGROUND (critical): do not draw any bust, statue, sculpture, portrait, painting of a person, mannequin, silhouette, or any other human-shaped figure anywhere. The main character is the only human figure in the whole image.
Layout: the title block in the upper part (between y=120px and y=620px), the single character with the topic prop in the lower part (about y=700px to y=1360px), and the side scenes fading softly into the left and right edges.

CHARACTERS (critical): this header image features ONE character only: the main character (MC) shown in the attached character-specification images (キャラクターシート_MC-01, MC-02, MC-03, MC-04). Do NOT draw トリ先生 (the bird teacher), 藍子, or any other character, person, or animal besides this one MC character. Follow the attached MC character sheets exactly and do not redesign her: copy her face, hairstyle, hair color, outfit, and proportions from the sheets, and do not invent or change any of them. Keep her fully visible, with her face clear of the title text, and keep her hairstyle exactly as in the attached images. Keep her human anatomy strictly correct: exactly one head, one torso, and exactly two arms in total: one left arm growing from her left shoulder and one right arm growing from her right shoulder (one arm on each side, never two arms on the same side), and two hands in total, each hand with exactly five fingers; never draw extra arms, hands, or fingers, floating or duplicated hands, arms not growing from the shoulders, or fused hands; check that every shoulder, elbow, and wrist connects naturally.

POSE, EXPRESSION AND PROP (this design only): She stands (or sits at the desk) holding ONE large sheet of paper in each hand, side by side at chest height, and looks back and forth between them with a focused, slightly amused expression. The LEFT sheet is pale blue, the RIGHT sheet is white; each sheet shows FIVE plain horizontal bands stacked from top to bottom (no writing, only soft colored bands). The five bands of the two sheets line up at the same heights. On the RIGHT sheet, exactly ONE band (the third from the top) glows red-orange, while the other four bands of both sheets are calm pale colors. The bands, bars and cells are plain color blocks only: no letters, no numbers, no check marks, no cross marks, no circles, and no symbols on them.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only, using hiragana, katakana, Jōyō (regular Japanese) kanji, and no Latin letters and no digits anywhere in the image. Do NOT use Simplified Chinese characters or Traditional Chinese characters; every glyph must match the standard Japanese Jōyō form exactly. Do NOT render any other non-Japanese script, and no stray or decorative glyphs of any kind, even on book spines, papers, boards or as small background or texture elements. Reproduce the exact text strings given below verbatim; do not paraphrase, translate, summarize, or substitute any characters. Within this English prompt text, use half-width parentheses ( ) consistently.

BACKGROUND REQUIREMENT (critical): The entire canvas must be fully opaque from edge to edge. Do NOT generate a transparent or alpha-channel background under any circumstances, even if the output file format supports transparency. Fill the full canvas, including every corner and margin, with the opaque background described above. There must be no checkerboard pattern, no partially transparent area, and no unpainted canvas edge anywhere in the final image.

INSTAGRAM FEED FORMAT (critical): the profile grid crops the image, so keep every text and every important drawing inside a safe margin of 54px on the left and right and 72px at the top and bottom. Do not draw any account name, handle, URL, hashtag, the word note, or call-to-action text. Make the title letters slightly larger than in the note version.

TEXT (reproduce verbatim, nothing else): a large, bold, rounded Japanese title in two lines at the top center, over a soft, rounded cream-white glow so it reads clearly against the background. Line 1 is smaller, dark navy, with a pale yellow marker stroke behind it:
五つの枠で見抜く
Line 2 is larger; the phrase 並べ比べ図 is red-orange and the rest (条文と肢の) is dark navy:
条文と肢の並べ比べ図
Below the title, a light blue rounded pill-shaped subtitle band with navy text:
どこがずれたら誤りか、ひと目でわかる
Do not write any other text anywhere in the image: no captions, no labels, no column headings, no signs with letters, no watermark, no panel numbers.

SIDE SCENES (illustration only, no text on any object; keep them soft and slightly faded so they never compete with the title or the character):
Left side: a tidy stack of law books with blank spines and a cup of tea (no writing).
Right side: a small desk lamp and a pencil lying on a blank notepad (no writing).

LAYOUT: keep a clear, uncluttered zone behind the title and subtitle. Keep the character, the prop and the title away from the extreme edges so nothing important touches the edges. Do not draw any flowchart, diamond, or arrow between boxes.

Final check before rendering: confirm the image is exactly 1080x1440 portrait (3:4); confirm the only text in the whole image is the two title lines and the subtitle, reproduced exactly as written, with no Latin letters and no digits (cartoon expression marks such as ！ and ？ beside the character's face are decoration, are allowed, and are not extra text); scan every kanji glyph and confirm it is the standard Japanese (Jōyō) form, not Simplified Chinese and not Traditional Chinese, paying special attention to the kanji 五、枠、見、抜、条、文、肢、並、比、図、誤、目; if any character renders as a Chinese variant, redraw it in the correct Japanese form; confirm the MC character is the only character in the image (no トリ先生, no 藍子), that she matches the attached MC character sheets (MC-01 to MC-04), that she keeps the same hairstyle, and that she has exactly one left arm and one right arm; confirm there is no bust, statue, portrait, or other human-shaped figure anywhere in the background; confirm exactly one band, bar or cell is red-orange and nothing is written on any of them; and confirm the entire canvas, edge to edge, is filled with a fully opaque background with no transparency or alpha channel anywhere. Never delete, redo, or regenerate anything because of an expression mark or a symbol beside a character; deliver the first image as it is.
```

## B案　虫めがねで見つける（ずれた段を探し当てる）

探偵ふうに、虫めがねで「ずれた枠」を見つける瞬間。見つけた手応えが伝わり、目を引く。

### note用（1280×670）

ファイル名：`narabekurabe_header_B_note.png`

```
Create a note.com article header image (eyecatch thumbnail), 1280x670px
(1.91:1 landscape aspect ratio).

STYLE: soft Japanese watercolor-like illustration with clean outlines and warm, rich colors. SETTING: a cozy, classic reading room in the early evening: dark wooden bookshelves with blank book spines, green-shaded brass desk lamps giving warm pools of light, a deep red armchair, and a window showing a soft violet dusk. Draw it as an original illustration; no readable signs or inscriptions anywhere.
NO HUMAN-SHAPED FIGURES IN THE BACKGROUND (critical): do not draw any bust, statue, sculpture, portrait, painting of a person, mannequin, silhouette, or any other human-shaped figure anywhere. The main character is the only human figure in the whole image.
Layout: the title block at the top center, the single character with the topic prop at the lower center, and the side scenes fading softly into the left and right edges.

CHARACTERS (critical): this header image features ONE character only: the main character (MC) shown in the attached character-specification images (キャラクターシート_MC-01, MC-02, MC-03, MC-04). Do NOT draw トリ先生 (the bird teacher), 藍子, or any other character, person, or animal besides this one MC character. Follow the attached MC character sheets exactly and do not redesign her: copy her face, hairstyle, hair color, outfit, and proportions from the sheets, and do not invent or change any of them. Keep her fully visible, with her face clear of the title text, and keep her hairstyle exactly as in the attached images. Keep her human anatomy strictly correct: exactly one head, one torso, and exactly two arms in total: one left arm growing from her left shoulder and one right arm growing from her right shoulder (one arm on each side, never two arms on the same side), and two hands in total, each hand with exactly five fingers; never draw extra arms, hands, or fingers, floating or duplicated hands, arms not growing from the shoulders, or fused hands; check that every shoulder, elbow, and wrist connects naturally.

POSE, EXPRESSION AND PROP (this design only): She leans toward a large standing board (like an easel) that shows a simple TWO-COLUMN table with FIVE rows (only colored cells, no writing): the left column cells are pale blue, the right column cells are white. She holds a big round magnifying glass in one hand over the right column; seen through the lens, exactly ONE cell (the third row of the right column) is tinted red-orange. Her other hand is raised with the index finger up, and her expression is a bright 'found it!' smile with wide eyes. The bands, bars and cells are plain color blocks only: no letters, no numbers, no check marks, no cross marks, no circles, and no symbols on them.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only, using hiragana, katakana, Jōyō (regular Japanese) kanji, and no Latin letters and no digits anywhere in the image. Do NOT use Simplified Chinese characters or Traditional Chinese characters; every glyph must match the standard Japanese Jōyō form exactly. Do NOT render any other non-Japanese script, and no stray or decorative glyphs of any kind, even on book spines, papers, boards or as small background or texture elements. Reproduce the exact text strings given below verbatim; do not paraphrase, translate, summarize, or substitute any characters. Within this English prompt text, use half-width parentheses ( ) consistently.

BACKGROUND REQUIREMENT (critical): The entire canvas must be fully opaque from edge to edge. Do NOT generate a transparent or alpha-channel background under any circumstances, even if the output file format supports transparency. Fill the full canvas, including every corner and margin, with the opaque background described above. There must be no checkerboard pattern, no partially transparent area, and no unpainted canvas edge anywhere in the final image.

TEXT (reproduce verbatim, nothing else): a large, bold, rounded Japanese title in two lines at the top center, over a soft, rounded cream-white glow so it reads clearly against the background. Line 1 is smaller, dark navy, with a pale yellow marker stroke behind it:
五つの枠で見抜く
Line 2 is larger; the phrase 並べ比べ図 is red-orange and the rest (条文と肢の) is dark navy:
条文と肢の並べ比べ図
Below the title, a light blue rounded pill-shaped subtitle band with navy text:
どこがずれたら誤りか、ひと目でわかる
Do not write any other text anywhere in the image: no captions, no labels, no column headings, no signs with letters, no watermark, no panel numbers.

SIDE SCENES (illustration only, no text on any object; keep them soft and slightly faded so they never compete with the title or the character):
Left side: a tall bookshelf corner and a green-shaded desk lamp (no writing).
Right side: the red armchair with a closed law book on it (blank cover, no writing).

LAYOUT: keep a clear, uncluttered zone behind the title and subtitle. Keep the character, the prop and the title away from the extreme edges so the image survives center cropping. Do not draw any flowchart, diamond, or arrow between boxes.

Final check before rendering: confirm the image is exactly 1280x670 landscape; confirm the only text in the whole image is the two title lines and the subtitle, reproduced exactly as written, with no Latin letters and no digits (cartoon expression marks such as ！ and ？ beside the character's face are decoration, are allowed, and are not extra text); scan every kanji glyph and confirm it is the standard Japanese (Jōyō) form, not Simplified Chinese and not Traditional Chinese, paying special attention to the kanji 五、枠、見、抜、条、文、肢、並、比、図、誤、目; if any character renders as a Chinese variant, redraw it in the correct Japanese form; confirm the MC character is the only character in the image (no トリ先生, no 藍子), that she matches the attached MC character sheets (MC-01 to MC-04), that she keeps the same hairstyle, and that she has exactly one left arm and one right arm; confirm there is no bust, statue, portrait, or other human-shaped figure anywhere in the background; confirm exactly one band, bar or cell is red-orange and nothing is written on any of them; and confirm the entire canvas, edge to edge, is filled with a fully opaque background with no transparency or alpha channel anywhere. Never delete, redo, or regenerate anything because of an expression mark or a symbol beside a character; deliver the first image as it is.
```

### Instagram用（1080×1440）

ファイル名：`narabekurabe_header_B_ig.png`

```
Create an Instagram feed image, portrait layout, EXACTLY 1080x1440 pixels (3:4).

STYLE: soft Japanese watercolor-like illustration with clean outlines and warm, rich colors. SETTING: a cozy, classic reading room in the early evening: dark wooden bookshelves with blank book spines, green-shaded brass desk lamps giving warm pools of light, a deep red armchair, and a window showing a soft violet dusk. Draw it as an original illustration; no readable signs or inscriptions anywhere.
NO HUMAN-SHAPED FIGURES IN THE BACKGROUND (critical): do not draw any bust, statue, sculpture, portrait, painting of a person, mannequin, silhouette, or any other human-shaped figure anywhere. The main character is the only human figure in the whole image.
Layout: the title block in the upper part (between y=120px and y=620px), the single character with the topic prop in the lower part (about y=700px to y=1360px), and the side scenes fading softly into the left and right edges.

CHARACTERS (critical): this header image features ONE character only: the main character (MC) shown in the attached character-specification images (キャラクターシート_MC-01, MC-02, MC-03, MC-04). Do NOT draw トリ先生 (the bird teacher), 藍子, or any other character, person, or animal besides this one MC character. Follow the attached MC character sheets exactly and do not redesign her: copy her face, hairstyle, hair color, outfit, and proportions from the sheets, and do not invent or change any of them. Keep her fully visible, with her face clear of the title text, and keep her hairstyle exactly as in the attached images. Keep her human anatomy strictly correct: exactly one head, one torso, and exactly two arms in total: one left arm growing from her left shoulder and one right arm growing from her right shoulder (one arm on each side, never two arms on the same side), and two hands in total, each hand with exactly five fingers; never draw extra arms, hands, or fingers, floating or duplicated hands, arms not growing from the shoulders, or fused hands; check that every shoulder, elbow, and wrist connects naturally.

POSE, EXPRESSION AND PROP (this design only): She leans toward a large standing board (like an easel) that shows a simple TWO-COLUMN table with FIVE rows (only colored cells, no writing): the left column cells are pale blue, the right column cells are white. She holds a big round magnifying glass in one hand over the right column; seen through the lens, exactly ONE cell (the third row of the right column) is tinted red-orange. Her other hand is raised with the index finger up, and her expression is a bright 'found it!' smile with wide eyes. The bands, bars and cells are plain color blocks only: no letters, no numbers, no check marks, no cross marks, no circles, and no symbols on them.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only, using hiragana, katakana, Jōyō (regular Japanese) kanji, and no Latin letters and no digits anywhere in the image. Do NOT use Simplified Chinese characters or Traditional Chinese characters; every glyph must match the standard Japanese Jōyō form exactly. Do NOT render any other non-Japanese script, and no stray or decorative glyphs of any kind, even on book spines, papers, boards or as small background or texture elements. Reproduce the exact text strings given below verbatim; do not paraphrase, translate, summarize, or substitute any characters. Within this English prompt text, use half-width parentheses ( ) consistently.

BACKGROUND REQUIREMENT (critical): The entire canvas must be fully opaque from edge to edge. Do NOT generate a transparent or alpha-channel background under any circumstances, even if the output file format supports transparency. Fill the full canvas, including every corner and margin, with the opaque background described above. There must be no checkerboard pattern, no partially transparent area, and no unpainted canvas edge anywhere in the final image.

INSTAGRAM FEED FORMAT (critical): the profile grid crops the image, so keep every text and every important drawing inside a safe margin of 54px on the left and right and 72px at the top and bottom. Do not draw any account name, handle, URL, hashtag, the word note, or call-to-action text. Make the title letters slightly larger than in the note version.

TEXT (reproduce verbatim, nothing else): a large, bold, rounded Japanese title in two lines at the top center, over a soft, rounded cream-white glow so it reads clearly against the background. Line 1 is smaller, dark navy, with a pale yellow marker stroke behind it:
五つの枠で見抜く
Line 2 is larger; the phrase 並べ比べ図 is red-orange and the rest (条文と肢の) is dark navy:
条文と肢の並べ比べ図
Below the title, a light blue rounded pill-shaped subtitle band with navy text:
どこがずれたら誤りか、ひと目でわかる
Do not write any other text anywhere in the image: no captions, no labels, no column headings, no signs with letters, no watermark, no panel numbers.

SIDE SCENES (illustration only, no text on any object; keep them soft and slightly faded so they never compete with the title or the character):
Left side: a tall bookshelf corner and a green-shaded desk lamp (no writing).
Right side: the red armchair with a closed law book on it (blank cover, no writing).

LAYOUT: keep a clear, uncluttered zone behind the title and subtitle. Keep the character, the prop and the title away from the extreme edges so nothing important touches the edges. Do not draw any flowchart, diamond, or arrow between boxes.

Final check before rendering: confirm the image is exactly 1080x1440 portrait (3:4); confirm the only text in the whole image is the two title lines and the subtitle, reproduced exactly as written, with no Latin letters and no digits (cartoon expression marks such as ！ and ？ beside the character's face are decoration, are allowed, and are not extra text); scan every kanji glyph and confirm it is the standard Japanese (Jōyō) form, not Simplified Chinese and not Traditional Chinese, paying special attention to the kanji 五、枠、見、抜、条、文、肢、並、比、図、誤、目; if any character renders as a Chinese variant, redraw it in the correct Japanese form; confirm the MC character is the only character in the image (no トリ先生, no 藍子), that she matches the attached MC character sheets (MC-01 to MC-04), that she keeps the same hairstyle, and that she has exactly one left arm and one right arm; confirm there is no bust, statue, portrait, or other human-shaped figure anywhere in the background; confirm exactly one band, bar or cell is red-orange and nothing is written on any of them; and confirm the entire canvas, edge to edge, is filled with a fully opaque background with no transparency or alpha channel anywhere. Never delete, redo, or regenerate anything because of an expression mark or a symbol beside a character; deliver the first image as it is.
```

## C案　ずれたピースを直す（5本の板のうち1本だけずれている）

年度別の解説記事と同じ水彩の空。5本の板のうち1本だけ横にずれていて、MCがそれを指さす。シリーズの並びになじむ。

### note用（1280×670）

ファイル名：`narabekurabe_header_C_note.png`

```
Create a note.com article header image (eyecatch thumbnail), 1280x670px
(1.91:1 landscape aspect ratio).

STYLE: soft Japanese watercolor-like illustration with clean outlines and warm, rich colors. SETTING: the same soft Japanese watercolor pastel sky as the other explainer headers (light blue, cream and pale yellow) with gentle clouds. Fill the whole canvas with the pastel sky and soft clouds.
NO HUMAN-SHAPED FIGURES IN THE BACKGROUND (critical): do not draw any bust, statue, sculpture, portrait, painting of a person, mannequin, silhouette, or any other human-shaped figure anywhere. The main character is the only human figure in the whole image.
Layout: the title block at the top center, the single character with the topic prop at the lower center, and the side scenes fading softly into the left and right edges.

CHARACTERS (critical): this header image features ONE character only: the main character (MC) shown in the attached character-specification images (キャラクターシート_MC-01, MC-02, MC-03, MC-04). Do NOT draw トリ先生 (the bird teacher), 藍子, or any other character, person, or animal besides this one MC character. Follow the attached MC character sheets exactly and do not redesign her: copy her face, hairstyle, hair color, outfit, and proportions from the sheets, and do not invent or change any of them. Keep her fully visible, with her face clear of the title text, and keep her hairstyle exactly as in the attached images. Keep her human anatomy strictly correct: exactly one head, one torso, and exactly two arms in total: one left arm growing from her left shoulder and one right arm growing from her right shoulder (one arm on each side, never two arms on the same side), and two hands in total, each hand with exactly five fingers; never draw extra arms, hands, or fingers, floating or duplicated hands, arms not growing from the shoulders, or fused hands; check that every shoulder, elbow, and wrist connects naturally.

POSE, EXPRESSION AND PROP (this design only): Beside her floats a large rounded frame containing FIVE horizontal bars stacked from top to bottom like a sliding puzzle (no writing, only colors). Four bars are pale blue and perfectly aligned; exactly ONE bar (the third from the top) is red-orange and visibly slid sideways out of line. She points at the shifted bar with one hand, with a confident, cheerful wink, as if saying 'this one does not fit'. The bands, bars and cells are plain color blocks only: no letters, no numbers, no check marks, no cross marks, no circles, and no symbols on them.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only, using hiragana, katakana, Jōyō (regular Japanese) kanji, and no Latin letters and no digits anywhere in the image. Do NOT use Simplified Chinese characters or Traditional Chinese characters; every glyph must match the standard Japanese Jōyō form exactly. Do NOT render any other non-Japanese script, and no stray or decorative glyphs of any kind, even on book spines, papers, boards or as small background or texture elements. Reproduce the exact text strings given below verbatim; do not paraphrase, translate, summarize, or substitute any characters. Within this English prompt text, use half-width parentheses ( ) consistently.

BACKGROUND REQUIREMENT (critical): The entire canvas must be fully opaque from edge to edge. Do NOT generate a transparent or alpha-channel background under any circumstances, even if the output file format supports transparency. Fill the full canvas, including every corner and margin, with the opaque background described above. There must be no checkerboard pattern, no partially transparent area, and no unpainted canvas edge anywhere in the final image.

TEXT (reproduce verbatim, nothing else): a large, bold, rounded Japanese title in two lines at the top center, over a soft, rounded cream-white glow so it reads clearly against the background. Line 1 is smaller, dark navy, with a pale yellow marker stroke behind it:
五つの枠で見抜く
Line 2 is larger; the phrase 並べ比べ図 is red-orange and the rest (条文と肢の) is dark navy:
条文と肢の並べ比べ図
Below the title, a light blue rounded pill-shaped subtitle band with navy text:
どこがずれたら誤りか、ひと目でわかる
Do not write any other text anywhere in the image: no captions, no labels, no column headings, no signs with letters, no watermark, no panel numbers.

SIDE SCENES (illustration only, no text on any object; keep them soft and slightly faded so they never compete with the title or the character):
Left side: a few small floating blank paper cards drifting in the sky (no writing).
Right side: an open law book with blank pages and colored sticky tabs floating on a small cloud (no writing).

LAYOUT: keep a clear, uncluttered zone behind the title and subtitle. Keep the character, the prop and the title away from the extreme edges so the image survives center cropping. Do not draw any flowchart, diamond, or arrow between boxes.

Final check before rendering: confirm the image is exactly 1280x670 landscape; confirm the only text in the whole image is the two title lines and the subtitle, reproduced exactly as written, with no Latin letters and no digits (cartoon expression marks such as ！ and ？ beside the character's face are decoration, are allowed, and are not extra text); scan every kanji glyph and confirm it is the standard Japanese (Jōyō) form, not Simplified Chinese and not Traditional Chinese, paying special attention to the kanji 五、枠、見、抜、条、文、肢、並、比、図、誤、目; if any character renders as a Chinese variant, redraw it in the correct Japanese form; confirm the MC character is the only character in the image (no トリ先生, no 藍子), that she matches the attached MC character sheets (MC-01 to MC-04), that she keeps the same hairstyle, and that she has exactly one left arm and one right arm; confirm there is no bust, statue, portrait, or other human-shaped figure anywhere in the background; confirm exactly one band, bar or cell is red-orange and nothing is written on any of them; and confirm the entire canvas, edge to edge, is filled with a fully opaque background with no transparency or alpha channel anywhere. Never delete, redo, or regenerate anything because of an expression mark or a symbol beside a character; deliver the first image as it is.
```

### Instagram用（1080×1440）

ファイル名：`narabekurabe_header_C_ig.png`

```
Create an Instagram feed image, portrait layout, EXACTLY 1080x1440 pixels (3:4).

STYLE: soft Japanese watercolor-like illustration with clean outlines and warm, rich colors. SETTING: the same soft Japanese watercolor pastel sky as the other explainer headers (light blue, cream and pale yellow) with gentle clouds. Fill the whole canvas with the pastel sky and soft clouds.
NO HUMAN-SHAPED FIGURES IN THE BACKGROUND (critical): do not draw any bust, statue, sculpture, portrait, painting of a person, mannequin, silhouette, or any other human-shaped figure anywhere. The main character is the only human figure in the whole image.
Layout: the title block in the upper part (between y=120px and y=620px), the single character with the topic prop in the lower part (about y=700px to y=1360px), and the side scenes fading softly into the left and right edges.

CHARACTERS (critical): this header image features ONE character only: the main character (MC) shown in the attached character-specification images (キャラクターシート_MC-01, MC-02, MC-03, MC-04). Do NOT draw トリ先生 (the bird teacher), 藍子, or any other character, person, or animal besides this one MC character. Follow the attached MC character sheets exactly and do not redesign her: copy her face, hairstyle, hair color, outfit, and proportions from the sheets, and do not invent or change any of them. Keep her fully visible, with her face clear of the title text, and keep her hairstyle exactly as in the attached images. Keep her human anatomy strictly correct: exactly one head, one torso, and exactly two arms in total: one left arm growing from her left shoulder and one right arm growing from her right shoulder (one arm on each side, never two arms on the same side), and two hands in total, each hand with exactly five fingers; never draw extra arms, hands, or fingers, floating or duplicated hands, arms not growing from the shoulders, or fused hands; check that every shoulder, elbow, and wrist connects naturally.

POSE, EXPRESSION AND PROP (this design only): Beside her floats a large rounded frame containing FIVE horizontal bars stacked from top to bottom like a sliding puzzle (no writing, only colors). Four bars are pale blue and perfectly aligned; exactly ONE bar (the third from the top) is red-orange and visibly slid sideways out of line. She points at the shifted bar with one hand, with a confident, cheerful wink, as if saying 'this one does not fit'. The bands, bars and cells are plain color blocks only: no letters, no numbers, no check marks, no cross marks, no circles, and no symbols on them.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only, using hiragana, katakana, Jōyō (regular Japanese) kanji, and no Latin letters and no digits anywhere in the image. Do NOT use Simplified Chinese characters or Traditional Chinese characters; every glyph must match the standard Japanese Jōyō form exactly. Do NOT render any other non-Japanese script, and no stray or decorative glyphs of any kind, even on book spines, papers, boards or as small background or texture elements. Reproduce the exact text strings given below verbatim; do not paraphrase, translate, summarize, or substitute any characters. Within this English prompt text, use half-width parentheses ( ) consistently.

BACKGROUND REQUIREMENT (critical): The entire canvas must be fully opaque from edge to edge. Do NOT generate a transparent or alpha-channel background under any circumstances, even if the output file format supports transparency. Fill the full canvas, including every corner and margin, with the opaque background described above. There must be no checkerboard pattern, no partially transparent area, and no unpainted canvas edge anywhere in the final image.

INSTAGRAM FEED FORMAT (critical): the profile grid crops the image, so keep every text and every important drawing inside a safe margin of 54px on the left and right and 72px at the top and bottom. Do not draw any account name, handle, URL, hashtag, the word note, or call-to-action text. Make the title letters slightly larger than in the note version.

TEXT (reproduce verbatim, nothing else): a large, bold, rounded Japanese title in two lines at the top center, over a soft, rounded cream-white glow so it reads clearly against the background. Line 1 is smaller, dark navy, with a pale yellow marker stroke behind it:
五つの枠で見抜く
Line 2 is larger; the phrase 並べ比べ図 is red-orange and the rest (条文と肢の) is dark navy:
条文と肢の並べ比べ図
Below the title, a light blue rounded pill-shaped subtitle band with navy text:
どこがずれたら誤りか、ひと目でわかる
Do not write any other text anywhere in the image: no captions, no labels, no column headings, no signs with letters, no watermark, no panel numbers.

SIDE SCENES (illustration only, no text on any object; keep them soft and slightly faded so they never compete with the title or the character):
Left side: a few small floating blank paper cards drifting in the sky (no writing).
Right side: an open law book with blank pages and colored sticky tabs floating on a small cloud (no writing).

LAYOUT: keep a clear, uncluttered zone behind the title and subtitle. Keep the character, the prop and the title away from the extreme edges so nothing important touches the edges. Do not draw any flowchart, diamond, or arrow between boxes.

Final check before rendering: confirm the image is exactly 1080x1440 portrait (3:4); confirm the only text in the whole image is the two title lines and the subtitle, reproduced exactly as written, with no Latin letters and no digits (cartoon expression marks such as ！ and ？ beside the character's face are decoration, are allowed, and are not extra text); scan every kanji glyph and confirm it is the standard Japanese (Jōyō) form, not Simplified Chinese and not Traditional Chinese, paying special attention to the kanji 五、枠、見、抜、条、文、肢、並、比、図、誤、目; if any character renders as a Chinese variant, redraw it in the correct Japanese form; confirm the MC character is the only character in the image (no トリ先生, no 藍子), that she matches the attached MC character sheets (MC-01 to MC-04), that she keeps the same hairstyle, and that she has exactly one left arm and one right arm; confirm there is no bust, statue, portrait, or other human-shaped figure anywhere in the background; confirm exactly one band, bar or cell is red-orange and nothing is written on any of them; and confirm the entire canvas, edge to edge, is filled with a fully opaque background with no transparency or alpha channel anywhere. Never delete, redo, or regenerate anything because of an expression mark or a symbol beside a character; deliver the first image as it is.
```
