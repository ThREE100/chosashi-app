"""オープンクエスチョン勉強法の本文の図（空欄の目次・答えの目次）を書き出す。
使い方：python3 note-unei/open-question/src/make_figs.py [回のフォルダ名 ...]（省くと全部）
図の部品は hitogara の hlib.cards_fig を使う（note用1280幅、Instagram用1080×1440）。
中身は data.py の MOKUJI（目次の見出し・空欄・答え）から作る。手で直さない。
"""
import os, sys, html
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "hitogara", "src"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hlib
from data import KAI

BLANK = '<span style="display:inline-block;width:9em;border-bottom:2px solid #9aa4b1">&nbsp;</span>'

def build(slug):
    k = KAI[slug]
    d = os.path.join(HERE, slug)
    for ig in (False, True):
        sfx = "ig" if ig else "note"
        cards = []
        for head, items in k["mokuji"]:
            cards.append((head, [html.escape(q) + "　" + BLANK for q, _ in items], ""))
        hlib.cards_fig(os.path.join(d, f"zu01_mokuji_kuuran_{sfx}.png"), ig,
                       k["fig_title"] + "（空欄）", "答えを見ずに、空欄を書き込んでみよう",
                       cards, foot="書けなかった番号が、復習する場所です。", fs=(24 if ig else 22))
        cards = []
        for head, items in k["mokuji"]:
            cards.append((head, [html.escape(q) + "：<b>" + html.escape(a) + "</b>" for q, a in items], "o"))
        hlib.cards_fig(os.path.join(d, f"zu02_mokuji_kotae_{sfx}.png"), ig,
                       k["fig_title"] + "（答え）", "空欄の目次と見比べよう",
                       cards, foot=k["fig_foot"], fs=(22 if ig else 21))

if __name__ == "__main__":
    for s in (sys.argv[1:] or list(KAI)):
        build(s)
