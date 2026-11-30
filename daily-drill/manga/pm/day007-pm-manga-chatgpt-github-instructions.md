# ChatGPTに貼る指示文（GitHubから直接読み込ませる形・毎日ドリル 第7日（夜） 学習まんが）

使い方：GitHubと接続したChatGPTに、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付し、「ここから」〜「ここまで」を貼る。1回の返事で1ページだけ作らせ、2ページ目からは同じチャットで下の1行を送る（全15ページ＋見出し画像2枚）。
ChatGPTがリポジトリを読めなかったときは、`daily-drill/manga/pm/day007-pm-manga_prompts.md` の該当ページのコードブロックの中身を、そのまま全文貼る（6枚の添付と一言はそのまま）。

**図のあるページ**（下の一覧）は、そのページの図のPNGを、上のURLから保存して一緒に添付する（ChatGPTに図を描かせない。添付した図をそのまま置かせる）。生成された画像で図が崩れていたら、手元で `python3 tools/gakushu_manga/paste_fig.py <生成した画像> daily-drill/manga/pm/day007-pm-manga_prompts.md <ページ番号>` を実行すると、正確な図が枠に貼り直される。

- 2ページ目：PM-07_mondai.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_mondai.png
- 4ページ目：PM-07_gaiyou.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_gaiyou.png
- 5ページ目：PM-07_e.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_e.png
- 6ページ目：PM-07_abe.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_abe.png
- 8ページ目：PM-07_ebf.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_ebf.png
- 10ページ目：PM-07_zahyou_zentai.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_zahyou_zentai.png
- 11ページ目：PM-07_zahyou_ike.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_zahyou_ike.png
- 12ページ目：PM-07_zahyou_mae.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_zahyou_mae.png
- 14ページ目：PM-07_kotae.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-07_kotae.png

---ここから---

接続しているGitHubのリポジトリ ThREE100/chosashi-app（ブランチ main）から、次のファイルを読んでください。
https://github.com/ThREE100/chosashi-app/blob/main/daily-drill/manga/pm/day007-pm-manga_prompts.md

このファイルの見出し「## 1ページ目：扉：面積で分筆線を決める」の下にある ``` で囲まれたプロンプトを、1文字も変えずに（要約・翻訳・言い換えをせずに）使って、画像を1枚作ってください。コードブロックの外の説明文と、ほかの見出しのプロンプトは使いません。

- 添付した6枚のうち、鳥の3枚（キャラクターシート_トリ先生_01〜03）が先生、女性の3枚（キャラクターシート_I-01〜03）が生徒です。
- 名前・役割名は画像のどこにも書かないでください。話し手は、絵と吹き出しのしっぽで見分けます。
- 大きさは 1024×1536（縦長）。作るのはこの1ページだけです。
- プロンプトに「FIGURE SLOT」があるページでは、添付した図の画像を、指定の枠にそのまま置いてください。図を描き直したり、線・文字・数字を変えたりしないでください。
- 作る前に、読み込んだプロンプトの最初の1行（「Draw page 1 of 15 …」で始まる行）をそのまま返事に書いて、正しいプロンプトを読めたことを示してから画像を作ってください。読めなかったときは、画像を作らずに「読めなかった」と答えてください。

---ここまで---

2ページ目以降は、同じチャットで次の1行だけを送る（○に数字）。図のあるページは、その図のPNGを添付してから送る。
「同じファイルの『## ○ページ目：…』の見出しの下のプロンプトで、同じやり方で次の1枚を作ってください。最初の1行を書いてから作ってください。」

途中のページから作り直すとき（例：4ページ目から）は、上の「ここから」〜「ここまで」の『## 1ページ目：扉：面積で分筆線を決める』をそのページの見出しに、「Draw page 1 of 15」をそのページの番号に替えて貼る。

見出し画像は、次の1行を送る（大きさはプロンプトのとおり）。
「同じファイルの『## 見出し画像（note用 1280×670）』の見出しの下のプロンプトで、同じやり方で1枚作ってください。最初の1行を書いてから作ってください。」（Instagram用は見出しを『## 見出し画像（Instagram用 1080×1440）』に替える）

ページの見出し一覧（コピー用。図を添付するページに印）：

- ## 1ページ目：扉：面積で分筆線を決める
- ## 2ページ目：図で見る：本件土地と分筆線　← 図を添付：PM-07_mondai.png
- ## 3ページ目：つまずき：辺の上の点の出し方
- ## 4ページ目：全体像：Eを決めて、残りの面積でFを決める　← 図を添付：PM-07_gaiyou.png
- ## 5ページ目：①：点E　← 図を添付：PM-07_e.png
- ## 6ページ目：②：三角形ABEの面積　← 図を添付：PM-07_abe.png
- ## 7ページ目：③：残りの三角形EBF
- ## 8ページ目：④：Bでの角　← 図を添付：PM-07_ebf.png
- ## 9ページ目：④：BFの長さと点F
- ## 10ページ目：座標法の全体像　← 図を添付：PM-07_zahyou_zentai.png
- ## 11ページ目：座標法：（イ）の地積　← 図を添付：PM-07_zahyou_ike.png
- ## 12ページ目：座標法：分筆前の地積　← 図を添付：PM-07_zahyou_mae.png
- ## 13ページ目：⑥：（ロ）の地積とEFの長さ
- ## 14ページ目：答えの図　← 図を添付：PM-07_kotae.png
- ## 15ページ目：まとめ：この問題のポイント

別解の版（同じファイルの後ろ。本解答の同じ番号のページと差し替えて使う。最初の1行は本解答と同じ「Draw page ○ of …」）：

- ## 別解 6ページ目：別解①：対角線で四角形の面積　← 図を添付：PM-07_taikaku.png
- ## 別解 7ページ目：別解②：Fを t で表す
- ## 別解 8ページ目：別解③：t と点F
- ## 別解 9ページ目：別解④：たすき掛けで検算

電卓版（同じファイルの後ろ。単独で読む版。全9ページで、1ページ目から順に作る。図のあるページは図のPNGを添付する）：

- ## 電卓版 1ページ目：扉：電卓で点Fを出す
- ## 電卓版 2ページ目：電卓①：点を記憶する　← 図を添付：PM-07_dk_kioku.png
- ## 電卓版 3ページ目：電卓②：点E　← 図を添付：PM-07_dk_e.png
- ## 電卓版 4ページ目：電卓③：三角形ABE　← 図を添付：PM-07_dk_abe.png
- ## 電卓版 5ページ目：電卓④：残りの面積　← 図を添付：PM-07_dk_ebf.png
- ## 電卓版 6ページ目：電卓⑤：BF　← 図を添付：PM-07_dk_bf.png
- ## 電卓版 7ページ目：電卓⑥：点F　← 図を添付：PM-07_dk_f.png
- ## 電卓版 8ページ目：電卓⑦：検算とEFの長さ　← 図を添付：PM-07_dk_ef.png
- ## 電卓版 9ページ目：まとめ：電卓で出す順