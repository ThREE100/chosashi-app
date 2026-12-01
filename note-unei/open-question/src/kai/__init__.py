"""回ごとの台本（1ファイル＝1本）。build.py が article.md・header-prompts.md を作り、data.py が KAI に足す。"""
import importlib, os, pkgutil
def load_all():
    out = {}
    here = os.path.dirname(os.path.abspath(__file__))
    for m in sorted(pkgutil.iter_modules([here]), key=lambda m: m.name):
        mod = importlib.import_module(f"kai.{m.name}")
        k = mod.KAI; out[k["slug"]] = k
    return out
