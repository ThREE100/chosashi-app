# Codexに貼る指示文（令和8年度 第21問（土地） 計算編　K点の出し方 学習まんが・はめ込み方式）

## 標準：パソコンのフォルダから読む（2026-12-10 決定）

### 使い方（毎回）
1. PowerShell を開き、`cd C:\Users\m2100\Documents\chosashi-app` で移って `git pull` する（プロンプトと図を最新にする）。
2. Codex を `C:\Users\m2100\Documents\chosashi-app` のフォルダで開く（このフォルダを作業フォルダにする）。
3. 下の「ここから」〜「ここまで」をそのまま Codex に貼る。GitHub・ZIP は使わない。
4. 初回だけ：`python -m pip install pillow`（図を貼る道具が使う）。
Codex が Python を動かせないときは、生成した画像を Claude に渡せば貼り込みを代わりに行う。

全34枚（本文16・別解5・電卓版13）＋見出し画像2枚、貼る図 48枚。

---ここから---

このパソコンのフォルダ `C:\Users\m2100\Documents\chosashi-app`（リポジトリ chosashi-app）にある学習まんがのプロンプトで、画像を作ってください。ネット（GitHub）からは何も取らず、このパソコンのファイルだけを使います。

- プロンプト：`C:\Users\m2100\Documents\chosashi-app\note-articles-Kijyutsu\manga\R8\Q21\r8-q21-k-manga_prompts.md`
- 貼る図（Claude が作った正確な PNG）：`C:\Users\m2100\Documents\chosashi-app\note-articles-Kijyutsu\manga\fig\<名前>.png`。プロンプトの FIGURE SLOT の表にある raw.githubusercontent.com の URL は図の名前を示すだけなので、同じ名前のこのフォルダのファイルを使う。
- 参照画像（キャラクターシート）：`C:\Users\m2100\OneDrive\ドキュメント\株式会社スリー\13. note\土地家屋調査士試験\画像_note_土地家屋調査士試験\プロフィール・メンバーシップ` の中の「キャラクターシート_トリ先生_01〜03」と「キャラクターシート_I-01〜03」の6枚（jpg）。鳥が先生、女性が生徒。
- 完成した画像の保存先：`C:\Users\m2100\Documents\kijutsu_manga_gazou\記述式漫画_R8-Q21-K`（なければ作る。リポジトリの外）

## 手順
1. プロンプトのファイルの各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。上の6枚を参照画像にする。
2. 生成した画像を、下の一覧の保存名で保存先に保存する。
3. 図のあるページは、`C:\Users\m2100\Documents\chosashi-app` で `python tools\gakushu_manga\paste_fig.py <保存した画像> note-articles-Kijyutsu\manga\R8\Q21\r8-q21-k-manga_prompts.md <ページ指定>` を実行する（例：別解の8ページ目は「別解8」、電卓版の3ページ目は「電卓版3」）。図は `C:\Users\m2100\Documents\chosashi-app\note-articles-Kijyutsu\manga\fig` から読まれ、1024×1536 にそろえて枠に貼り、名前の末尾に _fig を付けて保存される。これを完成の画像にする。
4. 下の「確かめること」を見て、だめなページだけ1回作り直す（2回目もだめなら、そのまま渡して何が直らなかったかを報告する）。
5. 完成の画像（_fig 付き。図のないページはそのまま）と、ページごとの確認結果を報告する。

## 決まり（はめ込み方式）
- 図・計算式・数・電卓のキーと表示は、Claude が作った正確な PNG を後から貼る。画像生成では描かない。
- プロンプトの「PASTE-IN RECTANGLE」の枠は、白く空けたままにする（何も描かない）。数字・式は枠の外にも描かない。
- 生成したら、図のあるページは必ず paste_fig.py で PNG を枠に貼る（崩れていなくても必ず）。貼ったあとの画像を完成とする。

## ページと貼る図の一覧

| 貼るときのページ指定 | 保存名 | 見出し | 貼る図 |
|---|---|---|---|
| 1 | 記述式漫画_R8-Q21-K_p01.png | 扉：K点を求める | （なし） |
| 2 | 記述式漫画_R8-Q21-K_p02.png | 図で見る：K点とL点はどこ？ | R8-Q21-K_mondai.png |
| 3 | 記述式漫画_R8-Q21-K_p03.png | 着眼点①：注の文を図形の言葉に訳す | R8-Q21-K_b_chakugan1.png |
| 4 | 記述式漫画_R8-Q21-K_p04.png | 着眼点②：条件を2つ数え、芋づるでたどる | R8-Q21-K_b_chakugan2.png |
| 5 | 記述式漫画_R8-Q21-K_p05.png | つまずき：L点の向き | R8-Q21-K_b_tsumazuki_L.png |
| 6 | 記述式漫画_R8-Q21-K_p06.png | L点：Mから真北に6.05m | R8-Q21-K_L.png、R8-Q21-K_b_L.png |
| 7 | 記述式漫画_R8-Q21-K_p07.png | つまずき：ほとんど真南 | R8-Q21-K_b_tsumazuki_K.png |
| 8 | 記述式漫画_R8-Q21-K_p08.png | 交点①：全体像 | R8-Q21-K_zentai.png、R8-Q21-K_b_zentai.png |
| 9 | 記述式漫画_R8-Q21-K_p09.png | 交点②：2本の向きを方向角で表す | R8-Q21-K_houkou_a.png、R8-Q21-K_houkou_b.png、R8-Q21-K_b_houkou.png |
| 10 | 記述式漫画_R8-Q21-K_p10.png | 交点③：方向角を tan ＋ i に直す | R8-Q21-K_b_tan.png |
| 11 | 記述式漫画_R8-Q21-K_p11.png | 交点④：直線の式から X の式へ | R8-Q21-K_b_shiki.png |
| 12 | 記述式漫画_R8-Q21-K_p12.png | 交点⑤：X を電卓で出す | R8-Q21-K_b_x.png |
| 13 | 記述式漫画_R8-Q21-K_p13.png | 交点⑥：Y を計算してK点 | R8-Q21-K_b_y.png |
| 14 | 記述式漫画_R8-Q21-K_p14.png | 答えの図：K点を確かめる | R8-Q21-K_kotae.png、R8-Q21-K_b_kensan.png |
| 15 | 記述式漫画_R8-Q21-K_p15.png | 本番で手が止まったら | R8-Q21-K_b_tejun.png |
| 16 | 記述式漫画_R8-Q21-K_p16.png | まとめ：K点のポイント | R8-Q21-K_matome.png |
| 別解8 | 記述式漫画_R8-Q21-K_別解_p08.png | 別解①：K ＝ J ＋ t × (L − J) | R8-Q21-K_b_betsu1.png |
| 別解9 | 記述式漫画_R8-Q21-K_別解_p09.png | 別解②：直線DIへの垂線を引く | R8-Q21-K_hojosen.png、R8-Q21-K_b_betsu2.png |
| 別解10 | 記述式漫画_R8-Q21-K_別解_p10.png | 別解③：高さの比は面積の比 | R8-Q21-K_b_betsu3.png |
| 別解11 | 記述式漫画_R8-Q21-K_別解_p11.png | 別解④：t を出してK点 | R8-Q21-K_b_betsu4.png |
| 別解12 | 記述式漫画_R8-Q21-K_別解_p12.png | 別解⑤：交点の式とのつながり | R8-Q21-K_b_betsu5.png |
| 電卓版1 | 記述式漫画_R8-Q21-K_電卓版_p01.png | 扉：電卓でK点を出す | （なし） |
| 電卓版2 | 記述式漫画_R8-Q21-K_電卓版_p02.png | 電卓①：4つの点を記憶 | R8-Q21-K_b_dk1.png、R8-Q21-K_dk_kioku.png |
| 電卓版3 | 記述式漫画_R8-Q21-K_電卓版_p03.png | 電卓②：L点を出して記憶 | R8-Q21-K_b_dk2.png、R8-Q21-K_dk_L.png |
| 電卓版4 | 記述式漫画_R8-Q21-K_電卓版_p04.png | 電卓③：計算の道すじと記憶の使い道 | R8-Q21-K_b_dk3a.png、R8-Q21-K_b_dk3b.png |
| 電卓版5 | 記述式漫画_R8-Q21-K_電卓版_p05.png | 電卓④：a を X に記憶 | R8-Q21-K_b_dk4.png、R8-Q21-K_dk_a.png |
| 電卓版6 | 記述式漫画_R8-Q21-K_電卓版_p06.png | 電卓⑤：b を Y に記憶 | R8-Q21-K_b_dk5.png、R8-Q21-K_dk_b.png |
| 電卓版7 | 記述式漫画_R8-Q21-K_電卓版_p07.png | 電卓⑥：分子 F × X − D × Y | R8-Q21-K_b_dk6.png、R8-Q21-K_dk_bunshi.png |
| 電卓版8 | 記述式漫画_R8-Q21-K_電卓版_p08.png | 電卓⑦：(X − Y) で割る | R8-Q21-K_b_dk7.png、R8-Q21-K_dk_waru.png |
| 電卓版9 | 記述式漫画_R8-Q21-K_電卓版_p09.png | 電卓⑧：実部を E に記憶 | R8-Q21-K_b_dk8.png、R8-Q21-K_dk_jitsubu_x.png |
| 電卓版10 | 記述式漫画_R8-Q21-K_電卓版_p10.png | 電卓⑨：(E − F) × X | R8-Q21-K_b_dk9.png、R8-Q21-K_dk_kake.png |
| 電卓版11 | 記述式漫画_R8-Q21-K_電卓版_p11.png | 電卓⑩：実部が Y、K点が出る | R8-Q21-K_dk_jitsubu_y.png、R8-Q21-K_b_dk10.png |
| 電卓版12 | 記述式漫画_R8-Q21-K_電卓版_p12.png | つまずき：記憶のXと座標のX | R8-Q21-K_b_dk_tsumazuki.png |
| 電卓版13 | 記述式漫画_R8-Q21-K_電卓版_p13.png | まとめ：電卓でK点を出す順 | R8-Q21-K_dk_matome.png |
| （見出し画像） | 記述式漫画_R8-Q21-K_見出し_note.png／記述式漫画_R8-Q21-K_見出し_IG.png | 見出し画像 | （なし） |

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
Codex が GitHub を読めるときは A、読めないときは B（ZIP `記述式漫画_R8-Q21-K_はめ込み一式.zip` を一緒に渡す）、PC にリポジトリがあり Codex をPCで動かすときは C。Codex が Python を動かせないときは、生成した画像を Claude に渡せば貼り込みを代わりに行う。

全34枚（本文16・別解5・電卓版13）＋見出し画像2枚、貼る図 48枚。

## 予備A：GitHub から読む

---ここから---

GitHub のリポジトリ ThREE100/chosashi-app（https://github.com/ThREE100/chosashi-app 、ブランチ main）の学習まんがのプロンプトで、画像を作ってください。

- プロンプト：https://github.com/ThREE100/chosashi-app/blob/main/note-articles-Kijyutsu/manga/R8/Q21/r8-q21-k-manga_prompts.md
- 貼る図：https://github.com/ThREE100/chosashi-app/tree/main/note-articles-Kijyutsu/manga/fig （URL は https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/<名前>.png）
- 構成の型（確認用）：https://github.com/ThREE100/chosashi-app/blob/main/note-articles-Kijyutsu/manga/KATA.md

## 手順
1. git clone https://github.com/ThREE100/chosashi-app.git && cd chosashi-app（手元にあれば git pull origin main）。Python の Pillow を入れる（pip install pillow）。
2. プロンプトのファイルの各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。添付の6枚を参照画像にする（鳥が先生、女性が生徒）。
3. 生成した画像を、下の一覧の保存名でリポジトリの外の作業フォルダに保存する。
4. 図のあるページは `python3 tools/gakushu_manga/paste_fig.py <保存した画像> note-articles-Kijyutsu/manga/R8/Q21/r8-q21-k-manga_prompts.md <ページ指定>` を実行する（例：別解の8ページ目は「別解8」、電卓版の3ページ目は「電卓版3」）。1024×1536 にそろえてから貼り、名前の末尾に _fig を付けて保存される。これを完成の画像にする。
5. 下の「確かめること」を見て、だめなページだけ1回作り直す（2回目もだめなら、そのまま渡して何が直らなかったかを報告する）。
6. 完成の画像（_fig 付き。図のないページはそのまま）と、ページごとの確認結果を報告する。

## 決まり（はめ込み方式）
- 図・計算式・数・電卓のキーと表示は、Claude が作った正確な PNG を後から貼る。画像生成では描かない。
- プロンプトの「PASTE-IN RECTANGLE」の枠は、白く空けたままにする（何も描かない）。数字・式は枠の外にも描かない。
- 生成したら、図のあるページは必ず paste_fig.py で PNG を枠に貼る（崩れていなくても必ず）。貼ったあとの画像を完成とする。

## ページと貼る図の一覧

| 貼るときのページ指定 | 保存名 | 見出し | 貼る図 |
|---|---|---|---|
| 1 | 記述式漫画_R8-Q21-K_p01.png | 扉：K点を求める | （なし） |
| 2 | 記述式漫画_R8-Q21-K_p02.png | 図で見る：K点とL点はどこ？ | R8-Q21-K_mondai.png |
| 3 | 記述式漫画_R8-Q21-K_p03.png | 着眼点①：注の文を図形の言葉に訳す | R8-Q21-K_b_chakugan1.png |
| 4 | 記述式漫画_R8-Q21-K_p04.png | 着眼点②：条件を2つ数え、芋づるでたどる | R8-Q21-K_b_chakugan2.png |
| 5 | 記述式漫画_R8-Q21-K_p05.png | つまずき：L点の向き | R8-Q21-K_b_tsumazuki_L.png |
| 6 | 記述式漫画_R8-Q21-K_p06.png | L点：Mから真北に6.05m | R8-Q21-K_L.png、R8-Q21-K_b_L.png |
| 7 | 記述式漫画_R8-Q21-K_p07.png | つまずき：ほとんど真南 | R8-Q21-K_b_tsumazuki_K.png |
| 8 | 記述式漫画_R8-Q21-K_p08.png | 交点①：全体像 | R8-Q21-K_zentai.png、R8-Q21-K_b_zentai.png |
| 9 | 記述式漫画_R8-Q21-K_p09.png | 交点②：2本の向きを方向角で表す | R8-Q21-K_houkou_a.png、R8-Q21-K_houkou_b.png、R8-Q21-K_b_houkou.png |
| 10 | 記述式漫画_R8-Q21-K_p10.png | 交点③：方向角を tan ＋ i に直す | R8-Q21-K_b_tan.png |
| 11 | 記述式漫画_R8-Q21-K_p11.png | 交点④：直線の式から X の式へ | R8-Q21-K_b_shiki.png |
| 12 | 記述式漫画_R8-Q21-K_p12.png | 交点⑤：X を電卓で出す | R8-Q21-K_b_x.png |
| 13 | 記述式漫画_R8-Q21-K_p13.png | 交点⑥：Y を計算してK点 | R8-Q21-K_b_y.png |
| 14 | 記述式漫画_R8-Q21-K_p14.png | 答えの図：K点を確かめる | R8-Q21-K_kotae.png、R8-Q21-K_b_kensan.png |
| 15 | 記述式漫画_R8-Q21-K_p15.png | 本番で手が止まったら | R8-Q21-K_b_tejun.png |
| 16 | 記述式漫画_R8-Q21-K_p16.png | まとめ：K点のポイント | R8-Q21-K_matome.png |
| 別解8 | 記述式漫画_R8-Q21-K_別解_p08.png | 別解①：K ＝ J ＋ t × (L − J) | R8-Q21-K_b_betsu1.png |
| 別解9 | 記述式漫画_R8-Q21-K_別解_p09.png | 別解②：直線DIへの垂線を引く | R8-Q21-K_hojosen.png、R8-Q21-K_b_betsu2.png |
| 別解10 | 記述式漫画_R8-Q21-K_別解_p10.png | 別解③：高さの比は面積の比 | R8-Q21-K_b_betsu3.png |
| 別解11 | 記述式漫画_R8-Q21-K_別解_p11.png | 別解④：t を出してK点 | R8-Q21-K_b_betsu4.png |
| 別解12 | 記述式漫画_R8-Q21-K_別解_p12.png | 別解⑤：交点の式とのつながり | R8-Q21-K_b_betsu5.png |
| 電卓版1 | 記述式漫画_R8-Q21-K_電卓版_p01.png | 扉：電卓でK点を出す | （なし） |
| 電卓版2 | 記述式漫画_R8-Q21-K_電卓版_p02.png | 電卓①：4つの点を記憶 | R8-Q21-K_b_dk1.png、R8-Q21-K_dk_kioku.png |
| 電卓版3 | 記述式漫画_R8-Q21-K_電卓版_p03.png | 電卓②：L点を出して記憶 | R8-Q21-K_b_dk2.png、R8-Q21-K_dk_L.png |
| 電卓版4 | 記述式漫画_R8-Q21-K_電卓版_p04.png | 電卓③：計算の道すじと記憶の使い道 | R8-Q21-K_b_dk3a.png、R8-Q21-K_b_dk3b.png |
| 電卓版5 | 記述式漫画_R8-Q21-K_電卓版_p05.png | 電卓④：a を X に記憶 | R8-Q21-K_b_dk4.png、R8-Q21-K_dk_a.png |
| 電卓版6 | 記述式漫画_R8-Q21-K_電卓版_p06.png | 電卓⑤：b を Y に記憶 | R8-Q21-K_b_dk5.png、R8-Q21-K_dk_b.png |
| 電卓版7 | 記述式漫画_R8-Q21-K_電卓版_p07.png | 電卓⑥：分子 F × X − D × Y | R8-Q21-K_b_dk6.png、R8-Q21-K_dk_bunshi.png |
| 電卓版8 | 記述式漫画_R8-Q21-K_電卓版_p08.png | 電卓⑦：(X − Y) で割る | R8-Q21-K_b_dk7.png、R8-Q21-K_dk_waru.png |
| 電卓版9 | 記述式漫画_R8-Q21-K_電卓版_p09.png | 電卓⑧：実部を E に記憶 | R8-Q21-K_b_dk8.png、R8-Q21-K_dk_jitsubu_x.png |
| 電卓版10 | 記述式漫画_R8-Q21-K_電卓版_p10.png | 電卓⑨：(E − F) × X | R8-Q21-K_b_dk9.png、R8-Q21-K_dk_kake.png |
| 電卓版11 | 記述式漫画_R8-Q21-K_電卓版_p11.png | 電卓⑩：実部が Y、K点が出る | R8-Q21-K_dk_jitsubu_y.png、R8-Q21-K_b_dk10.png |
| 電卓版12 | 記述式漫画_R8-Q21-K_電卓版_p12.png | つまずき：記憶のXと座標のX | R8-Q21-K_b_dk_tsumazuki.png |
| 電卓版13 | 記述式漫画_R8-Q21-K_電卓版_p13.png | まとめ：電卓でK点を出す順 | R8-Q21-K_dk_matome.png |
| （見出し画像） | 記述式漫画_R8-Q21-K_見出し_note.png／記述式漫画_R8-Q21-K_見出し_IG.png | 見出し画像 | （なし） |

## 確かめること（ページごと。だめならそのページだけ1回作り直す）
- 貼った図が、人物・吹き出し・ナレーションの上にかぶっていない（かぶったら、枠を空けるよう作り直す）
- 枠の外に、画像生成で描いた数字・式・記号がない。吹き出し・ナレーションの文字がプロンプトと一字一句同じ
- コマの位置がプロンプトの panel position とおおむね同じ。名前・役割名（トリ先生・先生・生徒など）がどこにもない
- 生徒は I-01〜03 の顔・髪型・服装のまま、鳥の先生と同じ画風。腕は左右1本ずつ、指は5本ずつ

## してはいけないこと
- リポジトリのファイルを書き換えない。リポジトリの中に画像を置かない。commit・push はしない。

---ここまで---

## 予備B：手で渡す（ZIP を添付する）

Claude が `/mnt/project-files/` に置いた `記述式漫画_R8-Q21-K_はめ込み一式.zip` をダウンロードし、キャラクターシート6枚と一緒に Codex に添付する。ZIP の中身：プロンプト（`r8-q21-k-manga_prompts.md`）、貼る図（`fig/` に 48枚）、貼る道具（`paste_fig.py`）、この指示文。

---ここから---

添付の ZIP `記述式漫画_R8-Q21-K_はめ込み一式.zip` を展開し、その中のプロンプトで学習まんがの画像を作ってください。GitHub は読まなくてかまいません。

## 手順
1. ZIP を展開して、そのフォルダに移る。Python の Pillow を入れる（pip install pillow）。
2. `r8-q21-k-manga_prompts.md` の各ページの見出しの下にある ``` で囲まれたプロンプトを、1文字も変えずに使い、1つにつき1枚生成する。添付の6枚（鳥が先生、女性が生徒）を参照画像にする。
3. 生成した画像を、下の一覧の保存名で保存する。
4. 図のあるページは `python3 paste_fig.py <保存した画像> r8-q21-k-manga_prompts.md <ページ指定>` を実行する（fig/ の正確な図が枠に貼られ、_fig 付きの名前で保存される）。Python を動かせないときは、生成した画像だけを返す（貼り込みは別に行う）。
5. 下の「確かめること」を見て、だめなページだけ1回作り直す。
6. 完成の画像と、ページごとの確認結果を返す。

## 決まり（はめ込み方式）
- 図・計算式・数・電卓のキーと表示は、Claude が作った正確な PNG を後から貼る。画像生成では描かない。
- プロンプトの「PASTE-IN RECTANGLE」の枠は、白く空けたままにする（何も描かない）。数字・式は枠の外にも描かない。
- 生成したら、図のあるページは必ず paste_fig.py で PNG を枠に貼る（崩れていなくても必ず）。貼ったあとの画像を完成とする。

## ページと貼る図の一覧

| 貼るときのページ指定 | 保存名 | 見出し | 貼る図 |
|---|---|---|---|
| 1 | 記述式漫画_R8-Q21-K_p01.png | 扉：K点を求める | （なし） |
| 2 | 記述式漫画_R8-Q21-K_p02.png | 図で見る：K点とL点はどこ？ | R8-Q21-K_mondai.png |
| 3 | 記述式漫画_R8-Q21-K_p03.png | 着眼点①：注の文を図形の言葉に訳す | R8-Q21-K_b_chakugan1.png |
| 4 | 記述式漫画_R8-Q21-K_p04.png | 着眼点②：条件を2つ数え、芋づるでたどる | R8-Q21-K_b_chakugan2.png |
| 5 | 記述式漫画_R8-Q21-K_p05.png | つまずき：L点の向き | R8-Q21-K_b_tsumazuki_L.png |
| 6 | 記述式漫画_R8-Q21-K_p06.png | L点：Mから真北に6.05m | R8-Q21-K_L.png、R8-Q21-K_b_L.png |
| 7 | 記述式漫画_R8-Q21-K_p07.png | つまずき：ほとんど真南 | R8-Q21-K_b_tsumazuki_K.png |
| 8 | 記述式漫画_R8-Q21-K_p08.png | 交点①：全体像 | R8-Q21-K_zentai.png、R8-Q21-K_b_zentai.png |
| 9 | 記述式漫画_R8-Q21-K_p09.png | 交点②：2本の向きを方向角で表す | R8-Q21-K_houkou_a.png、R8-Q21-K_houkou_b.png、R8-Q21-K_b_houkou.png |
| 10 | 記述式漫画_R8-Q21-K_p10.png | 交点③：方向角を tan ＋ i に直す | R8-Q21-K_b_tan.png |
| 11 | 記述式漫画_R8-Q21-K_p11.png | 交点④：直線の式から X の式へ | R8-Q21-K_b_shiki.png |
| 12 | 記述式漫画_R8-Q21-K_p12.png | 交点⑤：X を電卓で出す | R8-Q21-K_b_x.png |
| 13 | 記述式漫画_R8-Q21-K_p13.png | 交点⑥：Y を計算してK点 | R8-Q21-K_b_y.png |
| 14 | 記述式漫画_R8-Q21-K_p14.png | 答えの図：K点を確かめる | R8-Q21-K_kotae.png、R8-Q21-K_b_kensan.png |
| 15 | 記述式漫画_R8-Q21-K_p15.png | 本番で手が止まったら | R8-Q21-K_b_tejun.png |
| 16 | 記述式漫画_R8-Q21-K_p16.png | まとめ：K点のポイント | R8-Q21-K_matome.png |
| 別解8 | 記述式漫画_R8-Q21-K_別解_p08.png | 別解①：K ＝ J ＋ t × (L − J) | R8-Q21-K_b_betsu1.png |
| 別解9 | 記述式漫画_R8-Q21-K_別解_p09.png | 別解②：直線DIへの垂線を引く | R8-Q21-K_hojosen.png、R8-Q21-K_b_betsu2.png |
| 別解10 | 記述式漫画_R8-Q21-K_別解_p10.png | 別解③：高さの比は面積の比 | R8-Q21-K_b_betsu3.png |
| 別解11 | 記述式漫画_R8-Q21-K_別解_p11.png | 別解④：t を出してK点 | R8-Q21-K_b_betsu4.png |
| 別解12 | 記述式漫画_R8-Q21-K_別解_p12.png | 別解⑤：交点の式とのつながり | R8-Q21-K_b_betsu5.png |
| 電卓版1 | 記述式漫画_R8-Q21-K_電卓版_p01.png | 扉：電卓でK点を出す | （なし） |
| 電卓版2 | 記述式漫画_R8-Q21-K_電卓版_p02.png | 電卓①：4つの点を記憶 | R8-Q21-K_b_dk1.png、R8-Q21-K_dk_kioku.png |
| 電卓版3 | 記述式漫画_R8-Q21-K_電卓版_p03.png | 電卓②：L点を出して記憶 | R8-Q21-K_b_dk2.png、R8-Q21-K_dk_L.png |
| 電卓版4 | 記述式漫画_R8-Q21-K_電卓版_p04.png | 電卓③：計算の道すじと記憶の使い道 | R8-Q21-K_b_dk3a.png、R8-Q21-K_b_dk3b.png |
| 電卓版5 | 記述式漫画_R8-Q21-K_電卓版_p05.png | 電卓④：a を X に記憶 | R8-Q21-K_b_dk4.png、R8-Q21-K_dk_a.png |
| 電卓版6 | 記述式漫画_R8-Q21-K_電卓版_p06.png | 電卓⑤：b を Y に記憶 | R8-Q21-K_b_dk5.png、R8-Q21-K_dk_b.png |
| 電卓版7 | 記述式漫画_R8-Q21-K_電卓版_p07.png | 電卓⑥：分子 F × X − D × Y | R8-Q21-K_b_dk6.png、R8-Q21-K_dk_bunshi.png |
| 電卓版8 | 記述式漫画_R8-Q21-K_電卓版_p08.png | 電卓⑦：(X − Y) で割る | R8-Q21-K_b_dk7.png、R8-Q21-K_dk_waru.png |
| 電卓版9 | 記述式漫画_R8-Q21-K_電卓版_p09.png | 電卓⑧：実部を E に記憶 | R8-Q21-K_b_dk8.png、R8-Q21-K_dk_jitsubu_x.png |
| 電卓版10 | 記述式漫画_R8-Q21-K_電卓版_p10.png | 電卓⑨：(E − F) × X | R8-Q21-K_b_dk9.png、R8-Q21-K_dk_kake.png |
| 電卓版11 | 記述式漫画_R8-Q21-K_電卓版_p11.png | 電卓⑩：実部が Y、K点が出る | R8-Q21-K_dk_jitsubu_y.png、R8-Q21-K_b_dk10.png |
| 電卓版12 | 記述式漫画_R8-Q21-K_電卓版_p12.png | つまずき：記憶のXと座標のX | R8-Q21-K_b_dk_tsumazuki.png |
| 電卓版13 | 記述式漫画_R8-Q21-K_電卓版_p13.png | まとめ：電卓でK点を出す順 | R8-Q21-K_dk_matome.png |
| （見出し画像） | 記述式漫画_R8-Q21-K_見出し_note.png／記述式漫画_R8-Q21-K_見出し_IG.png | 見出し画像 | （なし） |

## 確かめること（ページごと。だめならそのページだけ1回作り直す）
- 貼った図が、人物・吹き出し・ナレーションの上にかぶっていない（かぶったら、枠を空けるよう作り直す）
- 枠の外に、画像生成で描いた数字・式・記号がない。吹き出し・ナレーションの文字がプロンプトと一字一句同じ
- コマの位置がプロンプトの panel position とおおむね同じ。名前・役割名（トリ先生・先生・生徒など）がどこにもない
- 生徒は I-01〜03 の顔・髪型・服装のまま、鳥の先生と同じ画風。腕は左右1本ずつ、指は5本ずつ

---ここまで---
