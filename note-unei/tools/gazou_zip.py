#!/usr/bin/env python3
"""記事に要る画像の一覧を出し、生成した画像をそろえて記事ごとの zip にする（どのシリーズでも使える汎用版）。

使い方（リポジトリの直下で）：
  python3 note-unei/tools/gazou_zip.py list <対象>
      → 作る画像の一覧（ファイル名・寸法・プロンプトのある場所）を出す。
  python3 note-unei/tools/gazou_zip.py zip <対象> <画像フォルダ> [--fit]
      → <画像フォルダ> の画像（とリポジトリにある作成済みの図）を確かめ、
        <画像フォルダ>/<zip名>.zip を作る。足りない・寸法の違う画像があれば zip は作らない。
        --fit：寸法の違う画像を、縦横比を保って全体を覆うように拡大・縮小し、中央で切り取って直す（Pillow が要る）。

<対象> は次のどれか：
  - 記事フォルダ（例：note-unei/jobun-gyakubiki/note-series/04-chimoku）
      → header-prompts.md・zukai-prompts.md・*_prompts.md・*-prompts.md を読む。zip名＝フォルダ名。
  - 記事ファイル（例：note-unei/hikkake-shindan/kaiwa/81-zouchiku-kisanten-kouji-kanryou.md）
      → 同じ名前の *_prompts.md を読む。zip名＝ファイル名（拡張子なし）。
  - プロンプトのファイルそのもの（*_prompts.md など）。

ファイル名の決め方（プロンプトのファイルに書いてあるとおり。上から順に使う）：
  1. コードブロックの前の「ファイル名：`xxx.png`」の行
  2. コードブロックの前の見出しの中の `xxx.png`（例：### Instagram用（`jg04_soron_ig.png`））
  3. 冒頭の「ファイル名：`BASE_p01.png`〜`_p08.png`、見出し画像 `BASE_見出し_note.png`／`_見出し_IG.png`」の形
     → 「## Nページ目」は BASE_pNN.png、「## 見出し画像（note用…）」は BASE_見出し_note.png、
       「## 見出し画像（Instagram用…）」は BASE_見出し_IG.png
  4. どれもないときは <zip名>_NN.png（NN はファイル内の順）。一覧に「名前の指定なし」と出す。
寸法：見出しの「（W×H）」、なければプロンプト本文の最初の「W x H」「WxH pixels」。
記事（article.md や記事ファイル）に出てくる .png のうち、プロンプトがなくリポジトリにあるものは「作成済み」として zip にそのまま入れる。
"""
import os
import re
import struct
import sys
import zipfile

PNG_SIG = b"\x89PNG\r\n\x1a\n"


def find_targets(target):
    """(プロンプトのファイルの一覧, 記事ファイル or None, 記事フォルダ, zip名) を返す。"""
    target = target.rstrip("/")
    if os.path.isdir(target):
        files = sorted(
            os.path.join(target, f) for f in os.listdir(target)
            if f in ("header-prompts.md", "zukai-prompts.md")
            or f.endswith("_prompts.md") or f.endswith("-prompts.md")
        )
        # header を先に
        files.sort(key=lambda p: (0 if os.path.basename(p) == "header-prompts.md" else 1, p))
        art = os.path.join(target, "article.md")
        return files, (art if os.path.exists(art) else None), target, os.path.basename(target)
    base = os.path.basename(target)
    folder = os.path.dirname(target) or "."
    if re.search(r"[_-]prompts\.md$", base):
        stem = re.sub(r"[_-]prompts\.md$", "", base)
        art = os.path.join(folder, stem + ".md")
        return [target], (art if os.path.exists(art) else None), folder, stem
    if base.endswith(".md"):
        stem = base[:-3]
        cands = [os.path.join(folder, stem + s) for s in ("_prompts.md", "-prompts.md")]
        files = [c for c in cands if os.path.exists(c)]
        return files, target, folder, stem
    sys.exit(f"対象が見つかりません：{target}")


def size_from(text):
    m = re.search(r"(\d{3,4})\s*[×x]\s*(\d{3,4})", text)
    return (int(m.group(1)), int(m.group(2))) if m else None


def parse_prompt_file(path, zipname, counter):
    items = []
    lines = open(path, encoding="utf-8").read().splitlines()
    in_code = False
    code_start = 0
    heading = ""
    pending = None          # 次のコードブロックに付ける名前
    pending_size = None
    base = None             # 「ファイル名：`BASE_p01.png`〜」の BASE
    for i, line in enumerate(lines):
        if line.startswith("```"):
            if not in_code:
                in_code = True
                code_start = i
                continue
            in_code = False
            body = "\n".join(lines[code_start + 1:i])
            name, note = pending, ""
            if name is None:
                counter[0] += 1
                name, note = f"{zipname}_{counter[0]:02d}.png", "名前の指定なし（仮の名前）"
            size = pending_size or size_from(body.split("\n", 3)[0] if body else "") or size_from(body)
            items.append({"name": name, "size": size, "src": f"{path}:{code_start + 1}",
                          "heading": heading, "kind": "生成する", "note": note})
            pending, pending_size = None, None
            continue
        if in_code:
            continue
        m = re.match(r"^#{1,6}\s+(.*)", line)
        if m:
            heading = m.group(1).strip()
            pending, pending_size = None, size_from(heading)
            m2 = re.search(r"`([^`]+\.png)`", heading)
            if m2:
                pending = m2.group(1)
            elif base:
                m3 = re.match(r"(\d+)ページ目", heading)
                if m3:
                    pending = f"{base}_p{int(m3.group(1)):02d}.png"
                elif heading.startswith("見出し画像") and "note" in heading:
                    pending = f"{base}_見出し_note.png"
                elif heading.startswith("見出し画像") and "Instagram" in heading:
                    pending = f"{base}_見出し_IG.png"
            continue
        m = re.search(r"ファイル名：\s*`([^`]+\.png)`", line)
        if m:
            name = m.group(1)
            m4 = re.match(r"(.+)_p0*1\.png$", name)
            if m4 and "〜" in line:
                base = m4.group(1)
            else:
                pending = name
    return items


def collect(target):
    files, art, folder, zipname = find_targets(target)
    counter = [0]
    items = []
    for f in files:
        items += parse_prompt_file(f, zipname, counter)
    names = {it["name"] for it in items}
    if art:
        text = open(art, encoding="utf-8").read()
        refs = list(dict.fromkeys(re.findall(r"([A-Za-z0-9_\-ぁ-んァ-ヶ一-龠ー]+\.png)", text)))
        # 記事が note 用だけを書いていても、同じ図の Instagram 用（_ig）があれば一緒に入れる
        refs += [r[:-len("_note.png")] + "_ig.png" for r in refs if r.endswith("_note.png")]
        for n in dict.fromkeys(refs):
            if n in names:
                continue
            p = os.path.join(folder, n)
            if os.path.exists(p):
                size = (1080, 1440) if n.endswith("_ig.png") else None
                items.append({"name": n, "size": size, "src": p, "heading": "",
                              "kind": "作成済み（そのまま入れる）", "note": ""})
                names.add(n)
    return items, folder, zipname, files


def png_size(path):
    b = open(path, "rb").read(24)
    if b[:8] != PNG_SIG:
        return None
    return struct.unpack(">II", b[16:24])


def fit(path, w, h):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    im.crop((l, t, l + w, t + h)).save(path, "PNG")


def cmd_list(target):
    items, folder, zipname, files = collect(target)
    if not files:
        print("プロンプトのファイルが見つかりません。")
    print(f"zip名：{zipname}.zip")
    print("プロンプトのファイル：" + ("、".join(files) if files else "なし"))
    for k, it in enumerate(items, 1):
        sz = f"{it['size'][0]}×{it['size'][1]}" if it["size"] else "寸法の指定なし"
        extra = f"　※{it['note']}" if it["note"] else ""
        print(f"{k:2d}. {it['name']}\t{sz}\t{it['kind']}\t{it['src']}\t{it['heading']}{extra}")
    print(f"計 {len(items)} 枚（生成する {sum(it['kind'] == '生成する' for it in items)} 枚）")


def cmd_zip(target, imgdir, do_fit):
    items, folder, zipname, _ = collect(target)
    ok, bad = [], []
    for it in items:
        if it["kind"] == "生成する":
            p = os.path.join(imgdir, it["name"])
        else:
            p = os.path.join(imgdir, it["name"])
            if not os.path.exists(p):
                p = it["src"]
        if not os.path.exists(p):
            bad.append(f"足りない：{it['name']}")
            continue
        sz = png_size(p)
        if sz is None:
            bad.append(f"PNGではない：{it['name']}")
            continue
        if it["size"] and tuple(sz) != tuple(it["size"]):
            if do_fit and it["kind"] == "生成する":
                fit(p, *it["size"])
                sz = png_size(p)
            else:
                bad.append(f"寸法が違う：{it['name']}（{sz[0]}×{sz[1]}。期待は {it['size'][0]}×{it['size'][1]}）")
                continue
        ok.append((it["name"], p))
        print(f"  OK：{it['name']}（{sz[0]}×{sz[1]}）")
    if bad:
        for b in bad:
            print("  " + b)
        print("→ zip は作りませんでした。上の画像をそろえてから、もう一度実行してください。")
        sys.exit(1)
    out = os.path.join(imgdir, f"{zipname}.zip")
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, p in ok:
            z.write(p, name)
    print(f"→ 作成：{out}（{len(ok)}枚）")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "list":
        cmd_list(a[1])
    elif len(a) >= 3 and a[0] == "zip":
        cmd_zip(a[1], a[2], "--fit" in a)
    else:
        print(__doc__)
        sys.exit(2)
