"""過去問 記述式（第21問・第22問）の学習まんが：共通の読み込み。
問題データ（../data/<年度>-Q2x.json）は読むだけ。部品は毎日ドリル夜（daily-drill/manga/pm/src）と tools/gakushu_manga を
そのまま使う（コピーしない）。pm/src にも common.py があるので、この仕組みの共通部品は kcommon.py という名前にしている。"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)                                   # note-articles-Kijyutsu/manga
FIG = os.path.join(OUT, 'fig')
REPO = os.path.abspath(os.path.join(OUT, '..', '..'))
PM = os.path.join(REPO, 'daily-drill', 'manga', 'pm', 'src')
for p in (os.path.join(REPO, 'tools', 'gakushu_manga'), PM):
    if p not in sys.path:
        sys.path.append(p)
REL = 'note-articles-Kijyutsu/manga/'
RAW = 'https://raw.githubusercontent.com/ThREE100/chosashi-app/main/'


def problem(pid):
    return json.load(open(os.path.join(OUT, 'data', pid + '.json'), encoding='utf-8'))


def scripts():
    """台本 src/ep_*.py の MANGA（1編＝1つ）"""
    out = []
    for f in sorted(os.listdir(HERE)):
        if re.fullmatch(r'ep_[a-z0-9_]+\.py', f):
            spec = importlib.util.spec_from_file_location('kijutsu_manga_' + f[:-3], os.path.join(HERE, f))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            out.append(m.MANGA)
    return out


def names(P):
    """問題の点 → 複素数（X ＋ Yi）。求める点は答え（小数第2位）の値"""
    return {k: complex(*v['xy']) for k, v in P['fig']['points'].items()}


def answer_values(P):
    vals = []
    for a in P['answers']:
        vals += a['value'] if a['kind'] == 'xy' else [a['value']]
    return vals


def fig_rel(name):
    return f"{REL}fig/{name}.png"


def fig_url(f):
    return RAW + fig_rel(f['name'])
