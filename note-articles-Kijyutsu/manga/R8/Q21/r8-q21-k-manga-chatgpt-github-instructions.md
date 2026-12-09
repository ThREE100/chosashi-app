# ChatGPTに貼る指示文（GitHubから直接読み込ませる形・令和8年度 第21問（土地） 計算編　K点の出し方 学習まんが）

使い方：GitHubと接続したChatGPTに、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付し、「ここから」〜「ここまで」を貼る。1回の返事で1ページだけ作らせ、2ページ目からは同じチャットで下の1行を送る（全16ページ＋見出し画像2枚）。
ChatGPTがリポジトリを読めなかったときは、`note-articles-Kijyutsu/manga/R8/Q21/r8-q21-k-manga_prompts.md` の該当ページのコードブロックの中身を、そのまま全文貼る（6枚の添付と一言はそのまま）。

**図のあるページ**（下の一覧）は、そのページの図のPNGを、上のURLから保存して一緒に添付する（ChatGPTに図を描かせない。添付した図をそのまま置かせる）。生成された画像で図が崩れていたら、手元で `python3 tools/gakushu_manga/paste_fig.py <生成した画像> note-articles-Kijyutsu/manga/R8/Q21/r8-q21-k-manga_prompts.md <ページ番号>` を実行すると、正確な図が枠に貼り直される。

- 2ページ目：R8-Q21-K_mondai.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_mondai.png
- 6ページ目：R8-Q21-K_L.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_L.png
- 8ページ目：R8-Q21-K_zentai.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_zentai.png
- 9ページ目：R8-Q21-K_houkou_a.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_a.png
- 9ページ目：R8-Q21-K_houkou_b.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_houkou_b.png
- 14ページ目：R8-Q21-K_kotae.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/note-articles-Kijyutsu/manga/fig/R8-Q21-K_kotae.png

---ここから---

接続しているGitHubのリポジトリ ThREE100/chosashi-app（ブランチ main）から、次のファイルを読んでください。
https://github.com/ThREE100/chosashi-app/blob/main/note-articles-Kijyutsu/manga/R8/Q21/r8-q21-k-manga_prompts.md

このファイルの見出し「## 1ページ目：扉：K点を求める」の下にある ``` で囲まれたプロンプトを、1文字も変えずに（要約・翻訳・言い換えをせずに）使って、画像を1枚作ってください。コードブロックの外の説明文と、ほかの見出しのプロンプトは使いません。

- 添付した6枚のうち、鳥の3枚（キャラクターシート_トリ先生_01〜03）が先生、女性の3枚（キャラクターシート_I-01〜03）が生徒です。
- 名前・役割名は画像のどこにも書かないでください。話し手は、絵と吹き出しのしっぽで見分けます。
- 大きさは 1024×1536（縦長）。作るのはこの1ページだけです。
- プロンプトに「FIGURE SLOT」があるページでは、添付した図の画像を、指定の枠にそのまま置いてください。図を描き直したり、線・文字・数字を変えたりしないでください。
- 作る前に、読み込んだプロンプトの最初の1行（「Draw page 1 of 16 …」で始まる行）をそのまま返事に書いて、正しいプロンプトを読めたことを示してから画像を作ってください。読めなかったときは、画像を作らずに「読めなかった」と答えてください。

---ここまで---

2ページ目以降は、同じチャットで次の1行だけを送る（○に数字）。図のあるページは、その図のPNGを添付してから送る。
「同じファイルの『## ○ページ目：…』の見出しの下のプロンプトで、同じやり方で次の1枚を作ってください。最初の1行を書いてから作ってください。」

途中のページから作り直すとき（例：4ページ目から）は、上の「ここから」〜「ここまで」の『## 1ページ目：扉：K点を求める』をそのページの見出しに、「Draw page 1 of 16」をそのページの番号に替えて貼る。

見出し画像は、次の1行を送る（大きさはプロンプトのとおり）。
「同じファイルの『## 見出し画像（note用 1280×670）』の見出しの下のプロンプトで、同じやり方で1枚作ってください。最初の1行を書いてから作ってください。」（Instagram用は見出しを『## 見出し画像（Instagram用 1080×1440）』に替える）

ページの見出し一覧（コピー用。図を添付するページに印）：

- ## 1ページ目：扉：K点を求める
- ## 2ページ目：図で見る：K点とL点はどこ？　← 図を添付：R8-Q21-K_mondai.png
- ## 3ページ目：着眼点①：注の文を図形の言葉に訳す
- ## 4ページ目：着眼点②：条件を2つ数え、芋づるでたどる
- ## 5ページ目：つまずき：L点の向き
- ## 6ページ目：L点：Mから真北に6.05m　← 図を添付：R8-Q21-K_L.png
- ## 7ページ目：つまずき：ほとんど真南
- ## 8ページ目：交点①：全体像　← 図を添付：R8-Q21-K_zentai.png
- ## 9ページ目：交点②：2本の向きを方向角で表す　← 図を添付：R8-Q21-K_houkou_a.png、R8-Q21-K_houkou_b.png
- ## 10ページ目：交点③：方向角を tan ＋ i に直す
- ## 11ページ目：交点④：直線の式から X の式へ
- ## 12ページ目：交点⑤：X を電卓で出す
- ## 13ページ目：交点⑥：Y を計算してK点
- ## 14ページ目：答えの図：K点を確かめる　← 図を添付：R8-Q21-K_kotae.png
- ## 15ページ目：本番で手が止まったら
- ## 16ページ目：まとめ：K点のポイント

別解の版（同じファイルの後ろ。本解答の同じ番号のページと差し替えて使う。最初の1行は本解答と同じ「Draw page ○ of …」）：

- ## 別解 8ページ目：別解①：K ＝ J ＋ t × (L − J)
- ## 別解 9ページ目：別解②：直線DIへの垂線を引く　← 図を添付：R8-Q21-K_hojosen.png
- ## 別解 10ページ目：別解③：高さの比は面積の比
- ## 別解 11ページ目：別解④：t を出してK点
- ## 別解 12ページ目：別解⑤：交点の式とのつながり

電卓版（同じファイルの後ろ。単独で読む版。全13ページで、1ページ目から順に作る。図のあるページは図のPNGを添付する）：

- ## 電卓版 1ページ目：扉：電卓でK点を出す
- ## 電卓版 2ページ目：電卓①：4つの点を記憶　← 図を添付：R8-Q21-K_dk_kioku.png
- ## 電卓版 3ページ目：電卓②：L点を出して記憶　← 図を添付：R8-Q21-K_dk_L.png
- ## 電卓版 4ページ目：電卓③：計算の道すじと記憶の使い道
- ## 電卓版 5ページ目：電卓④：a を X に記憶　← 図を添付：R8-Q21-K_dk_a.png
- ## 電卓版 6ページ目：電卓⑤：b を Y に記憶　← 図を添付：R8-Q21-K_dk_b.png
- ## 電卓版 7ページ目：電卓⑥：分子 F × X − D × Y　← 図を添付：R8-Q21-K_dk_bunshi.png
- ## 電卓版 8ページ目：電卓⑦：(X − Y) で割る　← 図を添付：R8-Q21-K_dk_waru.png
- ## 電卓版 9ページ目：電卓⑧：実部を E に記憶　← 図を添付：R8-Q21-K_dk_jitsubu_x.png
- ## 電卓版 10ページ目：電卓⑨：(E − F) × X　← 図を添付：R8-Q21-K_dk_kake.png
- ## 電卓版 11ページ目：電卓⑩：実部が Y、K点が出る　← 図を添付：R8-Q21-K_dk_jitsubu_y.png
- ## 電卓版 12ページ目：つまずき：記憶のXと座標のX
- ## 電卓版 13ページ目：まとめ：電卓でK点を出す順