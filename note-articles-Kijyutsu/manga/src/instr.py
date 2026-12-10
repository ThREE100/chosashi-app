"""はめ込み方式の Codex 用の指示文（A：GitHub から読む、B：手で渡す ZIP から読む）と、手渡し用の ZIP。
画像生成AIは、キャラクター・吹き出し・ナレーション・絵だけを描き、図・式・数・電卓の枠は白く空ける。
そのあと paste_fig.py が、Claude の作った正確な PNG（fig/）を枠に貼る。"""
import os
import zipfile
from manga_core import figs_of, alt_pages

REPO = 'https://github.com/ThREE100/chosashi-app'
RAW = 'https://raw.githubusercontent.com/ThREE100/chosashi-app/main/'
# パソコン（Windows）の場所（2026-12-10 ユーザー決定：パソコンから読ませる方式が標準）
PC_REPO = r'C:\Users\m2100\Documents\chosashi-app'
PC_FIG = PC_REPO + r'\note-articles-Kijyutsu\manga\fig'
PC_OUT = r'C:\Users\m2100\Documents\kijutsu_manga_gazou'
PC_SHEETS = r'C:\Users\m2100\OneDrive\ドキュメント\株式会社スリー\13. note\土地家屋調査士試験\画像_note_土地家屋調査士試験\プロフィール・メンバーシップ'


def page_list(M, fp):
    """[(貼るときのページ指定, 保存名, 見出し, [図の名前])]"""
    out = []
    for k, p in enumerate(M['pages'], 1):
        out.append((str(k), f'{fp}_p{k:02d}.png', p['caption'], [x['fig']['name'] for x in p['panels'] if x.get('fig')]))
    for key in ('betsukai', 'dentaku'):
        a = M.get(key)
        if not a:
            continue
        lb = a.get('label', '別解')
        for k, p in alt_pages(a):
            out.append((f'{lb}{k}', f'{fp}_{lb}_p{k:02d}.png', p['caption'], [x['fig']['name'] for x in p['panels'] if x.get('fig')]))
    return out


def zip_name(fp):
    return f'{fp}_はめ込み一式.zip'


def codex(M, label, prompts_rel, fp, kata_rel):
    pl = page_list(M, fp)
    pname = os.path.basename(prompts_rel)
    nfig = len({f for *_, fs in pl for f in fs})
    rows = [f"| {pg} | {name} | {cap} | {'、'.join(f + '.png' for f in fs) if fs else '（なし）'} |" for pg, name, cap, fs in pl]
    common = [
        "## 決まり（はめ込み方式）",
        "- 図・計算式・数・電卓のキーと表示は、Claude が作った正確な PNG を後から貼る。画像生成では描かない。",
        "- プロンプトの「PASTE-IN RECTANGLE」の枠は、白く空けたままにする（何も描かない）。数字・式は枠の外にも描かない。",
        "- 生成したら、図のあるページは必ず paste_fig.py で PNG を枠に貼る（崩れていなくても必ず）。貼ったあとの画像を完成とする。", "",
        "## ページと貼る図の一覧", "",
        "| 貼るときのページ指定 | 保存名 | 見出し | 貼る図 |", "|---|---|---|---|"] + rows + [
        f"| （見出し画像） | {fp}_見出し_note.png／{fp}_見出し_IG.png | 見出し画像 | （なし） |", "",
        "## 確かめること（ページごと。だめならそのページだけ1回作り直す）",
        "- 貼った図が、人物・吹き出し・ナレーションの上にかぶっていない（かぶったら、枠を空けるよう作り直す）",
        "- 枠の外に、画像生成で描いた数字・式・記号がない。吹き出し・ナレーションの文字がプロンプトと一字一句同じ",
        "- コマの位置がプロンプトの panel position とおおむね同じ。名前・役割名（トリ先生・先生・生徒など）がどこにもない",
        "- 生徒は I-01〜03 の顔・髪型・服装のまま、鳥の先生と同じ画風。腕は左右1本ずつ、指は5本ずつ", ""]
    A = [f"# Codexに貼る指示文（{label} 学習まんが・はめ込み方式）", "",
         "使い方：A か B の「ここから」〜「ここまで」を Codex に貼り、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。",
         f"Codex が GitHub を読めるときは A、読めないときは B（ZIP `{zip_name(fp)}` を一緒に渡す）、PC にリポジトリがあり Codex をPCで動かすときは C。Codex が Python を動かせないときは、生成した画像を Claude に渡せば貼り込みを代わりに行う。", "",
         f"全{len(pl)}枚（本文{len(M['pages'])}・別解{len(alt_pages(M.get('betsukai')))}・電卓版{len(alt_pages(M.get('dentaku')))}）＋見出し画像2枚、貼る図 {nfig}枚。", "",
         "## 予備A：GitHub から読む", "", "---ここから---", "",
         f"GitHub のリポジトリ ThREE100/chosashi-app（{REPO} 、ブランチ main）の学習まんがのプロンプトで、画像を作ってください。", "",
         f"- プロンプト：{REPO}/blob/main/{prompts_rel}",
         f"- 貼る図：{REPO}/tree/main/note-articles-Kijyutsu/manga/fig （URL は {RAW}note-articles-Kijyutsu/manga/fig/<名前>.png）",
         f"- 構成の型（確認用）：{REPO}/blob/main/{kata_rel}", "",
         "## 手順",
         "1. git clone https://github.com/ThREE100/chosashi-app.git && cd chosashi-app（手元にあれば git pull origin main）。Python の Pillow を入れる（pip install pillow）。",
         "2. プロンプトのファイルの各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。添付の6枚を参照画像にする（鳥が先生、女性が生徒）。",
         "3. 生成した画像を、下の一覧の保存名でリポジトリの外の作業フォルダに保存する。",
         f"4. 図のあるページは `python3 tools/gakushu_manga/paste_fig.py <保存した画像> {prompts_rel} <ページ指定>` を実行する（例：別解の8ページ目は「別解8」、電卓版の3ページ目は「電卓版3」）。"
         "1024×1536 にそろえてから貼り、名前の末尾に _fig を付けて保存される。これを完成の画像にする。",
         "5. 下の「確かめること」を見て、だめなページだけ1回作り直す（2回目もだめなら、そのまま渡して何が直らなかったかを報告する）。",
         "6. 完成の画像（_fig 付き。図のないページはそのまま）と、ページごとの確認結果を報告する。", ""] + common + [
         "## してはいけないこと", "- リポジトリのファイルを書き換えない。リポジトリの中に画像を置かない。commit・push はしない。", "", "---ここまで---", ""]
    B = ["## 予備B：手で渡す（ZIP を添付する）", "",
         f"Claude が `/mnt/project-files/` に置いた `{zip_name(fp)}` をダウンロードし、キャラクターシート6枚と一緒に Codex に添付する。ZIP の中身：プロンプト（`{pname}`）、貼る図（`fig/` に {nfig}枚）、貼る道具（`paste_fig.py`）、この指示文。", "",
         "---ここから---", "",
         f"添付の ZIP `{zip_name(fp)}` を展開し、その中のプロンプトで学習まんがの画像を作ってください。GitHub は読まなくてかまいません。", "",
         "## 手順",
         "1. ZIP を展開して、そのフォルダに移る。Python の Pillow を入れる（pip install pillow）。",
         f"2. `{pname}` の各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。添付の6枚（鳥が先生、女性が生徒）を参照画像にする。",
         "3. 生成した画像を、下の一覧の保存名で保存する。",
         f"4. 図のあるページは `python3 paste_fig.py <保存した画像> {pname} <ページ指定>` を実行する（fig/ の正確な図が枠に貼られ、_fig 付きの名前で保存される）。"
         "Python を動かせないときは、生成した画像だけを返す（貼り込みは別に行う）。",
         "5. 下の「確かめること」を見て、だめなページだけ1回作り直す。",
         "6. 完成の画像と、ページごとの確認結果を返す。", ""] + common + ["---ここまで---", ""]
    pw = prompts_rel.replace('/', chr(92))
    C = [f"# Codexに貼る指示文（{label} 学習まんが・はめ込み方式）", "",
         "## 標準：パソコンのフォルダから読む（2026-12-10 決定）", "",
         "### 使い方（毎回）",
         f"1. PowerShell を開き、`cd {PC_REPO}` で移って `git pull` する（プロンプトと図を最新にする）。",
         f"2. Codex を `{PC_REPO}` のフォルダで開く（このフォルダを作業フォルダにする）。",
         "3. 下の「ここから」〜「ここまで」をそのまま Codex に貼る。GitHub・ZIP は使わない。",
         "4. 初回だけ：`python -m pip install pillow`（図を貼る道具が使う）。",
         "Codex が Python を動かせないときは、生成した画像を Claude に渡せば貼り込みを代わりに行う。", "",
         f"全{len(pl)}枚（本文{len(M['pages'])}・別解{len(alt_pages(M.get('betsukai')))}・電卓版{len(alt_pages(M.get('dentaku')))}）＋見出し画像2枚、貼る図 {nfig}枚。", "",
         "---ここから---", "",
         f"このパソコンのフォルダ `{PC_REPO}`（リポジトリ chosashi-app）にある学習まんがのプロンプトで、画像を作ってください。ネット（GitHub）からは何も取らず、このパソコンのファイルだけを使います。", "",
         f"- プロンプト：`{PC_REPO}{chr(92)}{pw}`",
         f"- 貼る図（Claude が作った正確な PNG）：`{PC_FIG}{chr(92)}<名前>.png`。プロンプトの FIGURE SLOT の表にある raw.githubusercontent.com の URL は図の名前を示すだけなので、同じ名前のこのフォルダのファイルを使う。",
         f"- 参照画像（キャラクターシート）：`{PC_SHEETS}` の中の「キャラクターシート_トリ先生_01〜03」と「キャラクターシート_I-01〜03」の6枚（jpg）。鳥が先生、女性が生徒。",
         f"- 完成した画像の保存先：`{PC_OUT}{chr(92)}{fp}`（なければ作る。リポジトリの外）", "",
         "## 手順",
         "1. プロンプトのファイルの各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。上の6枚を参照画像にする。",
         "2. 生成した画像を、下の一覧の保存名で保存先に保存する。",
         f"3. 図のあるページは、`{PC_REPO}` で `python tools{chr(92)}gakushu_manga{chr(92)}paste_fig.py <保存した画像> {pw} <ページ指定>` を実行する（例：別解の8ページ目は「別解8」、電卓版の3ページ目は「電卓版3」）。図は `{PC_FIG}` から読まれ、1024×1536 にそろえて枠に貼り、名前の末尾に _fig を付けて保存される。これを完成の画像にする。",
         "4. 下の「確かめること」を見て、だめなページだけ1回作り直す（2回目もだめなら、そのまま渡して何が直らなかったかを報告する）。",
         "5. 完成の画像（_fig 付き。図のないページはそのまま）と、ページごとの確認結果を報告する。", ""] + common + [
         "## してはいけないこと", "- リポジトリのファイルを書き換えない。リポジトリの中に画像を置かない。git の commit・push・pull はしない。", "", "---ここまで---", "",
         "（以下は予備。Codex を GitHub やZIPで使うとき）", ""]
    A[0:2] = []
    return "\n".join(C + A + B)


def pack(M, out_dir, prompts_path, instr_path, fig_dir, paste_py, fp):
    """手渡し用の ZIP（プロンプト・図・貼る道具・指示文）。返り値は ZIP のパス。"""
    os.makedirs(out_dir, exist_ok=True)
    zp = os.path.join(out_dir, zip_name(fp))
    names = sorted({f for *_, fs in page_list(M, fp) for f in fs})
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(prompts_path, os.path.basename(prompts_path))
        z.write(instr_path, os.path.basename(instr_path))
        z.write(paste_py, 'paste_fig.py')
        for nm in names:
            z.write(os.path.join(fig_dir, nm + '.png'), f'fig/{nm}.png')
    return zp, len(names)
