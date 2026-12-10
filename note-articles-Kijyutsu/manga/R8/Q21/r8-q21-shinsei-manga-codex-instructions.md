# Codexに貼る指示文（令和8年度 第21問（土地） 申請書編　本人確認情報と、分合筆の申請書 学習まんが・はめ込み方式）

## 標準：パソコンのフォルダから読む（2026-12-10 決定）

### 使い方（毎回）
1. PowerShell を開き、`cd C:\Users\m2100\Documents\chosashi-app` で移って `git pull` する（プロンプトと図を最新にする）。
2. Codex を `C:\Users\m2100\Documents\chosashi-app` のフォルダで開く（このフォルダを作業フォルダにする）。
3. 下の「ここから」〜「ここまで」をそのまま Codex に貼る。GitHub・ZIP は使わない。
4. 初回だけ：`python -m pip install pillow`（図を貼る道具が使う）。
Codex が Python を動かせないときは、生成した画像を Claude に渡せば貼り込みを代わりに行う。

全15枚（本文15・別解0・電卓版0）＋見出し画像2枚、貼る図 15枚。

---ここから---

このパソコンのフォルダ `C:\Users\m2100\Documents\chosashi-app`（リポジトリ chosashi-app）にある学習まんがのプロンプトで、画像を作ってください。ネット（GitHub）からは何も取らず、このパソコンのファイルだけを使います。

- プロンプト：`C:\Users\m2100\Documents\chosashi-app\note-articles-Kijyutsu\manga\R8\Q21\r8-q21-shinsei-manga_prompts.md`
- 貼る図（Claude が作った正確な PNG）：`C:\Users\m2100\Documents\chosashi-app\note-articles-Kijyutsu\manga\fig\<名前>.png`。プロンプトの FIGURE SLOT の表にある raw.githubusercontent.com の URL は図の名前を示すだけなので、同じ名前のこのフォルダのファイルを使う。
- 参照画像（キャラクターシート）：`C:\Users\m2100\OneDrive\ドキュメント\株式会社スリー\13. note\土地家屋調査士試験\画像_note_土地家屋調査士試験\プロフィール・メンバーシップ` の中の「キャラクターシート_トリ先生_01〜03」と「キャラクターシート_I-01〜03」の6枚（jpg）。鳥が先生、女性が生徒。
- 完成した画像の保存先：`C:\Users\m2100\Documents\kijutsu_manga_gazou\記述式漫画_R8-Q21-S`（なければ作る。リポジトリの外）

## 手順
1. プロンプトのファイルの各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。上の6枚を参照画像にする。
2. 生成した画像を、下の一覧の保存名で保存先に保存する。
3. 図のあるページは、`C:\Users\m2100\Documents\chosashi-app` で `python tools\gakushu_manga\paste_fig.py <保存した画像> note-articles-Kijyutsu\manga\R8\Q21\r8-q21-shinsei-manga_prompts.md <ページ指定>` を実行する（例：別解の8ページ目は「別解8」、電卓版の3ページ目は「電卓版3」）。図は `C:\Users\m2100\Documents\chosashi-app\note-articles-Kijyutsu\manga\fig` から読まれ、1024×1536 にそろえて枠に貼り、名前の末尾に _fig を付けて保存される。これを完成の画像にする。
4. 下の「確かめること」を見て、だめなページだけ1回作り直す（2回目もだめなら、そのまま渡して何が直らなかったかを報告する）。
5. 完成の画像（_fig 付き。図のないページはそのまま）と、ページごとの確認結果を報告する。

## 決まり（はめ込み方式）
- 図・計算式・数・電卓のキーと表示は、Claude が作った正確な PNG を後から貼る。画像生成では描かない。
- プロンプトの「PASTE-IN RECTANGLE」の枠は、白く空けたままにする（何も描かない）。数字・式は枠の外にも描かない。
- 生成したら、図のあるページは必ず paste_fig.py で PNG を枠に貼る（崩れていなくても必ず）。貼ったあとの画像を完成とする。

## ページと貼る図の一覧

| 貼るときのページ指定 | 保存名 | 見出し | 貼る図 |
|---|---|---|---|
| 1 | 記述式漫画_R8-Q21-S_p01.png | 扉：申請書を埋める | （なし） |
| 2 | 記述式漫画_R8-Q21-S_p02.png | つまずき：問一の（ア）は？ | R8-Q21-S_b_tsumazuki_a.png |
| 3 | 記述式漫画_R8-Q21-S_p03.png | つまずき：身分証明の書類は？ | R8-Q21-S_b_tsumazuki_shorui.png |
| 4 | 記述式漫画_R8-Q21-S_p04.png | 第1欄（問1）の答え | R8-Q21-S_b_dai1ran.png |
| 5 | 記述式漫画_R8-Q21-S_p05.png | （ロ）の三角形の面積 | R8-Q21-S_menseki.png、R8-Q21-S_b_ro.png |
| 6 | 記述式漫画_R8-Q21-S_p06.png | つまずき：（イ）は引き算？ | R8-Q21-S_b_tsumazuki_i.png |
| 7 | 記述式漫画_R8-Q21-S_p07.png | つまずき：合筆後の乙土地は？ | R8-Q21-S_b_tsumazuki_gappitsu.png |
| 8 | 記述式漫画_R8-Q21-S_p08.png | つまずき：申請人の住所は？ | R8-Q21-S_b_tsumazuki_juusho.png |
| 9 | 記述式漫画_R8-Q21-S_p09.png | なくした乙土地の分は？ | R8-Q21-S_b_shikibetsu.png |
| 10 | 記述式漫画_R8-Q21-S_p10.png | つまずき：記号欄はどれ？ | R8-Q21-S_b_tsumazuki_kigou.png |
| 11 | 記述式漫画_R8-Q21-S_p11.png | つまずき：添付書類はこれで全部？ | R8-Q21-S_b_tsumazuki_tenpu.png |
| 12 | 記述式漫画_R8-Q21-S_p12.png | つまずき：（ロ）の原因は？ | R8-Q21-S_b_tsumazuki_genin.png |
| 13 | 記述式漫画_R8-Q21-S_p13.png | 土地の表示の5行 | R8-Q21-S_b_hyouji.png |
| 14 | 記述式漫画_R8-Q21-S_p14.png | 申請書のほかの欄 | R8-Q21-S_b_shinsei.png |
| 15 | 記述式漫画_R8-Q21-S_p15.png | まとめ：申請書編のポイント | R8-Q21-S_matome.png |
| （見出し画像） | 記述式漫画_R8-Q21-S_見出し_note.png／記述式漫画_R8-Q21-S_見出し_IG.png | 見出し画像 | （なし） |

## 確かめること（ページごと。だめならそのページだけ1回作り直す）
- 貼った図が、人物・吹き出し・ナレーションの上にかぶっていない（かぶったら、枠を空けるよう作り直す）
- 枠の外に、画像生成で描いた数字・式・記号がない。吹き出し・ナレーションの文字がプロンプトと一字一句同じ
- コマの位置がプロンプトの panel position とおおむね同じ。名前・役割名（トリ先生・先生・生徒など）がどこにもない
- 生徒は I-01〜03 の顔・髪型・服装のまま、鳥の先生と同じ画風。腕は左右1本ずつ、指は5本ずつ

## してはいけないこと
- リポジトリのファイルを書き換えない。リポジトリの中に画像を置かない。git の commit・push・pull はしない。

---ここまで---

（以下は予備。Codex を GitHub やZIPで使うとき）

使い方：A か B の「ここから」〜「ここまで」を Codex に貼り、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付する（シートはリポジトリにない）。
Codex が GitHub を読めるときは A、読めないときは B（ZIP `記述式漫画_R8-Q21-S_はめ込み一式.zip` を一緒に渡す）、PC にリポジトリがあり Codex をPCで動かすときは C。Codex が Python を動かせないときは、生成した画像を Claude に渡せば貼り込みを代わりに行う。

全15枚（本文15・別解0・電卓版0）＋見出し画像2枚、貼る図 15枚。

## 予備A：GitHub から読む

---ここから---

GitHub のリポジトリ ThREE100/chosashi-app（https://github.com/ThREE100/chosashi-app 、ブランチ main）の学習まんがのプロンプトで、画像を作ってください。

- プロンプト：https://github.com/ThREE100/chosashi-app/blob/main/note-articles-Kijyutsu/manga/R8/Q21/r8-q21-shinsei-manga_prompts.md
- 貼る図：https://github.com/ThREE100/chosashi-app/tree/main/note-articles-Kijyutsu/manga/fig （URL は https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/<名前>.png）
- 構成の型（確認用）：https://github.com/ThREE100/chosashi-app/blob/main/note-articles-Kijyutsu/manga/KATA.md

## 手順
1. git clone https://github.com/ThREE100/chosashi-app.git && cd chosashi-app（手元にあれば git pull origin main）。Python の Pillow を入れる（pip install pillow）。
2. プロンプトのファイルの各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。添付の6枚を参照画像にする（鳥が先生、女性が生徒）。
3. 生成した画像を、下の一覧の保存名でリポジトリの外の作業フォルダに保存する。
4. 図のあるページは `python3 tools/gakushu_manga/paste_fig.py <保存した画像> note-articles-Kijyutsu/manga/R8/Q21/r8-q21-shinsei-manga_prompts.md <ページ指定>` を実行する（例：別解の8ページ目は「別解8」、電卓版の3ページ目は「電卓版3」）。1024×1536 にそろえてから貼り、名前の末尾に _fig を付けて保存される。これを完成の画像にする。
5. 下の「確かめること」を見て、だめなページだけ1回作り直す（2回目もだめなら、そのまま渡して何が直らなかったかを報告する）。
6. 完成の画像（_fig 付き。図のないページはそのまま）と、ページごとの確認結果を報告する。

## 決まり（はめ込み方式）
- 図・計算式・数・電卓のキーと表示は、Claude が作った正確な PNG を後から貼る。画像生成では描かない。
- プロンプトの「PASTE-IN RECTANGLE」の枠は、白く空けたままにする（何も描かない）。数字・式は枠の外にも描かない。
- 生成したら、図のあるページは必ず paste_fig.py で PNG を枠に貼る（崩れていなくても必ず）。貼ったあとの画像を完成とする。

## ページと貼る図の一覧

| 貼るときのページ指定 | 保存名 | 見出し | 貼る図 |
|---|---|---|---|
| 1 | 記述式漫画_R8-Q21-S_p01.png | 扉：申請書を埋める | （なし） |
| 2 | 記述式漫画_R8-Q21-S_p02.png | つまずき：問一の（ア）は？ | R8-Q21-S_b_tsumazuki_a.png |
| 3 | 記述式漫画_R8-Q21-S_p03.png | つまずき：身分証明の書類は？ | R8-Q21-S_b_tsumazuki_shorui.png |
| 4 | 記述式漫画_R8-Q21-S_p04.png | 第1欄（問1）の答え | R8-Q21-S_b_dai1ran.png |
| 5 | 記述式漫画_R8-Q21-S_p05.png | （ロ）の三角形の面積 | R8-Q21-S_menseki.png、R8-Q21-S_b_ro.png |
| 6 | 記述式漫画_R8-Q21-S_p06.png | つまずき：（イ）は引き算？ | R8-Q21-S_b_tsumazuki_i.png |
| 7 | 記述式漫画_R8-Q21-S_p07.png | つまずき：合筆後の乙土地は？ | R8-Q21-S_b_tsumazuki_gappitsu.png |
| 8 | 記述式漫画_R8-Q21-S_p08.png | つまずき：申請人の住所は？ | R8-Q21-S_b_tsumazuki_juusho.png |
| 9 | 記述式漫画_R8-Q21-S_p09.png | なくした乙土地の分は？ | R8-Q21-S_b_shikibetsu.png |
| 10 | 記述式漫画_R8-Q21-S_p10.png | つまずき：記号欄はどれ？ | R8-Q21-S_b_tsumazuki_kigou.png |
| 11 | 記述式漫画_R8-Q21-S_p11.png | つまずき：添付書類はこれで全部？ | R8-Q21-S_b_tsumazuki_tenpu.png |
| 12 | 記述式漫画_R8-Q21-S_p12.png | つまずき：（ロ）の原因は？ | R8-Q21-S_b_tsumazuki_genin.png |
| 13 | 記述式漫画_R8-Q21-S_p13.png | 土地の表示の5行 | R8-Q21-S_b_hyouji.png |
| 14 | 記述式漫画_R8-Q21-S_p14.png | 申請書のほかの欄 | R8-Q21-S_b_shinsei.png |
| 15 | 記述式漫画_R8-Q21-S_p15.png | まとめ：申請書編のポイント | R8-Q21-S_matome.png |
| （見出し画像） | 記述式漫画_R8-Q21-S_見出し_note.png／記述式漫画_R8-Q21-S_見出し_IG.png | 見出し画像 | （なし） |

## 確かめること（ページごと。だめならそのページだけ1回作り直す）
- 貼った図が、人物・吹き出し・ナレーションの上にかぶっていない（かぶったら、枠を空けるよう作り直す）
- 枠の外に、画像生成で描いた数字・式・記号がない。吹き出し・ナレーションの文字がプロンプトと一字一句同じ
- コマの位置がプロンプトの panel position とおおむね同じ。名前・役割名（トリ先生・先生・生徒など）がどこにもない
- 生徒は I-01〜03 の顔・髪型・服装のまま、鳥の先生と同じ画風。腕は左右1本ずつ、指は5本ずつ

## してはいけないこと
- リポジトリのファイルを書き換えない。リポジトリの中に画像を置かない。commit・push はしない。

---ここまで---

## 予備B：手で渡す（ZIP を添付する）

Claude が `/mnt/project-files/` に置いた `記述式漫画_R8-Q21-S_はめ込み一式.zip` をダウンロードし、キャラクターシート6枚と一緒に Codex に添付する。ZIP の中身：プロンプト（`r8-q21-shinsei-manga_prompts.md`）、貼る図（`fig/` に 15枚）、貼る道具（`paste_fig.py`）、この指示文。

---ここから---

添付の ZIP `記述式漫画_R8-Q21-S_はめ込み一式.zip` を展開し、その中のプロンプトで学習まんがの画像を作ってください。GitHub は読まなくてかまいません。

## 手順
1. ZIP を展開して、そのフォルダに移る。Python の Pillow を入れる（pip install pillow）。
2. `r8-q21-shinsei-manga_prompts.md` の各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。添付の6枚（鳥が先生、女性が生徒）を参照画像にする。
3. 生成した画像を、下の一覧の保存名で保存する。
4. 図のあるページは `python3 paste_fig.py <保存した画像> r8-q21-shinsei-manga_prompts.md <ページ指定>` を実行する（fig/ の正確な図が枠に貼られ、_fig 付きの名前で保存される）。Python を動かせないときは、生成した画像だけを返す（貼り込みは別に行う）。
5. 下の「確かめること」を見て、だめなページだけ1回作り直す。
6. 完成の画像と、ページごとの確認結果を返す。

## 決まり（はめ込み方式）
- 図・計算式・数・電卓のキーと表示は、Claude が作った正確な PNG を後から貼る。画像生成では描かない。
- プロンプトの「PASTE-IN RECTANGLE」の枠は、白く空けたままにする（何も描かない）。数字・式は枠の外にも描かない。
- 生成したら、図のあるページは必ず paste_fig.py で PNG を枠に貼る（崩れていなくても必ず）。貼ったあとの画像を完成とする。

## ページと貼る図の一覧

| 貼るときのページ指定 | 保存名 | 見出し | 貼る図 |
|---|---|---|---|
| 1 | 記述式漫画_R8-Q21-S_p01.png | 扉：申請書を埋める | （なし） |
| 2 | 記述式漫画_R8-Q21-S_p02.png | つまずき：問一の（ア）は？ | R8-Q21-S_b_tsumazuki_a.png |
| 3 | 記述式漫画_R8-Q21-S_p03.png | つまずき：身分証明の書類は？ | R8-Q21-S_b_tsumazuki_shorui.png |
| 4 | 記述式漫画_R8-Q21-S_p04.png | 第1欄（問1）の答え | R8-Q21-S_b_dai1ran.png |
| 5 | 記述式漫画_R8-Q21-S_p05.png | （ロ）の三角形の面積 | R8-Q21-S_menseki.png、R8-Q21-S_b_ro.png |
| 6 | 記述式漫画_R8-Q21-S_p06.png | つまずき：（イ）は引き算？ | R8-Q21-S_b_tsumazuki_i.png |
| 7 | 記述式漫画_R8-Q21-S_p07.png | つまずき：合筆後の乙土地は？ | R8-Q21-S_b_tsumazuki_gappitsu.png |
| 8 | 記述式漫画_R8-Q21-S_p08.png | つまずき：申請人の住所は？ | R8-Q21-S_b_tsumazuki_juusho.png |
| 9 | 記述式漫画_R8-Q21-S_p09.png | なくした乙土地の分は？ | R8-Q21-S_b_shikibetsu.png |
| 10 | 記述式漫画_R8-Q21-S_p10.png | つまずき：記号欄はどれ？ | R8-Q21-S_b_tsumazuki_kigou.png |
| 11 | 記述式漫画_R8-Q21-S_p11.png | つまずき：添付書類はこれで全部？ | R8-Q21-S_b_tsumazuki_tenpu.png |
| 12 | 記述式漫画_R8-Q21-S_p12.png | つまずき：（ロ）の原因は？ | R8-Q21-S_b_tsumazuki_genin.png |
| 13 | 記述式漫画_R8-Q21-S_p13.png | 土地の表示の5行 | R8-Q21-S_b_hyouji.png |
| 14 | 記述式漫画_R8-Q21-S_p14.png | 申請書のほかの欄 | R8-Q21-S_b_shinsei.png |
| 15 | 記述式漫画_R8-Q21-S_p15.png | まとめ：申請書編のポイント | R8-Q21-S_matome.png |
| （見出し画像） | 記述式漫画_R8-Q21-S_見出し_note.png／記述式漫画_R8-Q21-S_見出し_IG.png | 見出し画像 | （なし） |

## 確かめること（ページごと。だめならそのページだけ1回作り直す）
- 貼った図が、人物・吹き出し・ナレーションの上にかぶっていない（かぶったら、枠を空けるよう作り直す）
- 枠の外に、画像生成で描いた数字・式・記号がない。吹き出し・ナレーションの文字がプロンプトと一字一句同じ
- コマの位置がプロンプトの panel position とおおむね同じ。名前・役割名（トリ先生・先生・生徒など）がどこにもない
- 生徒は I-01〜03 の顔・髪型・服装のまま、鳥の先生と同じ画風。腕は左右1本ずつ、指は5本ずつ

---ここまで---
