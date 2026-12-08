"""年度別の並べ比べ図（1肢1枚）のデータを書くための部品。

R(枠, 条文の言葉, 肢の言葉, 判定, note=, trap=, src=, lph=)
  枠    … 'どんなとき' '誰が' '何を' 'いつまでに' '義務か' のどれか（5つを必ずこの順に並べる）
  条文の言葉 … src='law'（既定）なら note-articles/laws/ の原文からそのまま切り出す（gen_nendo.py が照合する）。
             src='判例' '判例・通説' '先例' '実務' は、法令データベースに原文がない扱い。記事の解説の結論を短く書いたもの（原文は未確認）。
             None のときは「（期限の定めはない）」「（定めはない）」を出す（lph で言い換え可）。
  肢の言葉   … 問題文（exam-data/<年度>/）からそのまま切り出す（照合する）。None は「（書かれていない）」。
  判定 kind  … same    条文どおり（青）
               subset  条文の一部だけを書く。正誤に関係しない（青、注記つき）
               outside 条文の場面に当たらないことを、肢がそのとおり述べている（青、注記必須）
               added   条文にないルールを肢が足している（赤）
               changed 条文と違う言葉に入れ替えている（赤）
  trap       … 赤の枠に付けるひっかけの型（note-unei/hikkake-shindan の A〜E）

C(問, 肢, タイトル（1行目）, 論点（2行目）, 照合する法令ファイル, 5つの枠, trap=代表の型)
正誤はここに書かない（枠の判定から機械で出し、問題の組合せ×記事の正解番号と照らす）。
"""

SLOTS = ['どんなとき', '誰が', '何を', 'いつまでに', '義務か']
KINDS = {'same', 'subset', 'outside', 'added', 'changed'}
RED = {'added', 'changed'}
SRC_RULE = {'判例', '判例・通説', '先例', '実務'}


def R(slot, law=None, shi=None, kind='same', note=None, trap=None, src='law', lph=None):
    return {'slot': slot, 'law': law, 'shi': shi, 'kind': kind, 'note': note, 'trap': trap,
            'src': src, 'lph': lph}


def C(q, label, title, topic, files, rows, trap=None, kai=(), hosoku=None):
    """kai    … 法令の変更に合わせて問題文の言葉を置き換えるときの (元の言葉, 新しい言葉) の組。
                 肢の言葉は置き換えた後の文と照合する。
       hosoku … 図の下に置く補足表示（法令の変更で問題文・選択肢を変えた旨だけを書く。
                 出題当時との違いの中身や判決の年月日は書かない。kai があるときは必須）。"""
    return {'q': q, 'label': label, 'title': title, 'topic': topic, 'files': files,
            'rows': rows, 'trap': trap, 'kai': list(kai), 'hosoku': hosoku}
