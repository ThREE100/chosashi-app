"""監査用：1日分のまんがを、ページごとの文字（ねらい・ナレーション・ボード・吹き出し）と
差し込む図の一覧で1画面に並べる。図は縮小して1枚の一覧画像（contact sheet）にする。

使い方（daily-drill/manga/pm で）：
    python3 src/audit_dump.py 2            # 第2日の文字を表示
    python3 src/audit_dump.py 2 --sheet OUT.png   # 図の一覧画像も作る
生成物は読むだけ。直すのは src/dayNNN.py（AUDIT.md を参照）。
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def dump(n):
    md = (HERE / f'day{n:03d}-pm-manga_prompts.md').read_text(encoding='utf-8')
    pages = re.split(r'^## ((?:別解 |電卓版 )?\d+ページ目：.*)$', md, flags=re.M)
    out = []
    for i in range(1, len(pages), 2):
        title, body = pages[i], pages[i + 1]
        aim = re.search(r'^ねらい：(.*)$', body, re.M)
        out.append(f'■ {title}')
        if aim:
            out.append(f'   ねらい：{aim.group(1)}')
        figs = re.findall(r'FIGURE SLOT.*?「(.+?)」.*?exactly (\d+)x(\d+) pixels.*?x=(\d+), y=(\d+)', body)
        for f in figs:
            out.append(f'   図 {f[0]}  {f[1]}x{f[2]} @({f[3]},{f[4]})')
        for line in body.split('\n'):
            s = line.strip()
            if s.startswith('PANEL'):
                out.append('   ' + s.split(':')[0])
            if '「' in s and not s.startswith(('ATTACHED', 'FIGURE SLOT')):
                who = 'ナ' if 'narration' in s else '板' if 'words inside' in s else \
                    '生' if 'STUDENT' in s else '先' if 'TEACHER' in s else '・'
                strs = re.findall(r'「((?:[^「」]|「[^「」]*」)*)」', s)
                out.append(f'     {who} ' + ' / '.join(strs))
    return '\n'.join(out)


def sheet(n, path):
    from PIL import Image, ImageDraw
    pid = None
    md = (HERE / f'day{n:03d}-pm-manga_prompts.md').read_text(encoding='utf-8')
    names = []
    for m in re.finditer(r'FIGURE SLOT.*?「(.+?\.png)」', md):
        if m.group(1) not in names:
            names.append(m.group(1))
    ims = [Image.open(HERE / 'fig' / nm).convert('RGB') for nm in names]
    W = 700
    ims = [im.resize((W, int(im.height * W / im.width))) for im in ims]
    cols = 2
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    H = sum(max(im.height for im in r) + 30 for r in rows)
    canvas = Image.new('RGB', (W * cols + 10, H), 'white')
    d = ImageDraw.Draw(canvas)
    y, k = 0, 0
    for r in rows:
        for j, im in enumerate(r):
            canvas.paste(im, (j * (W + 10), y + 24))
            d.text((j * (W + 10) + 4, y + 4), names[k], fill='black')
            k += 1
        y += max(im.height for im in r) + 30
    canvas.save(path)
    print('sheet', path, len(names), 'figs')


if __name__ == '__main__':
    n = int(sys.argv[1])
    print(dump(n))
    if '--sheet' in sys.argv:
        sheet(n, sys.argv[sys.argv.index('--sheet') + 1])
