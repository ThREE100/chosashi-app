# ChatGPTに貼る指示文（GitHubから直接読み込ませる形・毎日ドリル 第8日（夜） 学習まんが）

使い方：GitHubと接続したChatGPTに、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付し、「ここから」〜「ここまで」を貼る。1回の返事で1ページだけ作らせ、2ページ目からは同じチャットで下の1行を送る（全15ページ＋見出し画像2枚）。
ChatGPTがリポジトリを読めなかったときは、`daily-drill/manga/pm/day008-pm-manga_prompts.md` の該当ページのコードブロックの中身を、そのまま全文貼る（6枚の添付と一言はそのまま）。

**図のあるページ**（下の一覧）は、そのページの図のPNGを、上のURLから保存して一緒に添付する（ChatGPTに図を描かせない。添付した図をそのまま置かせる）。生成された画像で図が崩れていたら、手元で `python3 tools/gakushu_manga/paste_fig.py <生成した画像> daily-drill/manga/pm/day008-pm-manga_prompts.md <ページ番号>` を実行すると、正確な図が枠に貼り直される。

- 2ページ目：PM-08_mondai.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_mondai.png
- 4ページ目：PM-08_gaiyou.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_gaiyou.png
- 5ページ目：PM-08_houshaku.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_houshaku.png
- 6ページ目：PM-08_kouten_d.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_kouten_d.png
- 8ページ目：PM-08_ef.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_ef.png
- 9ページ目：PM-08_zahyou_zentai.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_zahyou_zentai.png
- 10ページ目：PM-08_zahyou_i.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_zahyou_i.png
- 11ページ目：PM-08_zahyou_ro.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_zahyou_ro.png
- 14ページ目：PM-08_kotae.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-08_kotae.png

---ここから---

接続しているGitHubのリポジトリ ThREE100/chosashi-app（ブランチ main）から、次のファイルを読んでください。
https://github.com/ThREE100/chosashi-app/blob/main/daily-drill/manga/pm/day008-pm-manga_prompts.md

このファイルの見出し「## 1ページ目：扉：地積更正は要る？」の下にある ``` で囲まれたプロンプトを、1文字も変えずに（要約・翻訳・言い換えをせずに）使って、画像を1枚作ってください。コードブロックの外の説明文と、ほかの見出しのプロンプトは使いません。

- 添付した6枚のうち、鳥の3枚（キャラクターシート_トリ先生_01〜03）が先生、女性の3枚（キャラクターシート_I-01〜03）が生徒です。
- 名前・役割名は画像のどこにも書かないでください。話し手は、絵と吹き出しのしっぽで見分けます。
- 大きさは 1024×1536（縦長）。作るのはこの1ページだけです。
- プロンプトに「FIGURE SLOT」があるページでは、添付した図の画像を、指定の枠にそのまま置いてください。図を描き直したり、線・文字・数字を変えたりしないでください。
- 作る前に、読み込んだプロンプトの最初の1行（「Draw page 1 of 15 …」で始まる行）をそのまま返事に書いて、正しいプロンプトを読めたことを示してから画像を作ってください。読めなかったときは、画像を作らずに「読めなかった」と答えてください。

---ここまで---

2ページ目以降は、同じチャットで次の1行だけを送る（○に数字）。図のあるページは、その図のPNGを添付してから送る。
「同じファイルの『## ○ページ目：…』の見出しの下のプロンプトで、同じやり方で次の1枚を作ってください。最初の1行を書いてから作ってください。」

途中のページから作り直すとき（例：4ページ目から）は、上の「ここから」〜「ここまで」の『## 1ページ目：扉：地積更正は要る？』をそのページの見出しに、「Draw page 1 of 15」をそのページの番号に替えて貼る。

見出し画像は、次の1行を送る（大きさはプロンプトのとおり）。
「同じファイルの『## 見出し画像（note用 1280×670）』の見出しの下のプロンプトで、同じやり方で1枚作ってください。最初の1行を書いてから作ってください。」（Instagram用は見出しを『## 見出し画像（Instagram用 1080×1440）』に替える）

ページの見出し一覧（コピー用。図を添付するページに印）：

- ## 1ページ目：扉：地積更正は要る？
- ## 2ページ目：図で見る：本件土地と既知点　← 図を添付：PM-08_mondai.png
- ## 3ページ目：つまずき：誤差の限度の列
- ## 4ページ目：全体像：4つの点から地積更正の要否まで　← 図を添付：PM-08_gaiyou.png
- ## 5ページ目：①：点C（放射）　← 図を添付：PM-08_houshaku.png
- ## 6ページ目：②：2本の線の向き　← 図を添付：PM-08_kouten_d.png
- ## 7ページ目：②：点Dの座標
- ## 8ページ目：③：点E・点F　← 図を添付：PM-08_ef.png
- ## 9ページ目：座標法の全体像　← 図を添付：PM-08_zahyou_zentai.png
- ## 10ページ目：座標法：（イ）の地積　← 図を添付：PM-08_zahyou_i.png
- ## 11ページ目：座標法：（ロ）の地積　← 図を添付：PM-08_zahyou_ro.png
- ## 12ページ目：⑤⑥：地積更正の要否
- ## 13ページ目：登記の目的
- ## 14ページ目：答えの図　← 図を添付：PM-08_kotae.png
- ## 15ページ目：まとめ：この問題のポイント

別解の版（同じファイルの後ろ。本解答の同じ番号のページと差し替えて使う。最初の1行は本解答と同じ「Draw page ○ of …」）：

- ## 別解 7ページ目：別解①：交点をたすき掛けの比で　← 図を添付：PM-08_kouten_d.png
- ## 別解 8ページ目：別解②：長さ1の矢印でE・F　← 図を添付：PM-08_ef.png
- ## 別解 9ページ目：別解③：E・Fの座標
- ## 別解 10ページ目：別解：（イ）を対角線で出す　← 図を添付：PM-08_diag_AEFD.png
- ## 別解 11ページ目：別解：（ロ）を対角線で出す　← 図を添付：PM-08_diag_EBCF.png

電卓版（同じファイルの後ろ。単独で読む版。全9ページで、1ページ目から順に作る。図のあるページは図のPNGを添付する）：

- ## 電卓版 1ページ目：扉：電卓で点と地積を出す
- ## 電卓版 2ページ目：電卓①：記憶の使い道
- ## 電卓版 3ページ目：電卓②：点C（放射）　← 図を添付：PM-08_dk_c.png
- ## 電卓版 4ページ目：電卓③：K1・K2・S と a・b　← 図を添付：PM-08_dk_ab.png
- ## 電卓版 5ページ目：電卓④：点D　← 図を添付：PM-08_dk_d.png
- ## 電卓版 6ページ目：電卓⑤：A・B を入れ直して E　← 図を添付：PM-08_dk_e.png
- ## 電卓版 7ページ目：電卓⑥：点F　← 図を添付：PM-08_dk_f.png
- ## 電卓版 8ページ目：電卓⑦：（イ）（ロ）の地積　← 図を添付：PM-08_dk_chiseki.png
- ## 電卓版 9ページ目：まとめ：電卓で出す順