# ChatGPTに貼る指示文（GitHubから直接読み込ませる形・毎日ドリル 第25日（夜） 学習まんが）

使い方：GitHubと接続したChatGPTに、キャラクターシート_トリ先生_01〜03 と キャラクターシート_I-01〜03 の6枚を添付し、「ここから」〜「ここまで」を貼る。1回の返事で1ページだけ作らせ、2ページ目からは同じチャットで下の1行を送る（全15ページ＋見出し画像2枚）。
ChatGPTがリポジトリを読めなかったときは、`daily-drill/manga/pm/day025-pm-manga_prompts.md` の該当ページのコードブロックの中身を、そのまま全文貼る（6枚の添付と一言はそのまま）。

**図のあるページ**（下の一覧）は、そのページの図のPNGを、上のURLから保存して一緒に添付する（ChatGPTに図を描かせない。添付した図をそのまま置かせる）。生成された画像で図が崩れていたら、手元で `python3 tools/gakushu_manga/paste_fig.py <生成した画像> daily-drill/manga/pm/day025-pm-manga_prompts.md <ページ番号>` を実行すると、正確な図が枠に貼り直される。

- 2ページ目：PM-25_genzu.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-25_genzu.png
- 4ページ目：PM-25_menseki.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-25_menseki.png
- 11ページ目：PM-25_hyou_mae.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-25_hyou_mae.png
- 12ページ目：PM-25_hyou_ato.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-25_hyou_ato.png
- 13ページ目：PM-25_hyou_own.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-25_hyou_own.png
- 14ページ目：PM-25_kansei.png　https://raw.githubusercontent.com/ThREE100/chosashi-app/main/daily-drill/manga/pm/fig/PM-25_kansei.png

---ここから---

接続しているGitHubのリポジトリ ThREE100/chosashi-app（ブランチ main）から、次のファイルを読んでください。
https://github.com/ThREE100/chosashi-app/blob/main/daily-drill/manga/pm/day025-pm-manga_prompts.md

このファイルの見出し「## 1ページ目：扉：会社の倉庫の合体」の下にある ``` で囲まれたプロンプトを、1文字も変えずに（要約・翻訳・言い換えをせずに）使って、画像を1枚作ってください。コードブロックの外の説明文と、ほかの見出しのプロンプトは使いません。

- 添付した6枚のうち、鳥の3枚（キャラクターシート_トリ先生_01〜03）が先生、女性の3枚（キャラクターシート_I-01〜03）が生徒です。
- 名前・役割名は画像のどこにも書かないでください。話し手は、絵と吹き出しのしっぽで見分けます。
- 大きさは 1024×1536（縦長）。作るのはこの1ページだけです。
- プロンプトに「FIGURE SLOT」があるページでは、添付した図の画像を、指定の枠にそのまま置いてください。図を描き直したり、線・文字・数字を変えたりしないでください。
- 作る前に、読み込んだプロンプトの最初の1行（「Draw page 1 of 15 …」で始まる行）をそのまま返事に書いて、正しいプロンプトを読めたことを示してから画像を作ってください。読めなかったときは、画像を作らずに「読めなかった」と答えてください。

---ここまで---

2ページ目以降は、同じチャットで次の1行だけを送る（○に数字）。図のあるページは、その図のPNGを添付してから送る。
「同じファイルの『## ○ページ目：…』の見出しの下のプロンプトで、同じやり方で次の1枚を作ってください。最初の1行を書いてから作ってください。」

途中のページから作り直すとき（例：4ページ目から）は、上の「ここから」〜「ここまで」の『## 1ページ目：扉：会社の倉庫の合体』をそのページの見出しに、「Draw page 1 of 15」をそのページの番号に替えて貼る。

見出し画像は、次の1行を送る（大きさはプロンプトのとおり）。
「同じファイルの『## 見出し画像（note用 1280×670）』の見出しの下のプロンプトで、同じやり方で1枚作ってください。最初の1行を書いてから作ってください。」（Instagram用は見出しを『## 見出し画像（Instagram用 1080×1440）』に替える）

ページの見出し一覧（コピー用。図を添付するページに印）：

- ## 1ページ目：扉：会社の倉庫の合体
- ## 2ページ目：図で見る：問題の土地・建物　← 図を添付：PM-25_genzu.png
- ## 3ページ目：つまずき：併せて申請する登記
- ## 4ページ目：床面積：合体後　← 図を添付：PM-25_menseki.png
- ## 5ページ目：電卓で床面積
- ## 6ページ目：登記の目的
- ## 7ページ目：添付情報
- ## 8ページ目：添付情報の仕分け
- ## 9ページ目：申請人（住所・商号・代表者）
- ## 10ページ目：書き写す欄
- ## 11ページ目：建物の表示：合体前の行　← 図を添付：PM-25_hyou_mae.png
- ## 12ページ目：建物の表示：合体後の行　← 図を添付：PM-25_hyou_ato.png
- ## 13ページ目：所有権登記の表示　← 図を添付：PM-25_hyou_own.png
- ## 14ページ目：答えの完成形　← 図を添付：PM-25_kansei.png
- ## 15ページ目：まとめ：この問題のポイント