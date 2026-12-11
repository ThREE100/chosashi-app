"""noteに貼る毎日ドリルの、タイトルと見出し画像のプロンプトを note/ に作る。
本文は、out/ のHTML（またはそれを画像にしたもの）をそのまま貼るので作らない。
タイトルの番号は day001-AM / day001-PM。見出し画像にも同じ番号を入れる。
見出し画像は、女性のMCキャラクター1人だけ（トリ先生・藍子は入れない）。キャラクターシート MC-01〜MC-04 を添付して使う。
使い方: python3 daily-drill/note_build.py 1      （第1日の分を作る。1〜7）"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'note')

# noteタイトルの設定ルール（固定。番号は day001 のように3けた）
TITLE_AM = '【土地家屋調査士試験】Day{day:03d}-AM_毎朝10分ドリル ｜択一＋条文の空欄補充'
TITLE_PM = '【土地家屋調査士試験】Day{day:03d}-PM_毎日これだけ ｜記述式演習'
TITLE_RE = re.compile(r'^【土地家屋調査士試験】Day\d{3}-(AM_毎朝10分ドリル ｜択一＋条文の空欄補充|PM_毎日これだけ ｜記述式演習)$')

PM_TOPIC = {   # 夜の内容ごとの見出し画像の文言と情景
    'radial': ('記述式の計算練習', '計算練習', 'a sketch of a survey instrument (total station) on a tripod and a coordinate grid with a few survey points', 'a plain calculator, a pencil and a sheet of scratch paper with only drawn lines (no numbers or letters)'),
    'intersection': ('記述式の計算練習', '計算練習', 'two straight boundary lines crossing on a coordinate grid, the crossing point marked by a small circle', 'a plain calculator, a pencil and a sheet of scratch paper with only drawn lines (no numbers or letters)'),
    'foot': ('記述式の計算練習', '計算練習', 'a straight boundary line on a coordinate grid with a perpendicular dropped from a point, a small right-angle mark', 'a plain calculator, a pencil and a sheet of scratch paper with only drawn lines (no numbers or letters)'),
    'parallel': ('記述式の計算練習', '計算練習', 'two parallel lines on a coordinate grid and a third line crossing them', 'a plain calculator, a pencil and a sheet of scratch paper with only drawn lines (no numbers or letters)'),
    'area': ('記述式の計算練習', '計算練習', 'a quadrilateral land parcel on a coordinate grid with its two diagonals drawn', 'a plain calculator, a pencil and a sheet of scratch paper with only drawn lines (no numbers or letters)'),
    'draw': ('記述式の作図練習', '作図練習', 'a drafting table with a scale ruler, a triangle ruler and a pencil, and a plain sheet with only a ruled frame (no letters)', 'a plain survey map style sketch with only lines and small dots (no numbers or letters), and a compass-like north arrow shape'),
    'shinsei': ('記述式の申請書練習', '申請書練習', 'a stack of blank application forms and a stamp, no text on them', 'a fountain pen, a seal (inkan) and an official-looking blank form with only ruled boxes (no letters)'),
}

AM_LEFT = 'a softly faded open law book with a ribbon bookmark and a pencil, no text on the pages'
AM_RIGHT = 'a softly faded worksheet sheet with several empty bracket-shaped blanks drawn as plain underlined gaps (no letters inside), and a pencil'


NIGHT_STYLE = ("STYLE: soft Japanese watercolor-like illustration of an EVENING TWILIGHT landscape (this is the evening drill), consistent with the note.com explainer-column header images of the same series "
               "(same watercolor touch, same layout); only the time of day is evening. BACKGROUND SCENE: a deep blue evening sky (dark navy at the top, softening to blue lower down) with soft, loosely "
               "painted watercolor clouds lit in warm peach and orange from below; along the horizon, the last warm orange-gold sunset glow behind gently rolling distant hills; below the hills, "
               "a quiet town with small warm window lights just coming on; leafy trees and bushes in the foreground framing the left and right edges in deep blue-green. Calm, cozy, and hopeful mood. "
               "Keep exactly the same overall layout: the title block at the top center over the sky, the single character at the bottom center in front of the landscape.\n"
               "Fill the whole canvas with this twilight landscape, edge to edge; do not draw a bright daytime sky or a sun. Light the character softly with the warm evening glow so her face stays clear and friendly.")


def _night(p):
    """見出し画像のプロンプトを夕暮れ（宵）の背景にする（夜の記述式用）。昼の空の指定を夕暮れの風景に置き換え、文字が濃い空でも読めるよう題の後ろの光を明るくする。
    左右の小物（電卓・図面など）は指定しない（TOPIC SCENES の節を外す）。"""
    a = p.index('STYLE:')
    b = p.index('Fill the whole canvas with the pastel sky and soft clouds.') + len('Fill the whole canvas with the pastel sky and soft clouds.')
    p = p[:a] + NIGHT_STYLE + p[b:]
    p = p.replace('over a soft white cloud-shaped glow so it reads clearly', 'over a soft, bright cream-white cloud-shaped glow panel so the dark navy text reads clearly against the evening sky')
    a = p.index('TOPIC SCENES')
    b = p.index('LAYOUT:')
    p = p[:a] + p[b:]
    return p


def prompt(badge, l1, l2, hl, sub, left, right, kj, night=False):
    out = f"""Create a note.com article header image (eyecatch thumbnail), 1280x670px
(1.91:1 landscape aspect ratio).

STYLE: soft Japanese watercolor-like illustration with a bright pastel sky (light blue, cream, and pale yellow), gentle clouds, clean outlines, consistent with the note.com explainer-column header images of the same series. Keep exactly the same overall layout: the title block at the top center, the single character at the bottom center, and topic scenes fading softly into the left and right edges.
Fill the whole canvas with the pastel sky and soft clouds.

CHARACTERS (critical): this header image features ONE character only: the main character (MC) shown in the attached character-specification images (キャラクターシート_MC-01, MC-02, MC-03, MC-04). Do NOT draw トリ先生 (the bird teacher), 藍子, or any other character, person, or animal besides this one MC character. Follow the attached MC character sheets exactly and do not redesign her: copy her face, hairstyle, hair color, outfit, and proportions from the sheets, and do not invent or change any of them. Place her at the bottom center. POSE IS NOT FIXED: do not copy any pose from the attached images or from earlier header images; let her take a free, natural pose of your own choosing that fits the topic and suits her (for example standing, sitting, leaning, gesturing, or holding a small prop), and choose a different pose each time this image is generated. Keep her fully visible, with her face clear of the title text, and keep her hairstyle exactly as in the attached images. Keep her human anatomy strictly correct: exactly one head, one torso, two arms (one left, one right) and two hands in total, each hand with exactly five fingers; never draw extra arms, hands, or fingers, floating or duplicated hands, arms not growing from the shoulders, or fused hands; check that every shoulder, elbow, and wrist connects naturally.

CRITICAL TEXT REQUIREMENT: The title and the subtitle must be rendered in standard Japanese only, using hiragana, katakana, Jōyō (regular Japanese) kanji, with no Latin letters and no digits. There are exactly two exceptions: (1) the numbering badge described below, which is half-width Latin letters, digits, and a hyphen, written exactly as given; and (2) the number 10 in the subtitle band, which must be the half-width Arabic digits 1 and 0 (never kanji numerals), written exactly as given. Do NOT use Simplified Chinese characters or Traditional Chinese characters; every glyph must match the standard Japanese Jōyō form exactly. Do NOT render any other non-Japanese script, and no stray or decorative glyphs of any kind, even as small background or texture elements. Reproduce the exact text strings given below verbatim; do not paraphrase, translate, summarize, or substitute any characters. Within this English prompt text, use half-width parentheses ( ) consistently.

BACKGROUND REQUIREMENT (critical): The entire canvas must be fully opaque from edge to edge. Do NOT generate a transparent or alpha-channel background under any circumstances, even if the output file format supports transparency. Fill the full canvas, including every corner and margin, with the opaque background described above. There must be no checkerboard pattern, no partially transparent area, and no unpainted canvas edge anywhere in the final image.

TEXT (reproduce verbatim, nothing else): a large, bold, rounded Japanese title in two lines at the top center, over a soft white cloud-shaped glow so it reads clearly. Line 1 is dark navy with a pale yellow marker stroke behind it:
{l1}
Line 2 is larger; the phrase {hl} is red-orange and the rest is dark navy:
{l2}
Below the title, a light blue rounded pill-shaped subtitle band with navy text:
{sub}
NUMBERING BADGE: in the top-left corner, a small rounded green (#009775) pill with white bold half-width text, exactly this string and nothing else (a capital letter D, lowercase "ay", then the three digits, a hyphen, and capital letters):
{badge}
Do not write any other text anywhere in the image: no captions, no labels, no signs with letters, no watermark, no panel numbers.

TOPIC SCENES (illustration only, no text on any object; keep them soft and slightly faded so they never compete with the title or the character):
Left side: {left}
Right side: {right}

LAYOUT: keep a clear, uncluttered zone behind the title and subtitle. Keep the character, the title, and the numbering badge away from the extreme edges so the image survives center cropping. Do not draw any flowchart, diamond, arrow between boxes, or check mark or cross mark.

Final check before rendering: confirm the image is exactly 1280x670 landscape; confirm the only text in the whole image is the numbering badge ({badge}), the two title lines, and the subtitle (whose number 10 is written with Arabic digits), reproduced exactly as written (cartoon expression marks such as ！ and ？ beside the character's face are decoration, are allowed, and are not extra text); scan every kanji glyph and confirm it is the standard Japanese (Jōyō) form, not Simplified Chinese and not Traditional Chinese, paying special attention to the kanji {kj}; if any character renders as a Chinese variant, redraw it in the correct Japanese form; confirm the MC character is the only character in the image (no トリ先生, no 藍子), that she matches the attached MC character sheets, and that she keeps the same hairstyle; and confirm the entire canvas, edge to edge, is filled with a fully opaque background with no transparency or alpha channel anywhere. Never delete, redo, or regenerate anything because of an expression mark or a symbol beside a character; deliver the first image as it is."""
    if night:
        out = _night(out)
    return out


# ---- Day091-PM以降の見出し画像（2026-12-11 ユーザー指定の構成。Day090以前は上の prompt(night=True) のまま） ----
PM_V2_FROM = 91
PM_V2_POSE = [   # 腕の動き・小物の扱い（第91日が先頭。日ごとに順に回す）
    '腰の横で片手に無地の書類を持ち、反対の手で書類の下端を支える',
    '無地のクリップボードを胸の前で両手で抱える',
    '片手で黄軸の鉛筆を軽く持ち上げ、反対の手を腰に添える',
    '無地の書類を片手で胸の高さに掲げ、反対の手の人差し指でそっと指し示す',
    '両手を胸の前で軽く組み、肩の力を抜く',
    '片手の指先を頬に添え、反対の手で無地のノートを脇に抱える',
    '片手を胸の前で小さく握り、反対の手は体の横に自然に下ろす',
    '無地の書類を両手で持ち、少し体を傾けて読者に見せる',
    '片手を軽く上げて読者に手のひらを向け、反対の手で無地のファイルを抱える',
    '両手で黄軸の鉛筆を胸の前に持ち、少し首をかしげる',
]
PM_V2_FACE = [   # 視線と表情（10日ごとに切り替える）
    '視線は読者へ向け、口を閉じた穏やかな微笑み',
    '視線は少し斜め上の見出しの方へ向け、口元をほころばせた明るい笑顔',
    '視線は読者へ向け、軽く口を開けた励ますような笑顔',
]


def pm_header_v2(day, l2, hl):
    """Day091-PM以降の見出し画像プロンプト（日本語。参照画像は Day087-AM の見出し画像＋MCのキャラクターシート）。"""
    badge = f'Day{day:03d}-PM'
    i = day - PM_V2_FROM
    pose = PM_V2_POSE[i % len(PM_V2_POSE)]
    face = PM_V2_FACE[(i // len(PM_V2_POSE)) % len(PM_V2_FACE)]
    head = l2[:-len(hl)]
    assert head + hl == l2, (l2, hl)
    return f"""note.com「毎日ドリル・記述式」の記事見出し画像を1枚作成する。1280×670 px、横長、RGBの不透明PNG。四隅まで水彩の背景で満たす。

【構図】
添付の見出し画像に合わせて、左に女性MC、中央より右に番号札と文字をまとめる。以下の座標は1280×670 pxに換算した目安。
・MCは左側の x=125〜520、y=20〜670 に腰上で配置。頭頂は画面内に収め、腰は下端へ自然につなげる。髪や腕が見出しに重ならないようにする。
・文字ブロックの中心は x=760 付近。上から、青い番号札（y=90〜185）、最も大きい主見出し（y=190〜315）、金黄色の水彩下線（y=320〜343）、2行目（y=350〜420）、淡水色のサブタイトル帯（y=442〜493）の順に配置。各行は同じ中心軸にそろえ、途中で改行しない。
・左端の人物の後ろに、淡い金色の天秤の絵と桃色のしおりがある開いた法令集、黄軸の鉛筆を置く。右端には、薄い丸印と横罫だけの申請書用紙を少し傾け、黄軸の鉛筆を添える。小物は低コントラストで外側の空に溶け込ませる。小物に文字や数字を入れない。

【空と配色】
参照画像の明るく柔らかな水彩の配色をベースに、夕版として整える。上部と左右に淡い青（#AFC8EE）と藤色（#C5B9E5）、雲に薄桃（#F2CBD7）とクリーム（#FFF6E8）を使う。下中央には淡い杏色と金色（#F5C775）の夕映えをにじませ、太陽の円盤は描かない。文字の背後は白に近いクリーム色の雲で明るく保つ。紙目と絵の具のにじみを残し、夕方らしさは下部の暖色と周辺の青紫で表す。人物の顔に柔らかな暖色の光を当てる。

【人物】
登場するのはMC1人。顔立ち、髪型、髪色、服装、体格はキャラクターシートに忠実に描く。{badge}では、{pose}。{face}。参照見出しの腕組みは構図の見本として扱う。手と腕は自然につなげる。

【文字と装飾】
・番号札「{badge}」。深みのある青（#315FA8）に白い二重縁を入れた横長の飾り枠。白の太いセリフ体で中央に表示し、左右に小さな金色の月桂樹を1枝ずつ添える。
・主見出し「毎日これだけ」。濃紺（#132A4D）の太い和文明朝体で、画像内で最も大きく表示。直下に、端が細くなる金黄色の水彩筆線を1本引く。
・2行目「{l2}」。主見出しより小さい太めの和文明朝体。「{head}」は濃紺、「{hl}」は赤橙（#D84C25）。
・サブタイトル「土地家屋調査士　記述式　毎晩15分」。淡水色（#D8E8FA）の細い丸角帯に濃紺の明朝体で収め、帯の左右に短い青い水平線を添える。

【仕上げ】
指定された4つの文字列だけを一字ずつ正確に描く。「15」は半角。和文の字形は日本語標準とし、タイトル末尾や番号札のハイフンまで判読できるようにする。用紙や本の文字、透かし、追加ラベルは入れない。1280×670 pxの全域が不透明で、人物の顔と見出しが重なっていないことを確認する。"""


# ---- Day091-AM以降の見出し画像（2026-12-11 ユーザー指定の構成。参照画像 note/ref/day088-am_header_ref.png。Day090以前は上の prompt() のまま） ----
AM_V2_FROM = 91
AM_V2_POSE = [   # 手の動き（第91日が先頭。日ごとに順に回す）
    '片手で黄色い鉛筆を頬の横に立て、芯は上に向けます。もう片方の腕は胴の前に自然に添えます',
    '片手の人差し指を立てて「ひとつだけ」と示し、もう片方の手は胸の前で軽く握ります',
    '黄色い鉛筆を持った片手を胸の前に置き、もう片方の手のひらを右の文字の方へ軽く向けます',
    '白紙の小さなノートを片腕で胸に抱え、もう片方の手で黄色い鉛筆を軽く持ちます',
    '片手を頬に軽く添え、もう片方の腕は胴の前に自然に添えます',
    '両手で白紙の問題用紙を胸の前に持ち、少し体を傾けます',
    '片手で小さくガッツポーズをつくり、もう片方の腕は胴の前に自然に添えます',
    '片手を軽く上げて読者に手のひらを向け、もう片方の手で黄色い鉛筆を持ちます',
    '黄色い鉛筆を両手で胸の前に持ち、少し首をかしげます',
    '片手を胸に当て、もう片方の手で白紙のノートを脇に抱えます',
]
AM_V2_FACE = [   # 視線と表情（10日ごとに切り替える）
    '右斜め上を見ながら歯を見せて明るく笑います',
    '読者のほうを見て、口を閉じた穏やかな微笑みを浮かべます',
    '右の文字のほうへ視線を向け、軽く口を開けた励ますような笑顔にします',
]


def am_header_v2(day, l1='毎朝ドリル', l2='択一と条文の空欄補充', hl='空欄補充', sub='土地家屋調査士　毎朝10分'):
    """Day091-AM以降の見出し画像プロンプト（日本語）。"""
    badge = f'Day{day:03d}-AM'
    i = day - AM_V2_FROM
    pose = AM_V2_POSE[i % len(AM_V2_POSE)]
    face = AM_V2_FACE[(i // len(AM_V2_POSE)) % len(AM_V2_FACE)]
    head = l2[:-len(hl)]
    assert head + hl == l2, (l2, hl)
    return f"""添付のデザインを再現するために、添付の「水彩パステルのDay088-AMヘッダー」を構図、配色、人物の参照にして、note.com記事用の見出し画像を1枚作成してください。キャンバスは1280×670pxの横長。背景は四隅まで描き、透過のないPNGにしてください。

【背景と画風】
明るい水色の空に、クリーム色と淡い黄色の雲を広げた、やわらかな日本の水彩イラスト。淡いにじみと紙の質感を残し、人物の輪郭は丁寧に描いてください。文字の後ろは白に近い雲で明るくし、濃紺の文字が小さなサムネイルでも読みやすいようにしてください。

【人物：左3分の1】
参照画像と同じ女性キャラクターを一人だけ、画面左側に腰から上の大きさで描いてください。頭頂は上端の少し下に置き、胴体は下端まで届かせます。髪はつやのある濃い茶色の短いボブで、前髪は横に流します。顔立ちと髪型は参照画像に合わせ、淡いブルーの細い縦じまが入った襟付きシャツを着せてください。体と顔を少し右に向け、{face}。{pose}。顔や手に持つものが文字に重ならないようにしてください。

【文字：画面中央よりやや右】
文字ブロックの中心は画面幅の約58％、1280px幅ならx＝740px付近にそろえます。上から番号バッジ、主タイトル、副題、サブタイトル帯の順です。

1. 上端から約45pxの位置に、緑（#009775）の横長リボン型バッジを配置します。左右にV字の切り込み、内側に細い白の縁取りを入れます。白の太いセリフ体で「{badge}」と書き、バッジの両脇に短い黄色の光線を3本ずつ添えます。
2. バッジの下に、画像内で最も大きい文字で「{l1}」と書きます。色は濃紺。太く丸みがあり、少し筆の勢いを感じる日本語書体で、1行に収めます。そのすぐ下に、両端が細くなる淡い黄色の筆線を1本引きます。
3. 筆線の下に「{l2}」を1行で入れます。主タイトルより小さくし、「{head}」は濃紺、「{hl}」だけ赤橙にします。
4. さらに下に、左右が丸い水色の横長帯を置き、中央に濃紺の太字で「{sub}」と入れます。

【小物：下段】
下段の中央、女性の横に、クリーム色のページを開いた法律書を置きます。ページは白紙にし、見開きの中央から赤みのあるリボンしおりを垂らし、手前に黄色い鉛筆を斜めに置きます。右下には、少し時計回りに傾けた白い問題用紙を置きます。用紙には薄い青の小さな四角と横線を3組描き、右下に黄色い鉛筆を斜めに重ねます。小物は淡い色で描き、文字と人物を引き立ててください。

【文字の最終確認】
画像に入れる文字は次の4つだけです。標準的な日本語の字形を使い、表記と全角スペースをそのまま再現してください。「{day:03d}」と「10」は半角数字です。用紙や本に文字を書かず、ロゴや透かしも入れないでください。

{badge}
{l1}
{l2}
{sub}"""


def pm_sentence(p):
    """夜（記述式）のnote本文の冒頭に書く、どのような問題かの説明（1文）"""
    m = p.get('minutes') or 15
    t = p['title']
    if p['kind'] == 'shinsei2':
        what = {'land': '土地', 'building': '建物'}.get(p.get('form_type'), '')
        if '区分' in t or '一棟' in t:
            what = '区分建物'
        # 登記の種類（＝登記の目的の答え）は書かない
        return f'今日の記述式は、問題文・登記記録などの資料を読み取って、どの登記を申請するかを判断し、{what}の登記の申請書の各欄（登記の目的・添付情報・申請人・{what or "土地や建物"}の表示など）を完成させる問題です（目安{m}分）。'
    if p['kind'] == 'draw':
        what = '地積測量図' if '地積測量図' in t else '建物図面・各階平面図'
        return f'今日の記述式は、与えられた座標・寸法から{what}を縮尺どおりに作図し、図面に書く事項（辺の長さ・地積や床面積・距離など）を判断する作図問題です（目安{m}分）。'
    head, _, rest = t.partition('：')
    topic = f'{head}（{rest}）' if rest else head
    return f'今日の記述式は、地積測量図や観測値などの資料から、{topic}を関数電卓の座標計算で求める計算問題です（目安{m}分）。'


def build(day):
    os.makedirs(OUT, exist_ok=True)
    pm = [json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(HERE, 'evening', 'problems', 'PM-*.json'))]
    pm = [p for p in pm if p['day'] == day][0]
    items = []
    for ampm, title, l1, l2, hl, sub, left, right, kj, body in (
        ('AM', TITLE_AM.format(day=day),
         '毎朝ドリル', '択一と条文の空欄補充', '空欄補充', '土地家屋調査士　毎朝10分', AM_LEFT, AM_RIGHT, '択、筆、界、補、充、欄', f'out/day{day:03d}-am.html（問題）／out/day{day:03d}-am-ans.html（解答）'),
        ('PM', None, '毎日これだけ', None, None, '土地家屋調査士　記述式　毎晩15分', None, None, '記、述、練、習', f'out/day{day:03d}-pm.html（問題）／out/day{day:03d}-pm-ans.html（解答）')):
        if ampm == 'PM':
            key = {'PM-01': 'radial', 'PM-04': 'foot', 'PM-07': 'area', 'PM-08': 'intersection'}.get(pm['id'], 'shinsei') if pm['kind'] == 'calc2' else ('draw' if pm['kind'] == 'draw' else 'shinsei')
            l2, hl, left, right = PM_TOPIC[key]
            l2, hl, left, right = PM_TOPIC[key][0], PM_TOPIC[key][1], PM_TOPIC[key][2], PM_TOPIC[key][3]
            what = '座標計算の練習' if pm['kind'] == 'calc2' else '申請書の欄の練習'
            title = TITLE_PM.format(day=day)
        assert TITLE_RE.match(title), title
        badge = f'Day{day:03d}-{ampm}'
        pr = prompt(badge, l1, l2, hl, sub, left, right, kj, night=(ampm == 'PM'))
        am2 = ampm == 'AM' and day >= AM_V2_FROM
        v2 = ampm == 'PM' and day >= PM_V2_FROM
        if am2:
            pr = am_header_v2(day, l1, l2, hl, sub)
            nb = '文字ブロックの一番上の緑のリボン型バッジ'
            chara = 'ChatGPTには、構図・配色・人物の参照として「水彩パステルのDay088-AMヘッダー」（`note/ref/day088-am_header_ref.png`）と、キャラクターシート MC-01〜MC-04 の4枚（これまでと同じ）を添付して、次のプロンプトを貼る。'
        elif v2:
            if pm['kind'] == 'calc2':   # Day091以降の座標計算の回は「計算練習」（2026-12-11 ユーザー決定。Day090以前は従来の割り当てのまま）
                l2, hl = '記述式の計算練習', '計算練習'
            pr = pm_header_v2(day, l2, hl)
            nb = '文字ブロックの一番上の青い番号札'
            chara = 'ChatGPTには、構図・配色の参照として Day087-AM の見出し画像と、キャラクターシート MC-01〜MC-04 の4枚（これまでと同じ）を添付して、次のプロンプトを貼る。'
        else:
            nb = '左上の緑のバッジ'
            chara = 'ChatGPTにはキャラクターシート MC-01〜MC-04 の4枚を添付して、次のプロンプトを貼る。'
        md = f"""# {badge}

## noteタイトル

{title}

## 見出し画像

- 画像に入れる番号：`{badge}`（{nb}）
- キャラクター：女性のMC1人だけ（トリ先生・藍子は入れない）。{chara}
- 画像の文字：1行目「{l1}」／2行目「{l2}」（「{hl}」を赤橙）／サブタイトル「{sub}」

### 見出し画像のプロンプト（ChatGPTに貼る）

```
{pr}
```

## 本文

{pm_sentence(pm) + chr(10) + chr(10) + '（このあとに問題の画像を貼る：images/day%03d-pm-1.png・-2.png）' % day if ampm == 'PM' else '不要（HTMLまたはHTMLを画像にしたものを貼る）。'}

元：{body}
"""
        fn = os.path.join(OUT, f'day{day:03d}-{ampm.lower()}.md')   # ファイル名は小文字のまま
        posted = os.path.join(OUT, 'posted', os.path.basename(fn))
        if os.path.exists(posted):   # 投稿済みの分は note/posted/ に移してある
            fn = posted
        open(fn, 'w', encoding='utf-8').write(md)
        items.append(fn)
        # 簡易チェック：番号のバッジ以外に英数字が画像の文字に入っていない
        for s in (l1, l2):
            assert not re.search(r'[0-9A-Za-z０-９]', s), s
    return items


def index():
    """note/README.md（タイトル・ファイルの一覧）を作り直す。"""
    rows = ['# note投稿の一覧（タイトルと見出し画像プロンプト）', '',
            '各ファイルに、noteタイトルと、ChatGPTに貼る見出し画像のプロンプト（女性のMC1人だけ・左上に番号バッジ）が入っている。本文は `out/` のHTML（または画像にしたもの）を貼る。キャラクターシート MC-01〜MC-04 の4枚を添付して使う。', '',
            'noteに投稿済みの分（第1日〜第40日）は `posted/` に移してある。', '',
            '| 番号 | noteタイトル | ファイル | 本文の元 |', '|---|---|---|---|']
    files = glob.glob(os.path.join(OUT, 'day*.md')) + glob.glob(os.path.join(OUT, 'posted', 'day*.md'))
    for f in sorted(files, key=os.path.basename):
        t = open(f, encoding='utf-8').read().split('\n')
        title = t[4]
        m = re.search(r'Day(\d{3})-(AM|PM)', title)
        n = int(m.group(1))
        rows.append(f"| Day{m.group(1)}-{m.group(2)} | {title} | `{os.path.relpath(f, OUT)}` | `out/day{n:03d}-{m.group(2).lower()}.html`・`-ans.html` |")
    open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')


if __name__ == '__main__':
    for a in sys.argv[1:] or ['1']:
        for fn in build(int(a)):
            print(fn)
    index()
