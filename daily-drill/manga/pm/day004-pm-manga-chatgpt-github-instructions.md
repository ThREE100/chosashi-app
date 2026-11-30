# ChatGPTに貼る指示文（GitHubから直接読み込ませる形・毎日ドリル 第4日（夜） 学習まんが）

使い方：GitHubと接続したChatGPTに、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付し、「ここから」〜「ここまで」を貼る。1回の返事で1ページだけ作らせ、2ページ目からは同じチャットで下の1行を送る（全16ページ＋見出し画像2枚）。
ChatGPTがリポジトリを読めなかったときは、`daily-drill/manga/pm/day004-pm-manga_prompts.md` の該当ページのコードブロックの中身を、そのまま全文貼る（6枚の添付と一言はそのまま）。

**図のあるページ**（下の一覧）は、そのページの図のPNGを、上のURLから保存して一緒に添付する（ChatGPTに図を描かせない。添付した図をそのまま置かせる）。生成された画像で図が崩れていたら、手元で `python3 tools/gakushu_manga/paste_fig.py <生成した画像> daily-drill/manga/pm/day004-pm-manga_prompts.md <ページ番号>` を実行すると、正確な図が枠に貼り直される。

- 2ページ目：PM-04_mondai.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-04_mondai.png
- 4ページ目：PM-04_gaiyou.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-04_gaiyou.png
- 5ページ目：PM-04_houkou.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-04_houkou.png
- 8ページ目：PM-04_kouten_h.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-04_kouten_h.png
- 10ページ目：PM-04_kouten_ig.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-04_kouten_ig.png
- 12ページ目：PM-04_suisen.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-04_suisen.png
- 15ページ目：PM-04_kotae.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-04_kotae.png

---ここから---

接続しているGitHubのリポジトリ ThREE100/chosashi-app（ブランチ main）から、次のファイルを読んでください。
https://github.com/ThREE100/chosashi-app/blob/main/daily-drill/manga/pm/day004-pm-manga_prompts.md

このファイルの見出し「## 1ページ目：扉：3つの点と距離を出す」の下にある ``` で囲まれたプロンプトを、1文字も変えずに（要約・翻訳・言い換えをせずに）使って、画像を1枚作ってください。コードブロックの外の説明文と、ほかの見出しのプロンプトは使いません。

- 添付した6枚のうち、鳥の3枚（キャラクターシート_トリ先生_01〜03）が先生、女性の3枚（キャラクターシート_I-01〜03）が生徒です。
- 名前・役割名は画像のどこにも書かないでください。話し手は、絵と吹き出しのしっぽで見分けます。
- 大きさは 1024×1536（縦長）。作るのはこの1ページだけです。
- プロンプトに「FIGURE SLOT」があるページでは、添付した図の画像を、指定の枠にそのまま置いてください。図を描き直したり、線・文字・数字を変えたりしないでください。
- 作る前に、読み込んだプロンプトの最初の1行（「Draw page 1 of 16 …」で始まる行）をそのまま返事に書いて、正しいプロンプトを読めたことを示してから画像を作ってください。読めなかったときは、画像を作らずに「読めなかった」と答えてください。

---ここまで---

2ページ目以降は、同じチャットで次の1行だけを送る（○に数字）。図のあるページは、その図のPNGを添付してから送る。
「同じファイルの『## ○ページ目：…』の見出しの下のプロンプトで、同じやり方で次の1枚を作ってください。最初の1行を書いてから作ってください。」

途中のページから作り直すとき（例：4ページ目から）は、上の「ここから」〜「ここまで」の『## 1ページ目：扉：3つの点と距離を出す』をそのページの見出しに、「Draw page 1 of 16」をそのページの番号に替えて貼る。

見出し画像は、次の1行を送る（大きさはプロンプトのとおり）。
「同じファイルの『## 見出し画像（note用 1280×670）』の見出しの下のプロンプトで、同じやり方で1枚作ってください。最初の1行を書いてから作ってください。」（Instagram用は見出しを『## 見出し画像（Instagram用 1080×1440）』に替える）

ページの見出し一覧（コピー用。図を添付するページに印）：

- ## 1ページ目：扉：3つの点と距離を出す
- ## 2ページ目：図で見る：求める点と、ずらした線　← 図を添付：PM-04_mondai.png
- ## 3ページ目：つまずき：離れの測り方
- ## 4ページ目：全体像：3つの点と距離を出す道すじ　← 図を添付：PM-04_gaiyou.png
- ## 5ページ目：①：ABの方向角α　← 図を添付：PM-04_houkou.png
- ## 6ページ目：②：直角に1.20m動かした点A′
- ## 7ページ目：道具：tan ＋ i で交点のX
- ## 8ページ目：③：点H（CDの向き）　← 図を添付：PM-04_kouten_h.png
- ## 9ページ目：③：点Hの座標
- ## 10ページ目：④：点I（EFの向き）　← 図を添付：PM-04_kouten_ig.png
- ## 11ページ目：④：点Iの座標
- ## 12ページ目：⑤：垂線の向き　← 図を添付：PM-04_suisen.png
- ## 13ページ目：⑤：点Jの座標
- ## 14ページ目：⑥：KからHIまでの距離
- ## 15ページ目：答えの図　← 図を添付：PM-04_kotae.png
- ## 16ページ目：まとめ：この問題のポイント

別解の版（同じファイルの後ろ。本解答の同じ番号のページと差し替えて使う。最初の1行は本解答と同じ「Draw page ○ of …」）：

- ## 別解 5ページ目：別解①：ABの向きの長さ1の矢印
- ## 別解 6ページ目：別解②：点A′
- ## 別解 7ページ目：別解③：交点を比 t で出す　← 図を添付：PM-04_kouten_h0.png
- ## 別解 8ページ目：別解④：点H
- ## 別解 9ページ目：別解⑤：点I（式の形）　← 図を添付：PM-04_kouten_i.png
- ## 別解 10ページ目：別解⑥：点I
- ## 別解 11ページ目：別解⑦：垂線の足の考え方　← 図を添付：PM-04_suisen.png
- ## 別解 12ページ目：別解⑧：点J
- ## 別解 13ページ目：まとめ：別解のポイント

電卓版（同じファイルの後ろ。単独で読む版。全14ページで、1ページ目から順に作る。図のあるページは図のPNGを添付する）：

- ## 電卓版 1ページ目：扉：電卓で交点と距離を出す
- ## 電卓版 2ページ目：電卓①：点を記憶する　← 図を添付：PM-04_dk_kioku.png
- ## 電卓版 3ページ目：電卓②：記憶の使い道
- ## 電卓版 4ページ目：電卓③：a を X に　← 図を添付：PM-04_dk_a.png
- ## 電卓版 5ページ目：電卓④：A′ を A に　← 図を添付：PM-04_dk_ap.png
- ## 電卓版 6ページ目：電卓⑤：b を B に、H の X　← 図を添付：PM-04_dk_hx.png
- ## 電卓版 7ページ目：電卓⑥：H の Y と記憶　← 図を添付：PM-04_dk_hy.png
- ## 電卓版 8ページ目：電卓⑦：c を B に、I の X　← 図を添付：PM-04_dk_ix.png
- ## 電卓版 9ページ目：電卓⑧：I の Y　← 図を添付：PM-04_dk_iy.png
- ## 電卓版 10ページ目：電卓⑨：直角の向き p　← 図を添付：PM-04_dk_p.png
- ## 電卓版 11ページ目：電卓⑩：J の X と Y　← 図を添付：PM-04_dk_j.png
- ## 電卓版 12ページ目：電卓⑪：距離　← 図を添付：PM-04_dk_kyori.png
- ## 電卓版 13ページ目：つまずき：記憶の文字と座標の文字
- ## 電卓版 14ページ目：まとめ：電卓で出す順