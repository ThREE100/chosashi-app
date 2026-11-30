"""毎日ドリル（夜）の学習まんが：共通の読み込み。問題データ（daily-drill/evening/problems/PM-NN.json）は読むだけ。"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)                                   # daily-drill/manga/pm
FIG = os.path.join(OUT, 'fig')
DD = os.path.abspath(os.path.join(OUT, '..', '..'))           # daily-drill
REPO = os.path.dirname(DD)
sys.path.insert(0, os.path.join(REPO, 'tools', 'gakushu_manga'))
REL = 'daily-drill/manga/pm/'
RAW = 'https://raw.githubusercontent.com/ThREE100/chosashi-app/main/'


def problem(pid):
    return json.load(open(os.path.join(DD, 'evening', 'problems', pid + '.json'), encoding='utf-8'))


def scripts():
    out = []
    for f in sorted(os.listdir(HERE)):
        if re.fullmatch(r'day\d{3}\.py', f):
            spec = importlib.util.spec_from_file_location('manga_pm_' + f[:-3], os.path.join(HERE, f))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            out.append(m.MANGA)
    return out


def fig_rel(name):
    return f"{REL}fig/{name}.png"


def fig_url(f):
    return RAW + fig_rel(f['name'])


def points(P):
    """問題の点 → [X, Y]。計算問題・作図は fig、申請書は calc の points（なければ空）。作図の spec の pts も足す。"""
    out = {}
    if P.get('fig'):
        out.update({k: list(v['xy']) for k, v in P['fig']['points'].items()})
    for k, v in ((P.get('calc') or {}).get('points') or {}).items():
        out.setdefault(k, list(v))
    for k, v in ((P.get('spec') or {}).get('pts') or {}).items():
        out.setdefault(k, list(v))
    for k, v in ((P.get('spec') or {}).get('datum') or {}).items():
        out.setdefault(k, list(v))
    return out


def answer_values(P):
    """漫画に必ず出す答えの文字。計算問題・作図は answers、申請書は記入する欄の答え（表は空でない各マス、改行は行ごと）。"""
    vals = []
    if P['kind'] == 'shinsei2':
        for it in P['form']['items']:
            if it['kind'] == 'field':      # 欄の答えは「、」で区切った1つずつ（ホワイトボードでは1行ずつ書く）
                vals += [y for x in it['answer'].split('\n') for y in x.split('、') if y]
            else:
                for r in it['rows']:
                    for c in r['cells']:
                        vals += [x for x in c.split('\n') if x]
        return vals
    for a in P['answers']:
        vals += a['value'] if a['kind'] == 'xy' else [a['value']]
    return vals


def ref_text(P, sec, i):
    """台本の refs が名指しする文（計算問題：text の conditions・notes など、申請書：exam の facts・notes）"""
    src = P.get('text') or P['exam']
    return src[sec][i - 1]
