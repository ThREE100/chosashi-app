# note-articles-Kijyutsu

土地家屋調査士試験の**記述式**解説をnote記事にするための素材置き場です。択一式の `note-articles/` とは別体系にしています。

第21問（土地）と第22問（建物）で記事のスタイルが異なります。

- **第21問（土地）**：講師が語りかける解説プロース形式。計算は「式（点名）・電卓操作・表示」の3点セットで厳密に示す
- **第22問（建物）**：キャラクター「トリ先生」と「藍子」の会話形式（学習コミック風note記事）。計算は要所だけを対話の中で示す軽めのスタイル
- **第21問（土地）の会話形式（2026-09-29、R7/Q21から）**：第22問と同じキャラクター・体裁で、計算は土地の3点セット（式・電卓操作・表示）を会話の間に置いて省略しない。執筆は `prompt_note-kijutsu_tochi_kaiwa_kyoutsu.md`、別チャットへの依頼文は `irai-bun_tochi_shinki-nendo.md`。解説図は解答ごとに1枚、`prompt_kaisetsuzu-gazou_kihon-form_tochi.md` から作る

保存先の階層構造、`qa-checklist-kijutsu.md` によるダブルチェック、`main` へのコミットという運用は両方共通です。

**全年度の照らし直し（2026-10-02）**：会話形式の全36記事（第21問・第22問の H20〜R7）を、その時点の最新の執筆プロンプト・チェックリストに照らして更新した。どの年度も、記事の画像挿入マーカー（note見出し画像を除く）と `zu/` のPNGが記事の順に1対1で対応し、照合スクリプトがそれを確かめる。下のフォルダ構成の各年度の「解説図○枚」などの枚数はこの照らし直しの前の記述のことがあるので、今の枚数（マーカー＝PNGの数）はこちらを正とする。
- 第21問：H20 31、H21 31、H22 30、H23 29、H24 21、H25 25、H26 22、H27 15、H28 15、H29 24、H30 15、R1 17、R2 30、R3 33、R4 41、R5 26、R6 34、R7 28、R8 39
- 第22問：H20 37、H21 24、H22 28、H23 26、H24 21、H25 27、H26 19、H27 12、H28 12、H29 20、H30 12、R1 11、R2 25、R3 33、R4 26、R5 32、R6 31、R7 27、R8 27（R8は2026-10-18に自力で解いて作成し、2026-10-20にアガルートの解答例〈答案用紙の再現つき〉と照合。2026-10-21に建物図面を説明図と記入の完成形の2枚に分けた）（2026-10-08の照らし直しで、R7は解説図4枚・添削3枚〈2026-10-26にさらに解説図9枚〉、H29は解説図7枚・添削2枚を足した。2026-10-16にH25は解説図3枚・添削3枚を足した）

## フォルダ構成

```
note-articles-Kijyutsu/
├── README.md                                          このファイル
├── prompt_note-kijutsu_tochi_kyoutsu.md                共通：土地(第21問)の記述式 note記事執筆プロンプト（プロース形式）
├── prompt_note-kijutsu_tochi_kaiwa_kyoutsu.md          共通：土地(第21問)の記述式 note記事執筆プロンプト（会話形式・各年度共通）
├── prompt_note-kijutsu_tatemono_kyoutsu.md             共通：建物(第22問)の記述式 note記事執筆プロンプト（会話形式）
├── prompt_toukishinseisho-gazou_kihon-form.md          共通：登記申請書 画像作成プロンプト（土地・基本フォーム）
├── prompt_toukishinseisho-gazou_kihon-form_tatemono.md 共通：登記申請書 画像作成プロンプト（建物・基本フォーム）
├── prompt_kaisetsuzu-gazou_kihon-form_tatemono.md       共通：建物の解説用インフォグラフィック 画像作成プロンプト（基本フォーム）
├── prompt_kaisetsuzu-gazou_kihon-form_tochi.md          共通：土地の解説用インフォグラフィック 作図プロンプト（基本フォーム。座標から作図、解答ごとに1枚、文字の重なり検査つき）
├── qa-checklist-kijutsu.md                             共通：記事作成後のダブルチェック指示書（土地・建物共通＋固有、PDCAの改善記録つき）
├── irai-bun_tatemono_shinki-nendo.md                  共通：新しい年度の第22問（建物）記事を別チャットで作らせるときに貼る依頼文（年度の1行だけ書き換えて使う）
├── irai-bun_tochi_shinki-nendo.md                     共通：新しい年度の第21問（土地）会話形式記事を別チャットで作らせるときに貼る依頼文（年度の1行だけ書き換えて使う）
├── tools/
│   ├── calc_helpers.py                                 F-789SGの計算を再現し、記事の表示値を生成・照合するヘルパー
│   ├── zu_helpers.py                                   土地の解説図の作図ヘルパー（座標どおりの作図、境界標の記号〈コンクリート杭・金属標・石杭・鉄鋲・基準点〉、辺長・点名・座標の吹き出しの自動配置、寸法線〈dim_line〉、重なりの自動検査）
│   ├── keysim_note_article.py                          会話形式の記事の電卓操作のキー列をそのまま実行し、「表示：」と一致するかを確かめる（変数の記憶・使い回しも再現）
│   ├── lint_note_article.py                            note表記ルールの機械チェックと「表示：」行の一覧
│   ├── zu_cards.py                                     固定配置の整理図（比較カード・表・時系列）の共通部品 Cards（文字の重なり・はみ出しの自動検査つき。R3/Q22で共通化）
│   ├── audit_traps.py                                  会話形式の記事で、藍子の誤答・質問の近くに画像挿入マーカーがない箇所を洗い出す（品質チェック6-2の機械化）
│   └── setup_env.sh                                    新しいコンテナの環境準備（日本語フォント・matplotlib・pymupdf・playwright・PILの影響・Chromiumの chrome-linux のリンク）を1本で整える（2026-10-26）
├── H20/
│   ├── Q21/
│   │   ├── note_H20_dai21mon_tochi_kaiwa_kaisetsu.md    note記事本文（会話形式。アガルート解答例〈日付を平成30年などに置き換えた改題版〉と照合済み。結合トラバースのコンパスの法則によるT101・調整後のT101から後視を取り直すB点・4：5の内分点E・BCへの垂線の足F・相続人の確定〈放棄・欠格・再代襲なし・半血〉と買主の代位による土地分筆登記）
│   │   ├── prompt_H20_dai21mon_kaiwa_kaisetsuzu.md      解説図27枚（全体の時系列・注の仕分け・全体図・結合トラバースと閉合誤差・補正量の向き・コンパスの法則の配分・B点・E点・F点・面積・精度区分・公差・分筆を申請できる人・相続人の順位・代襲相続・半血の二郎・相続関係図・代位の関係図・代位原因の日付・添付書類・登録免許税・分筆前後の地番・土地の表示の3行・辺長の端数・書くもの書かないもの・地積測量図〈答案用紙の枠の中に実寸〉・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H20_dai21mon_toukishinseisho_gazou.md 登記申請書画像プロンプト（完成形。土地分筆登記の代位の申請。答案用紙どおり登録免許税は大きな枠の中）
│   │   ├── prompt_H20_dai21mon_toukishinseisho_machigai.md  登記申請書の大きな枠（被代位者の相続人）の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H20_dai21mon_miidashi_gazou.md         note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H20_dai21mon_kaiwa.py                 記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図27枚のPNGと作図スクリプト draw_H20_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削（縦長）・問1問2の欄のPNG・HTMLと生成スクリプト make_H20_dai21mon_shinseisho_gazou.py。`touan_youshi/` に答案用紙の原本（PDFとp1・p2のPNG。照合スクリプトが列の境・行の高さ・問4の枠を測って比べる）
│   └── Q22/
│       ├── note_H20_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例と照合済み。2階から始まる居宅部分と共同住宅部分に区分する建物区分登記、同じ専有部分の中の壁、土地の共有持分の敷地権8分の3、同一の抵当権の抹消）
│       ├── prompt_H20_dai22mon_kaisetsuzu.md                  解説図34枚（わなごとの図。区分か分割か・注の仕分け・床面積の検算・PS・時系列・敷地の辺長確認・所在・建物図面・各階平面図は答案用紙の実寸・壁心から内法・PSの欠け・求積図・申請書の各欄・敷地権・問3・本番で解く順番）作成プロンプト（記事のマーカーは37か所）
│       ├── prompt_H20_dai22mon_toukishinseisho_gazou.md       登記申請書（その1・その2を縦に積む）と問3の欄の画像プロンプト
│       ├── prompt_H20_dai22mon_toukishinseisho_machigai.md    「敷地権の表示」の敷地権の割合の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│       ├── prompt_H20_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H20_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・地積の検算・解答例との一致・体裁の照合スクリプト
│       └── zu/                                                解説図34枚のPNGと作図スクリプト draw_H20_dai22mon_kaisetsuzu.py、登記申請書の完成形（縦長1200px）・問3の欄・添削画像（縦3コマ）のPNG・HTMLと生成スクリプト make_H20_dai22mon_shinseisho_gazou.py。`touan_youshi/` に試験の答案用紙の原本（PDFとPNG3枚）
├── H21/
│   ├── Q21/
│   │   ├── note_H21_dai21mon_tochi_kaiwa_kaisetsu.md    note記事本文（会話形式。アガルート解答例と照合済み。幅員2.50mのH点・比例で出すI点・交換後の乙土地の面積と延長線の交点の相似で出すJ点とL点・（ロ）（ハ）の面積・地目変更（②③）と3筆の分筆・抵当権消滅承諾証明情報・地積測量図）
│   │   ├── prompt_H21_dai21mon_kaiwa_kaisetsuzu.md      解説図26枚（時系列・全体図・注の仕分け・精度区分・筆界点の裏付け・H点・I点・J点・L点・問2・問3と等積・J点の別解・地目変更が先・②③・相続を証する情報・公差・離れた3筆・区画と地番・原因の欄・抵当権・登録免許税・登記の順番・（イ）の符号・地積測量図・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H21_dai21mon_toukishinseisho_gazou.md 答案用紙（その1）の完成形の画像プロンプト（問1〜問4。問4は登記の順番・目的・原因及び日付・添付情報の表）
│   │   ├── prompt_H21_dai21mon_toukishinseisho_machigai.md  問4の表の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H21_dai21mon_miidashi_gazou.md         note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H21_dai21mon_kaiwa.py                 記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図26枚のPNGと作図スクリプト draw_H21_dai21mon_kaisetsuzu.py、答案用紙の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H21_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H21_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例と照合済み〈構造は、30％未満の玄関の小屋根を表示しない「木造かわらぶき3階建」で解答例と一致〉。新築の建物表題登記、天井の最高部2.00のロフトを3階に数える、41.405の切り捨て、吹抜・ベランダの不算入、道路後退線ではなく筆界から3.10、所有権証明書の具体例3つ）
│       ├── prompt_H21_dai22mon_kaisetsuzu.md                  解説図20枚（時系列・注の仕分け・通し柱・敷地の辺長確認図・道路後退線・所在の確認・建物図面に書くもの・建物図面〈答案用紙の実寸〉・ロフトの断面の誤り比較・1階/2階/3階の求積図と2階の入れる入れない・屋根の割合・添付書類・登録免許税・書く欄と空ける欄・所有権証明書・各階平面図〈答案用紙の実寸〉・解く順番）作成プロンプト
│       ├── prompt_H21_dai22mon_toukishinseisho_gazou.md       答案用紙の画像プロンプト（問1の登記申請書〈代理人欄・職印の枠あり、登録免許税の欄なし〉と問2の完成形）
│       ├── prompt_H21_dai22mon_toukishinseisho_machigai.md    建物の表示の記入行1の欄ごとの添削（構造の欄：30％未満の屋根は表示しない／床面積の欄：切り捨てと押入の算入）の誤答→添削→正解の画像プロンプト（2枚、各3コマを縦に積んだ縦長）
│       ├── prompt_H21_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H21_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・所在・解答例との一致・体裁の照合スクリプト
│       └── touan_youshi/・zu/                                 試験の答案用紙の原本（touan_youshi/）、解説図20枚のPNGと作図スクリプト draw_H21_dai22mon_kaisetsuzu.py、登記申請書の完成形・問2・添削2枚のPNG・HTMLと生成スクリプト make_H21_dai22mon_shinseisho_gazou.py
├── H22/
│   ├── Q21/
│   │   ├── note_H22_dai21mon_tochi_kaiwa_kaisetsu.md    note記事本文（会話形式。アガルート解答例と照合済み。東の道路境界は道路管理図の線ではなく地積測量図の線・放射3点・任意座標のメモを2点で確かめて平行移動・直線上の点K・伏せてある地積を分筆時の地積測量図から・遺産分割で取得した相続人〈成年後見人つき〉による土地分筆登記）
│   │   ├── prompt_H22_dai21mon_kaiwa_kaisetsuzu.md      解説図26枚（全体の時系列・注の仕分け・全体図・帯の地目・問1の整理・求める点の仕分け・G/L/F/J点の放射・座標変換の確かめ・C点・D点・K点・(B)(C)の面積・伏せてある6番2の地積・誤差の限度・道路管理図の線との比較・新しい地番6番4・分筆後の地番・取得した相続人・成年後見人・土地の表示の行ごとの書き方・H/Jは筆界点でない・地積測量図・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H22_dai21mon_toukishinseisho_gazou.md 登記申請書画像プロンプト（完成形。土地分筆登記。項目の順序は平成22年度の答案用紙どおり）
│   │   ├── prompt_H22_dai21mon_toukishinseisho_machigai.md  申請人の枠と土地の表示の記入行1〜3の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H22_dai21mon_miidashi_gazou.md         note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H22_dai21mon_kaiwa.py                 記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図26枚のPNGと作図スクリプト draw_H22_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H22_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H22_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例と照合済み。障壁を残せば区分建物〈表題部変更の一括申請・不動産登記法第52条第4項の代位〉、除けば合体〈所有権の保存の登記を併せて申請・課税価格・存続登記〉）
│       ├── prompt_H22_dai22mon_kaisetsuzu.md                  解説図20枚（問1の考え方の流れ・問1と問2の比較図・問1の添付情報・敷地辺長図・東北東の距離の検算・所在の確認・建物図面・1階の誤り比較図・1階求積図・合体前の検算・2階求積図・各階平面図の完成形・甲区の行き先・原因の欄番号・A銀行の消滅の承諾・存続登記の範囲・印鑑証明書・添付情報と根拠・課税価格の組み立て・本番で解く順番。記事の挿入順）作成プロンプト
│       ├── prompt_H22_dai22mon_toukishinseisho_gazou.md       答案用紙の画像プロンプト（問1の欄と問2(1)の登記申請書〈（その1）の下に（その2）を積んだ縦長〉の完成形）
│       ├── prompt_H22_dai22mon_toukishinseisho_machigai.md    代位原因・登記の目的・申請人・合体前の構造・存続登記の表・課税価格の6つの欄の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│       ├── prompt_H22_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H22_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・解答例との一致・体裁の照合スクリプト
│       └── zu/                                                解説図20枚のPNGと作図スクリプト draw_H22_dai22mon_kaisetsuzu.py（答案用紙と同じ向きに回した敷地、建物図面・各階平面図は答案用紙（その3）の1枚の枠に実際の大きさ）、問1の完成形・登記申請書の完成形・添削6枚のPNG・HTMLと生成スクリプト make_H22_dai22mon_shinseisho_gazou.py
├── H23/
│   ├── Q21/
│   │   ├── note_H23_dai21mon_tochi_kaiwa_kaisetsu.md    note記事本文（会話形式。アガルート解答例〈日付と問題文の注5を書き換えた改題版〉と照合済み。放射3点・51番3の三斜から出すC点・真南の線との交点から測るH点・時効取得の要件事実・境内地の土地表題登記・1/500の土地所在図と1/250の地積測量図）
│   │   ├── prompt_H23_dai21mon_kaiwa_kaisetsuzu.md      解説図25枚（全体図・A点/M点/K点の放射・C点の面積の比・C点の比較（ブロック塀の10.05m）・C点の別解・H点・第162条第1項と第2項・時効取得の要件・地積の更正ではなく土地表題登記・地目は境内地・面積と地目・登記原因は不詳・申請書の考え方・縮尺の決まり・土地所在図と地積測量図・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H23_dai21mon_toukishinseisho_gazou.md 登記申請書画像プロンプト（完成形。土地表題登記。答案用紙どおり登録免許税の欄なし）
│   │   ├── prompt_H23_dai21mon_toukishinseisho_machigai.md  登記申請書「添付書類」欄と土地の表示の記入行1の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H23_dai21mon_miidashi_gazou.md         note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H23_dai21mon_kaiwa.py                 記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図25枚のPNGと作図スクリプト draw_H23_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H23_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H23_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例〈日付を平成30年に置き換えた改題版〉と照合済み。主である建物の増築と区分建物である附属建物〈車庫〉の新築、敷地権）
│       ├── prompt_H23_dai22mon_kaisetsuzu.md                  解説図22枚（判定の流れ・一棟の車庫と所有者・時系列メモと申請の期限・注の仕分け・敷地の辺長確認図・東の距離7.0→4.5・筆の中に収まるかの確認・建物図面・主である建物の求積図・区分建物は壁の内側線・シャッターの側は引かない・壁心と内法・所在の載る欄・変更後の行の書き方・敷地権の割合・敷地権の条文の流れ・縦割りの屋根の種類・添付書類の要否・登録免許税・各階平面図の完成形・附属建物の判定・解く順番）作成プロンプト
│       ├── prompt_H23_dai22mon_toukishinseisho_gazou.md       答案用紙の画像プロンプト（第1欄の登記申請書と第2欄〈問3の記述〉の完成形）
│       ├── prompt_H23_dai22mon_toukishinseisho_machigai.md    符号1の行（一棟の建物・内法・敷地権）と所在の欄の誤答→添削→正解の画像プロンプト（2枚。3コマを縦に積んだ縦長）
│       ├── prompt_H23_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H23_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・所在・体裁の照合スクリプト
│       └── zu/                                                解説図22枚のPNGと作図スクリプト draw_H23_dai22mon_kaisetsuzu.py、登記申請書の完成形・第2欄・添削2枚のPNG・HTMLと生成スクリプト make_H23_dai22mon_shinseisho_gazou.py
├── H24/
│   ├── Q21/
│   │   ├── note_H24_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例〈日付を平成30年に置き換えた改題版〉と照合済み。延長線上のK点・面積比1.087倍を三角形の比例で満たすL点・交換のための分筆→移転→合筆・合筆の申請書・地積更正では筆界は動かない）
│   │   ├── prompt_H24_dai21mon_kaiwa_kaisetsuzu.md       解説図17枚（時系列・全体図・登記の順序・注の仕分け・K点・イの面積・L点・L点の別解・基準点の選び方・地積測量図・合筆の制限・5番2の地積の時点・登録免許税・申請人と添付書類・合筆の地積・問4の整理図・本番で解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H24_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。土地合筆登記。項目の順序は平成24年度の答案用紙どおり）
│   │   ├── prompt_H24_dai21mon_toukishinseisho_machigai.md  土地の表示の1行目・2行目の原因・3行目の地積の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H24_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H24_dai21mon_kaiwa.py                  記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト（解答例46項目）
│   │   └── zu/                                          解説図17枚のPNGと作図スクリプト draw_H24_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H24_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H24_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例〈日付を平成30年に置き換えた改題版〉と照合済み。代位による区分建物表題登記・縦割りの内法・分有なら敷地権なし）
│       ├── prompt_H24_dai22mon_kaisetsuzu.md                  解説図14枚（全体像と代位の関係・敷地辺長図・建物の位置と所在の確認・建物図面・1階の誤り比較図・1階求積図・床面積の端数・2階求積図・各階平面図の完成形・一棟の建物の求積図・縦割りと階層的な区分・敷地権の比較図・敷地権の要件の当てはめ表・本番で解く順番）作成プロンプト
│       ├── prompt_H24_dai22mon_toukishinseisho_gazou.md       登記申請書（第1欄。敷地権の目的である土地の表示に斜線が印刷済み）と第2欄の画像プロンプト
│       ├── prompt_H24_dai22mon_toukishinseisho_machigai.md    代位原因・添付書類・一棟の建物の表示の所在と床面積・区分した建物の表示の構造の誤答→添削→正解の画像プロンプト5枚分（3コマを縦に積んだ縦長）
│       ├── prompt_H24_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H24_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・所在の確認・解答例との一致・体裁の照合スクリプト
│       └── zu/                                                解説図14枚のPNGと作図スクリプト draw_H24_dai22mon_kaisetsuzu.py（fit(..., pad_aspect=True)）、登記申請書の完成形（縦長1200px）・第2欄の完成形・添削画像5枚（縦3コマ）のPNG・HTMLと生成スクリプト make_H24_dai22mon_shinseisho_gazou.py
├── H25/
│   ├── Q21/
│   │   ├── note_H25_dai21mon_tochi_kaiwa_kaisetsu.md    note記事本文（会話形式。アガルート解答例〈日付を平成30年に置き換えた版〉と照合済み。B点の放射・F点の正弦定理・一部地目変更・分筆）
│   │   ├── prompt_H25_dai21mon_kaiwa_kaisetsuzu.md      解説図21枚（全体図・注の仕分け・C点の延長〈Yに足すだけの誤り〉・B点の放射・F点の正弦定理・真数表の別解・C点とE点の裏付け・一筆に地目は一つ・わずかな差異ではない・申請人・時系列と期限・（ロ）の面積・（イ）の面積と端数・地積更正の参考判定・分筆後の区画と地番・登記記録の行き先〈①③〉・登録免許税・抵当権と承諾・地積測量図の記録事項・地積測量図・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H25_dai21mon_toukishinseisho_gazou.md 登記申請書画像プロンプト（完成形。土地一部地目変更・分筆登記）
│   │   ├── prompt_H25_dai21mon_toukishinseisho_machigai.md  登記申請書「申請人」欄と土地の表示（イ）（ロ）の行の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H25_dai21mon_miidashi_gazou.md         note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H25_dai21mon_kaiwa.py                 記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図21枚のPNGと作図スクリプト draw_H25_dai21mon_kaisetsuzu.py、第1欄・第2欄の完成形、登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H25_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H25_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例〈日付を平成30年に置き換えた版〉と照合済み）
│       ├── prompt_H25_dai22mon_kaisetsuzu.md                  解説図20枚（時系列と3つの建物の行き先・注の仕分け・解体移転とえい行移転の誤り比較・主である建物の滅失と附属建物の誤り比較・敷地辺長図・建物の位置の計算の手順・所在の誤り比較図・建物図面・鉄骨柱の誤り比較・1階求積図・2階の誤り比較・2階求積図・各階平面図・附属建物の増改築・分筆と所在の変更・形成的登記と報告的登記・本番で解く順番。2026-10-05に本文に対して足りなかった7枚を追加）
│       ├── zu/                                                  解説図20枚のPNGと作図スクリプト draw_H25_dai22mon_kaisetsuzu.py、第1欄〜第3欄の完成形・添削4枚（所在・床面積・原因・申請人）のPNG・HTMLと make_H25_dai22mon_shinseisho_gazou.py（画像挿入マーカー21か所とPNG21枚が記事の順に対応）
│       ├── prompt_H25_dai22mon_toukishinseisho_gazou.md       答案用紙の画像プロンプト（完成形3枚。第1欄・第2欄の登記申請書、第3欄の説明）
│       ├── prompt_H25_dai22mon_toukishinseisho_machigai.md    第1欄・第2欄の誤答→添削→正解の画像プロンプト（欄ごとに4枚：所在・取り壊した主である建物の床面積・原因の欄番号・申請人）
│       ├── prompt_H25_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       └── verify_H25_dai22mon.py                             記事・付属プロンプトの数値・求積・所在の判定・体裁の照合スクリプト
├── H26/
│   ├── Q21/
│   │   ├── note_H26_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例〈日付を平成30年に置き換えた改題版〉と照合済み。放射3点・直線上の点・地役権のある承役地の分合筆・100番5の甲区と乙区）
│   │   ├── prompt_H26_dai21mon_kaiwa_kaisetsuzu.md       解説図18枚（甲区の持分の追いかけ・全体図・P点・D点・E点の放射・V点・W点・公差の判断〈地積〉・距離の公差・（イ）（ロ）の面積・100番5の三斜と254㎡・合筆の制限・相続の時系列・登録免許税・分合筆の前後・甲区と乙区の整理図・地積測量図・本番で解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H26_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。土地分合筆登記。答案用紙どおり「添付情報（略）」・登録免許税が代理人の下・最下欄に地役権設定の範囲）
│   │   ├── prompt_H26_dai21mon_toukishinseisho_machigai.md  合筆後の100番5の行と最下欄（地役権設定の範囲）の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H26_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H26_dai21mon_kaiwa.py                  記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図18枚のPNGと作図スクリプト draw_H26_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H26_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H26_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例〈改題版〉と照合済み）
│       ├── prompt_H26_dai22mon_kaisetsuzu.md                  解説図13枚（時系列図・敷地権のしくみ・共用部分の規約廃止と表題登記・合併の制限の確認表・主従比較図・敷地辺長図・建物の位置の確認図・建物図面・1階と附属の求積図・2階の誤り比較図・2階求積図・各階平面図・解く順番）作成プロンプト
│       ├── prompt_H26_dai22mon_toukishinseisho_gazou.md       登記申請書等の画像プロンプト（完成形4枚。第1欄、第2欄、第4欄、第3欄）
│       ├── prompt_H26_dai22mon_toukishinseisho_machigai.md    誤答→添削→正解の画像プロンプト2枚（第2欄の登記の目的・登記原因及びその日付、第3欄の2行目・5行目の登記原因及びその日付）
│       ├── prompt_H26_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H26_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・体裁の照合スクリプト（画像挿入マーカー19か所とPNG19枚の対応）
│       └── zu/                                                解説図13枚のPNGと作図スクリプト draw_H26_dai22mon_kaisetsuzu.py、答案用紙の完成形4枚・添削2枚のPNG・HTMLと生成スクリプト make_H26_dai22mon_shinseisho_gazou.py
├── H27/
│   ├── Q21/
│   │   ├── note_H27_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例〈日付を平成30年に置き換えた改題版〉と照合済み）
│   │   ├── prompt_H27_dai21mon_kaiwa_kaisetsuzu.md       解説図11枚（全体図・A点の放射・K点・H点・登記の対象となる土地の整理図・分筆後の区画と地番・土地所在図兼地積測量図・注の仕分け・K点とH点の別解・（ロ）の対角線の別解・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H27_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。土地一部地目変更・分筆登記。答案用紙どおり「添付情報」・所在2段）
│   │   ├── prompt_H27_dai21mon_toukishinseisho_machigai.md  登記申請書「申請人」欄と（ロ）の行の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H27_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H27_dai21mon_kaiwa.py                  記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図11枚のPNGと作図スクリプト draw_H27_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H27_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H27_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_H27_dai22mon_kaisetsuzu.md                  解説図9枚（区分の全体図・敷地辺長図・建物図面の完成形〈答案用紙の第3欄の枠〉・2階求積図・3階の誤り比較図・3階求積図・1階求積図・各階平面図の完成形〈答案用紙の第3欄の枠〉・本番で解く順番）作成プロンプト
│       ├── prompt_H27_dai22mon_toukishinseisho_gazou.md       第1欄の完成形と登記申請書（第2欄）の完成形の画像プロンプト（区分した建物の表示（イ）（ロ）・敷地権の表示「記載不要」。左の列→右の列を縦に積んだ縦長）
│       ├── prompt_H27_dai22mon_toukishinseisho_machigai.md    登記申請書「敷地権の表示」欄の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│       ├── prompt_H27_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H27_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・体裁の照合スクリプト
│       └── zu/                                                解説図9枚のPNG（H27_dai22mon_zu01_kubun_zentaizu〜zu09_toku_junban）と作図スクリプト draw_H27_dai22mon_kaisetsuzu.py、第1欄・登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H27_dai22mon_shinseisho_gazou.py（2026-09-30に一から作り直し）
├── H28/
│   ├── Q21/
│   │   ├── note_H28_dai21mon_tochi_kaiwa_kaisetsu.md    note記事本文（会話形式。アガルート解答例と照合済み）
│   │   ├── prompt_H28_dai21mon_kaiwa_kaisetsuzu.md      解説図11枚（全体図・D点の放射・J点の交点・筆界点の裏付けと（イ）（ロ）の面積・戊土地の2筆・取得原因と登記原因の整理図・分合筆の前後・地積測量図・J点の別解・注の仕分け・本番で解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H28_dai21mon_toukishinseisho_gazou.md 登記申請書画像プロンプト（完成形。土地分合筆登記。項目の順序は平成28年度の答案用紙どおり）
│   │   ├── prompt_H28_dai21mon_toukishinseisho_machigai.md  登記申請書「登録免許税」欄と合筆後の32番1の行の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H28_dai21mon_miidashi_gazou.md         note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H28_dai21mon_kaiwa.py                 記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                         解説図11枚のPNGと作図スクリプト draw_H28_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削画像のPNG・HTMLと生成スクリプト make_H28_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H28_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_H28_dai22mon_kaisetsuzu.md                  解説図8枚（出入り経路図・階の数え方の誤り比較図・敷地辺長図・建物図面・1階/2階/3階求積図・本番で解く順番）作成プロンプト
│       ├── prompt_H28_dai22mon_toukishinseisho_gazou.md       登記申請書画像プロンプト（完成形。第2欄〈問2の記述〉の画像も）
│       ├── prompt_H28_dai22mon_toukishinseisho_machigai.md    登記申請書「構造」「床面積」欄（渡廊下付き・1階の書き漏れ）の誤答→添削→正解の画像プロンプト
│       ├── prompt_H28_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H28_dai22mon.py                             記事・付属プロンプト・画像の数値・求積・体裁の照合スクリプト
│       └── zu/                                                画像（解説図8枚・登記申請書の完成形・添削・第2欄のPNGとHTML、作図・書き出しスクリプト）
├── H29/
│   ├── Q21/
│   │   ├── note_H29_dai21mon_tochi_kaiwa_kaisetsu.md    note記事本文（会話形式。アガルート解答例と照合済み）
│   │   ├── prompt_H29_dai21mon_kaiwa_kaisetsuzu.md      解説図20枚（2026-10-08に、藍子が誤答する論点ごとの図9枚〈先に合筆する理由・公差の表の行・一の申請情報・申請人・分筆前の行の地積・（イ）の原因・添付書類・登録免許税・地積測量図の地番の欄〉を足し、地積測量図を答案用紙の第4欄の書式で描き直した。もとの11枚は全体図・C点の放射・H点・I点〈直角に1.00m離れた平行線、拡大図つき〉・公差の判定・合筆後の分筆の区画・地積測量図・注の仕分け・H点とI点の別解〈FGからの離れの比例〉・（ロ）の対角線・本番で解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H29_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。土地地積更正・分筆登記、相続人2人による申請）
│   │   ├── prompt_H29_dai21mon_toukishinseisho_machigai.md  登記申請書「申請人」欄と分筆前の行の地積の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H29_dai21mon_miidashi_gazou.md         note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H29_dai21mon_kaiwa.py                  記事・付属プロンプト・生成済みの申請書画像の数値・体裁の照合スクリプト
│   │   └── zu/                                           解説図20枚のPNGと作図スクリプト draw_H29_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削画像のPNG・HTMLと生成スクリプト make_H29_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H29_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_H29_dai22mon_kaisetsuzu.md                  解説図15枚（分割の前後比較・区分と分割・各階平面図の要否・時系列メモ・注の仕分け・隅切りの読み違い・敷地辺長図・所在の確認・建物図面・甲建物の求積図・準則第82条第1号の流れ・丙建物の誤り比較図・丙建物の求積図・各階平面図・本番で解く順番）作成プロンプト
│       ├── prompt_H29_dai22mon_toukishinseisho_gazou.md       答案用紙の第1欄（問1）と登記申請書（第2欄）の画像プロンプト（完成形2枚）
│       ├── prompt_H29_dai22mon_toukishinseisho_machigai.md    登記申請書の「所在」「符号」「構造」の欄ごとの誤答→添削→正解の画像プロンプト（3枚）
│       ├── prompt_H29_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H29_dai22mon.py                             記事・付属プロンプト・生成済みの画像の数値・求積・体裁の照合スクリプト
│       └── zu/                                                解説図15枚（図9・図14は答案用紙の第3欄の右半分・左半分を寸法・縮尺どおりに）のPNGと作図スクリプト draw_H29_dai22mon_kaisetsuzu.py、第1欄の完成形・登記申請書の完成形（答案用紙の列の幅どおり、縦長1200px）・欄ごとの添削3枚（縦3コマ）のPNG・HTMLと生成スクリプト make_H29_dai22mon_shinseisho_gazou.py
├── H30/
│   ├── Q21/
│   │   ├── note_H30_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。2026-09-29に出題当初の試験問題の本文から作り直し、同日アガルートの解答例と直接照合済み。原点をずらした座標・放射のD点・延長線の交点のI点・筆界の定義〈エ＝意思〉・土地一部地目変更・分筆登記）
│   │   ├── prompt_H30_dai21mon_kaiwa_kaisetsuzu.md       解説図11枚（全体図・D点・I点・甲土地の面積の裏付け・筆界の定義・必要な登記の判断・公差・分筆後の区画と地番・地積測量図・帯の面積の別解〈対角線2本〉・本番の解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_H30_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。答案用紙どおり登録免許税が申請人より前、記入行4行）
│   │   ├── prompt_H30_dai21mon_toukishinseisho_machigai.md  登記申請書「申請人」欄と（イ）（ロ）の行の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_H30_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_H30_dai21mon_kaiwa.py                  記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図11枚のPNGと作図スクリプト draw_H30_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削（縦長）のPNG・HTMLと生成スクリプト make_H30_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_H30_dai22mon_tatemono_kaisetsu.md             note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_H30_dai22mon_kaisetsuzu.md                  解説図7枚（工事前後比較図・敷地辺長図・建物図面・1階の誤り比較図・1階/2階求積図・本番で解く順番）作成プロンプト
│       ├── prompt_H30_dai22mon_toukishinseisho_gazou.md       登記申請書画像プロンプト（完成形。所有権登記の表示・存続登記の表を含む。第1欄（その2）・第2欄は別の画像）
│       ├── prompt_H30_dai22mon_toukishinseisho_machigai.md    登記申請書「申請人」欄・存続登記「目的となる権利」欄の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│       ├── prompt_H30_dai22mon_miidashi_gazou.md               note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_H30_dai22mon.py                             記事・付属プロンプト・生成画像の数値・求積・体裁の照合スクリプト
│       └── zu/                                                解説図7枚のPNGと作図スクリプト draw_H30_dai22mon_kaisetsuzu.py、登記申請書の完成形・第1欄（その2）・第2欄・添削（縦長）のPNG・HTMLと生成スクリプト make_H30_dai22mon_shinseisho_gazou.py
├── R1/
│   ├── Q21/
│   │   ├── note_R1_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例と照合済み。地積更正・分筆、家庭菜園は宅地、筆界特定の対象土地・関係土地・関係人）
│   │   ├── prompt_R1_dai21mon_kaiwa_kaisetsuzu.md       解説図13枚（全体図・D点・G点〈垂線の足〉・対象土地と関係土地・関係人・分筆後の地積・公差・地目・地積測量図・G点の別解・対角線の別解・注の仕分け・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_R1_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。土地地積更正・分筆登記。答案用紙どおり登録免許税・申請人が申請日より前）
│   │   ├── prompt_R1_dai21mon_toukishinseisho_machigai.md  登記申請書「登記の目的」と（イ）の行の誤答→添削→正解の画像プロンプト（3コマ縦積み）
│   │   ├── prompt_R1_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_R1_dai21mon_kaiwa.py                  記事・付属プロンプト・生成画像の数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図13枚のPNGと作図スクリプト draw_R1_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削画像（PNG・HTML）と生成スクリプト make_R1_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_R1_dai22mon_tatemono_kaisetsu.md              note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_R1_dai22mon_kaisetsuzu.md                   解説図7枚（構成図・敷地確認図・建物図面・甲の誤り比較図・甲の求積図・駐車場の誤り比較図・解く順番）作成プロンプト
│       ├── prompt_R1_dai22mon_toukishinseisho_gazou.md        登記申請書（第1欄）・第2欄の画像プロンプト（完成形）
│       ├── prompt_R1_dai22mon_toukishinseisho_machigai.md     登記申請書「敷地権の表示」欄の誤答→添削→正解の画像プロンプト
│       ├── prompt_R1_dai22mon_miidashi_gazou.md                note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_R1_dai22mon.py                              記事・付属プロンプト・生成画像の数値・求積・条文・体裁の照合スクリプト
│       └── zu/                                                解説図7枚のPNGと作図スクリプト draw_R1_dai22mon_kaisetsuzu.py、登記申請書の完成形（第1欄・第2欄）・添削（縦長）のPNG・HTMLと生成スクリプト make_R1_dai22mon_shinseisho_gazou.py
├── R2/
│   ├── Q21/
│   │   ├── note_R2_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例と照合済み）
│   │   ├── prompt_R2_dai21mon_kaiwa_kaisetsuzu.md       解説図26枚（座標法の計算過程の図4枚・辺長・添付書類・分合筆の原因・土地の表示5行を2026-10-26に追加。時系列・全体図・注の仕分け・B点の座標変換・対角線で面積を出す別解・差し引く面積・G点H点の長方形・公差の判定・申請件数と登録免許税・地目・合筆の制限・申請人・（イ）の地積・分合筆の流れ・登記識別情報の整理・地積測量図に描く範囲・第4欄の地積測量図〈答案用紙の枠ごと〉・本番で解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_R2_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。土地分合筆登記）
│   │   ├── prompt_R2_dai21mon_toukishinseisho_machigai.md  登記申請書「土地の表示」欄（（イ）107.68→107.73、合筆後156.53→156.12）の誤答→添削→正解の画像プロンプト（3コマを縦に積んだ縦長）
│   │   ├── prompt_R2_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_R2_dai21mon_kaiwa.py                  記事・付属プロンプトの数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図26枚のPNG（画像の中に図番なし）と作図スクリプト draw_R2_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削画像・第1欄・第3欄の完成形のPNGとHTML（R2_dai21mon_toukishinseisho_kansei／_machigai、R2_dai21mon_dai1ran_kansei／dai3ran_kansei）と生成スクリプト make_R2_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_R2_dai22mon_tatemono_kaisetsu.md              note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_R2_dai22mon_kaisetsuzu.md                   解説図18枚（家屋番号の特定・注の仕分け・変更証明書の位置づけ・住所変更の前提と義務化・解体移転とえい行移転・座標で建物の位置を出す計算・敷地と建物の位置・建物図面・床面積に入る・入らない・1階2階の求積・3階の誤り比較・3階の求積・問4の完成形・所在の順序・種類・増築の併記・本番で解く順番）作成プロンプト
│       ├── prompt_R2_dai22mon_toukishinseisho_gazou.md        登記申請書画像プロンプト（完成形。第1欄の滅失登記・第3欄の表題登記、第2欄の完成形）
│       ├── prompt_R2_dai22mon_toukishinseisho_machigai.md     登記申請書の誤答→添削→正解の画像プロンプト（第3欄の原因、第1欄の申請人・添付書類・建物の表示の欄ごとに4枚。3コマを縦に積んだ縦長）
│       ├── prompt_R2_dai22mon_miidashi_gazou.md                note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_R2_dai22mon.py                              記事・付属プロンプト・画像の数値・求積・体裁の照合スクリプト
│       └── zu/                                                解説図18枚のPNGと作図スクリプト draw_R2_dai22mon_kaisetsuzu.py（fit(..., pad_aspect=True)。建物図面・問4の完成形は試験の答案用紙と同じ寸法の第4欄に縮尺どおりの実際の大きさで）。登記申請書の完成形2枚（第1欄・第3欄、縦長1200px）・第2欄の完成形・添削画像4枚（縦3コマ）のPNG・HTMLと生成スクリプト make_R2_dai22mon_shinseisho_gazou.py
├── R3/
│   ├── Q21/
│   │   ├── note_R3_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例と照合済み。相続人の1人が他の相続人に代位する分筆）
│   │   ├── prompt_R3_dai21mon_kaiwa_kaisetsuzu.md       解説図26枚（時系列・注の仕分け・A点・C点・H点の判断と交点の比・L点・地図に準ずる図面・閉鎖と保存期間・3区画の面積・精度区分・公差・代位の関係図・相続の要否・分筆前の行の地積・辺長・書くもの・作図の範囲・地積測量図・解く順番）作成プロンプト
│   │   ├── prompt_R3_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。答案用紙どおり登録免許税が申請人の枠より前）
│   │   ├── prompt_R3_dai21mon_toukishinseisho_machigai.md  登記申請書の申請人・添付書類・登録免許税・土地の表示（登記原因）の欄ごとの誤答→添削→正解の画像プロンプト（4枚）
│   │   ├── prompt_R3_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_R3_dai21mon_kaiwa.py                  記事・付属プロンプトの数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図11枚のPNGと作図スクリプト draw_R3_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削画像（縦長）のPNG・HTMLと生成スクリプト make_R3_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_R3_dai22mon_tatemono_kaisetsu.md              note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_R3_dai22mon_kaisetsuzu.md                   解説図30枚（時系列・区分か分割か・申請人・種類・全体像・注の仕分け・敷地辺長図・建物図面・所在・検算の罠・内法の拾い直し・求積図・各階平面図・敷地権・添付書類・登録免許税・構造・Ⓐの扱い・問2の求積図など）作成プロンプト
│       ├── prompt_R3_dai22mon_toukishinseisho_gazou.md        登記申請書画像プロンプト（完成形。第1欄をA3横の答案用紙の左の列→右の列の順に縦に積む。第2欄の完成形も）
│       ├── prompt_R3_dai22mon_toukishinseisho_machigai.md     登記申請書「区分した建物の表示」の原因欄の誤答→添削→正解の画像プロンプト（3コマを縦に積む）
│       ├── prompt_R3_dai22mon_miidashi_gazou.md                note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_R3_dai22mon.py                              記事・付属プロンプト・画像・HTMLの数値・求積・体裁の照合スクリプト
│       └── zu/                                                解説図30枚のPNGと作図スクリプト draw_R3_dai22mon_kaisetsuzu.py（tools/zu_helpers.py・tools/zu_cards.py を使用。建物図面・各階平面図は答案用紙の原本の寸法で実寸）。登記申請書の完成形（第1欄、縦長1200px）・第2欄の完成形・添削画像（縦3コマ）のPNG・HTMLと生成スクリプト make_R3_dai22mon_shinseisho_gazou.py
├── R4/
│   ├── Q21/
│   │   ├── note_R4_dai21mon_tochi_kaiwa_kaisetsu.md      note記事本文（会話形式。アガルート解答例と照合済み）
│   │   ├── prompt_R4_dai21mon_kaiwa_kaisetsuzu.md        解説図32枚（時系列・注の仕分け・全体図・座標法の計算過程・AB線とEFGの比較・合成図の裏付け・筆界と所有権界・P点・J点・I点・筆界特定・部分ごとの地目・登記の目的・地番・（イ）（ロ）の面積・端数・精度区分・公差・分筆前の行・（イ）の行・（ロ）の行・登録免許税・添付書類・辺長・分筆線AH・書くもの書かないもの・地積測量図・本人確認情報・解く順番）作成プロンプト
│   │   ├── prompt_R4_dai21mon_toukishinseisho_gazou.md   登記申請書画像プロンプト（完成形。土地一部地目変更・分筆登記）
│   │   ├── prompt_R4_dai21mon_toukishinseisho_machigai.md  登記申請書の欄ごとの誤答→添削→正解の画像プロンプト（登記の目的・1行目の地積・（イ）の行の原因・（ロ）の行の地目・登録免許税の5枚。3コマを縦に積む）
│   │   ├── prompt_R4_dai21mon_miidashi_gazou.md           note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_R4_dai21mon_kaiwa.py                   記事・付属プロンプトの数値・体裁の照合スクリプト
│   │   └── zu/                                           解説図32枚のPNG（タイトルに図番なし。地積測量図は答案用紙の第4欄の枠の実寸）と、作図スクリプト draw_R4_dai21mon_kaisetsuzu.py（fit(..., pad_aspect=True)）。登記申請書の完成形・添削画像5枚・第1欄・第2欄・第5欄（R4_dai21mon_toukishinseisho_kansei／machigai_* ／dai*ran_kansei の PNG・HTML。列の幅と行の高さは原本の答案用紙から測った値）と生成スクリプト make_R4_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_R4_dai22mon_tatemono_kaisetsu.md              note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_R4_dai22mon_kaisetsuzu.md                   解説図22枚（時系列・工事前後比較図・問2・敷地辺長図・斜めの辺BCまでの距離・所在の確認・建物図面・注の仕分け・壁心・1階/2階求積図・点線・車庫の誤り比較図・3本の線・各階平面図・添付書類・住所と所在・登録免許税・符号・権原・付合・解く順番）作成プロンプト
│       ├── prompt_R4_dai22mon_toukishinseisho_gazou.md        登記申請書画像プロンプト（完成形）
│       ├── prompt_R4_dai22mon_toukishinseisho_machigai.md     登記申請書「原因及びその日付」欄の誤答→添削→正解の画像プロンプト
│       ├── prompt_R4_dai22mon_miidashi_gazou.md                note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_R4_dai22mon.py                              記事・付属プロンプト・画像の数値・求積・体裁の照合スクリプト
│       └── zu/                                                画像（解説図22枚・登記申請書の完成形・添削・第2欄・第3欄のPNGとHTML、作図・書き出しスクリプト。申請書の列の幅は答案用紙の罫線から測った9列）
├── R5/
│   ├── Q21/
│   │   ├── note_R5_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例と照合済み）
│   │   ├── prompt_R5_dai21mon_kaiwa_kaisetsuzu.md       解説図21枚（時系列・全体図・注の仕分け・足して比べる・筆界点F/Jの比較・B点とその別解・H点・分筆の区画の比較・台形の面積・公差・書く書かない・G点・地積測量図〈答案用紙の第3欄の枠〉・分合筆・10月の時系列・地積の端数・登録免許税・土地の表示5行・職権の分合筆・解く順番）作成プロンプト（土地の基本フォームの記入済み）
│   │   ├── prompt_R5_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（完成形。地目変更・分合筆）
│   │   ├── prompt_R5_dai21mon_toukishinseisho_machigai.md  登記申請書「添付書類」欄の誤答→添削→正解の画像プロンプト（3コマを縦に積む）
│   │   ├── prompt_R5_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（1280×670px）
│   │   ├── verify_R5_dai21mon_kaiwa.py                  記事・付属プロンプトの数値・体裁の照合スクリプト
│   │   └── zu/                                          解説図21枚のPNGと作図スクリプト draw_R5_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削画像（縦3コマ）・第1欄・第2欄・第5欄のPNG・HTMLと生成スクリプト make_R5_dai21mon_shinseisho_gazou.py、答案用紙の原本 touan_youshi/
│   └── Q22/
│       ├── note_R5_dai22mon_tatemono_kaisetsu.md              note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_R5_dai22mon_kaisetsuzu.md                   解説図8枚（解く順番・敷地辺長図・建物図面の完成形〈答案用紙の第3欄の枠〉・誤り比較図・1階/2階求積図・各階平面図の完成形〈同〉・工事前後比較図）作成プロンプト
│       ├── prompt_R5_dai22mon_toukishinseisho_gazou.md        答案用紙の画像プロンプト（完成形3枚。第1欄〈問1のア〜オ〉、第2欄の登記申請書〈一棟の建物の表示・敷地権の目的である土地の表示・区分した建物の表示・敷地権の表示まで答案用紙の形どおり〉、第4欄〈問4の①〜⑤〉）
│       ├── prompt_R5_dai22mon_toukishinseisho_machigai.md     登記申請書「原因及びその日付」の誤答→添削→正解の画像プロンプト（3コマを縦に積む）
│       ├── prompt_R5_dai22mon_miidashi_gazou.md                note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_R5_dai22mon.py                              記事・付属プロンプト・画像の数値・求積・体裁の照合スクリプト
│       └── zu/                                                解説図8枚のPNGと作図スクリプト draw_R5_dai22mon_kaisetsuzu.py、第1欄・第4欄・登記申請書の完成形と添削画像（縦3コマ）のPNG・HTMLと生成スクリプト make_R5_dai22mon_shinseisho_gazou.py
├── R6/
│   ├── Q21/
│   │   ├── note_R6_dai21mon_tochi_kijutsu_kaisetsu.md   note記事本文（プロース形式。アガルート解答例と照合済み）
│   │   ├── note_R6_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。アガルート解答例と照合済み。筆界の判断・P点・乙土地の分筆・地図に準ずる図面の訂正）
│   │   ├── prompt_R6_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（R6第21問の記入データ済み。プロース版・会話形式で共用）
│   │   ├── prompt_R6_dai21mon_toukishinseisho_machigai.md  登記申請書「申請人」欄・「土地の表示」1行目の地積の欄ごとの誤答→添削→正解の画像プロンプト（会話形式用。欄ごとに2枚）
│   │   ├── prompt_R6_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（会話形式用、1280×670px）
│   │   ├── prompt_R6_dai21mon_kaisetsuzu.md             解説図（筆界のずれ・B点D点・P点・地積測量図）作成プロンプト（プロース版用）
│   │   ├── prompt_R6_dai21mon_kaiwa_kaisetsuzu.md       解説図28枚（全体の時系列・注の仕分け・全体図・観測角の向き・B点・D点・合意は根拠にならない・残地・一直線・筆界の判断・Cのまま・P点・分筆するのは乙土地・地図訂正不要・分筆の流れ・対角線・地番・添付書類・登録免許税・土地の表示の行・辺長・書く書かない・C点は描かない・地積測量図〈第4欄の枠の中〉・地図の区画・申出権者と職権・第5項・解く順番）作成プロンプト（会話形式用。土地の基本フォームの記入済み）
│   │   ├── verify_R6_dai21mon.py                        記事の数値・電卓表示の照合スクリプト（プロース版）
│   │   ├── verify_R6_dai21mon_kaiwa.py                  記事・付属プロンプトの数値・体裁の照合スクリプト（会話形式）
│   │   ├── touan_youshi/                                試験の答案用紙の原本PDF（2026-10-26受領。罫線を get_drawings で測り、作図・HTMLの寸法と照合）
│   │   └── zu/                                          解説図28枚のPNG（画像の中に図番なし）と作図スクリプト draw_R6_dai21mon_kaisetsuzu.py、第1欄・第2欄・第5欄・登記申請書の完成形・添削2枚（3コマを縦に積んだ縦長）のPNG・HTMLと生成スクリプト make_R6_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_R6_dai22mon_tatemono_kaisetsu.md              note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_R6_dai22mon_kaisetsuzu.md                   解説図24枚（申請の期限・注の仕分け・判定の流れ・建物図面・各階平面図の実寸の完成形ほか）作成プロンプト
│       ├── prompt_R6_dai22mon_toukishinseisho_gazou.md        登記申請書画像プロンプト（完成形）
│       ├── prompt_R6_dai22mon_toukishinseisho_machigai.md     登記申請書の欄ごとの誤答→添削→正解の画像プロンプト（共有者・所在・構造・原因の4枚。3コマを縦に積む）
│       ├── prompt_R6_dai22mon_miidashi_gazou.md                note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── touan_youshi/                                      試験の答案用紙の原本PDF（2026-10-26。ベクター）
│       ├── verify_R6_dai22mon.py                              記事・付属プロンプト・生成画像（PNG・HTML）の数値・体裁の照合スクリプト
│       └── zu/                                                生成済みの画像
│           ├── draw_R6_dai22mon_kaisetsuzu.py                 解説図24枚の作図スクリプト（tools/zu_helpers.py を使用）
│           ├── make_R6_dai22mon_shinseisho_gazou.py           申請書の完成形・第1欄・第4欄・添削4枚の生成スクリプト（HTML＋Playwright）
│           ├── R6_dai22mon_zu01〜zu24_*.png                   解説図24枚
│           └── R6_dai22mon_toukishinseisho_*.png / .html      申請書の完成形・第1欄・第4欄・添削4枚（共有者・所在・構造・原因）
├── R7/
│   ├── Q21/
│   │   ├── note_R7_dai21mon_tochi_kijutsu_kaisetsu.md   note記事本文（プロース形式。アガルート解答例と照合済み）
│   │   ├── note_R7_dai21mon_tochi_kaiwa_kaisetsu.md     note記事本文（会話形式。答えはプロース版と同じ。L点は延長線の交点の相似で解く）
│   │   ├── prompt_R7_dai21mon_toukishinseisho_gazou.md  登記申請書画像プロンプト（R7第21問の記入データ済み）
│   │   ├── prompt_R7_dai21mon_toukishinseisho_machigai.md  登記申請書「申請人」欄の誤答→添削→正解の画像プロンプト（会話形式用。3コマを縦に積んだ縦長。2026-10-26に「申請人」欄だけにした）
│   │   ├── prompt_R7_dai21mon_miidashi_gazou.md          note見出し画像（サムネイル）作成プロンプト（会話形式用、1280×670px）
│   │   ├── prompt_R7_dai21mon_kaisetsuzu.md             解説図（K点・地積測量図・J点L点）作成プロンプト（プロース版用、R7第21問の座標入り）
│   │   ├── prompt_R7_dai21mon_kaiwa_kaisetsuzu.md       解説図18枚（記事の挿入順に、全体の時系列・全体図・注の仕分け・D点・筆界の比較・2等分の基準・K点・K点の別解・精度区分・公差・一の申請情報・第3欄の地積測量図・J点・台形・L点・分筆の地番・10月の申請までの時系列・解く順番）作成プロンプト（会話形式用。土地の基本フォームの記入済み見本）
│   │   ├── verify_R7_dai21mon.py                        記事の数値・電卓表示の照合スクリプト（プロース版）
│   │   ├── verify_R7_dai21mon_kaiwa.py                  記事・付属プロンプトの数値・体裁の照合スクリプト（会話形式）
│   │   └── zu/                                          解説図18枚のPNG（zu01〜zu18、記事の挿入順。zu12は答案用紙の第3欄の枠ごと描いた地積測量図）と、作図の参照実装 draw_R7_dai21mon_kaisetsuzu.py（fit(..., pad_aspect=True)）。第1欄・第2欄・第4欄の完成形、登記申請書の完成形・添削画像のPNGとHTML（R7_dai21mon_dai1ran／dai2ran／dai4ran_kansei、toukishinseisho_kansei／_machigai）と生成スクリプト make_R7_dai21mon_shinseisho_gazou.py
│   └── Q22/
│       ├── note_R7_dai22mon_tatemono_kaisetsu.md              note記事本文（会話形式。アガルート解答例と照合済み）
│       ├── prompt_R7_dai22mon_kaisetsuzu.md                   解説図20枚（記事の挿入順に、報告的登記・過料と刑罰・滅失登記と表題部変更登記の比較・時系列メモ〈申請の期限つき〉・変遷図・注の仕分け・符号2の一部取壊し・所在の確認・登記記録のとおりに写す・符号2が主になる日・符号の付け方・添付書類の比較・柱芯の誤り比較図・1階/2階求積図・腰高壁と吹き抜けの境目・階段室かどうか・登録免許税・各階平面図の完成形〈第3欄の枠ごと〉・本番で解く順番）作成プロンプト
│       ├── prompt_R7_dai22mon_toukishinseisho_gazou.md        登記申請書画像プロンプト（問1・問2の完成形、第4欄）
│       ├── prompt_R7_dai22mon_toukishinseisho_machigai.md     誤答→添削→正解の画像プロンプト4枚（符号・所在・原因の欄番号・耐震補強。欄ごとに1枚、3コマを縦に積む）
│       ├── prompt_R7_dai22mon_miidashi_gazou.md                note見出し画像（サムネイル）作成プロンプト（1280×670px）
│       ├── verify_R7_dai22mon.py                              記事・生成画像（PNG・HTML）の数値・体裁・答案用紙の形の照合スクリプト（記事の計算式を全部計算し直す、申請の期限の計算も含む）
│       ├── touan_youshi/                                      試験の答案用紙（PDFと各ページのPNG）
│       └── zu/                                                生成済みの画像（第22問で初めて実際に生成）
│           ├── draw_R7_dai22mon_kaisetsuzu.py                 解説図20枚の作図スクリプト（tools/zu_helpers.py を使用。固定配置の図は check_fixed で重なりを検査）
│           ├── make_R7_dai22mon_shinseisho_gazou.py           申請書の完成形2枚・第4欄・添削4枚の生成スクリプト（HTML＋Playwright）
│           ├── R7_dai22mon_zu01〜zu20_*.png                   解説図20枚（画像の中に図番はない）
│           └── R7_dai22mon_toukishinseisho_*.png / .html      申請書の完成形（問1・問2）と添削4枚、R7_dai22mon_dai4ran_kansei（第4欄）
└── R8/
    ├── Q21/
    │   ├── note_R8_dai21mon_tochi_kaiwa_kaisetsu.md       note記事本文（会話形式。問題本文だけで自分で解いて作成し、2026-10-20にアガルートの解答例と照合済み）
    │   ├── prompt_R8_dai21mon_kaiwa_kaisetsuzu.md         解説図34枚（記事の挿入順に、時系列・全体図・注の仕分け・規則第72条第1項・確認の書類・L点・K点・K点の条件の数え方・補助線（高さの比）・座標が省略された点の5つの型・線を延ばして描く・手が止まったときの手順・申請件数・合筆の制限・8月と11月の地積測量図の範囲・公差・甲土地の面積の計算（座標法5項）・（ロ）三角形の面積・（イ）の地積・合筆後の地積・（ロ）の原因の「分割して」・分合筆で変わる欄と地目・申請人の住所・合筆の登記識別情報は1筆分・甲区の持分と記号欄・C点・3筆の分筆・新しい地番・11月の分筆後の合計と公差・辺長10本の求め方・I点を描かない・隣接地の地番・第5欄の地積測量図・解く順番）作成プロンプト
    │   ├── prompt_R8_dai21mon_toukishinseisho_gazou.md    登記申請書（問3）と第1欄・第2欄・第4欄の完成形の画像プロンプト（解答例に再現された答案用紙の形）
    │   ├── prompt_R8_dai21mon_toukishinseisho_machigai.md 登記申請書「添付書類」欄の誤答→添削→正解の画像プロンプト（3コマを縦に積む）
    │   ├── prompt_R8_dai21mon_miidashi_gazou.md            note見出し画像（サムネイル）作成プロンプト（1280×670px）
    │   ├── verify_R8_dai21mon_kaiwa.py                    記事・付属プロンプト・生成画像の照合スクリプト（答えを問題文の座標から計算し直し、解答例と欄ごとに照らす）
    │   ├── douga/                                         計算過程の動画化の準備：10本の計算（C点・L点・K点・甲土地・（ロ）・（イ）・合筆後・11月の3筆・辺長10本・K点の別解〈補助線で高さの比〉）のステップごとのコマ（D0N_*/stepNN.png、1280×720）、絵コンテ kontei_R8_dai21mon_douga.md（画面の文字・ナレーション案・秒数）、試作の動画 D0N_*.mp4、生成スクリプト make_R8_dai21mon_douga.py
    │   └── zu/                                            解説図34枚（zu01〜zu34、画像の中に図番なし）と作図スクリプト draw_R8_dai21mon_kaisetsuzu.py、登記申請書の完成形・添削・第1欄・第2欄・第4欄のPNGとHTMLと生成スクリプト make_R8_dai21mon_shinseisho_gazou.py
    └── Q22/
        ├── note_R8_dai22mon_tatemono_kaisetsu.md           note記事本文（会話形式。自力で解いた後、アガルートの解答例と照合済み）
        ├── prompt_R8_dai22mon_kaisetsuzu.md                解説図19枚の内容と座標（各階平面図は答案用紙の第3欄の枠の中、建物図面は拡大した説明図と、答案用紙の右半分＝A4を実寸で描いた記入の完成形）
        ├── prompt_R8_dai22mon_toukishinseisho_gazou.md     登記申請書・第1欄・第4欄の記入データ（欄の形は解答例の答案用紙どおり、（略）の欄にも記入）
        ├── prompt_R8_dai22mon_toukishinseisho_machigai.md  欄ごとの添削5枚（申請人・添付書類・登録免許税・区分した建物の表示の原因・敷地権の原因）
        ├── prompt_R8_dai22mon_miidashi_gazou.md            note見出し画像（サムネイル）作成プロンプト（1280×670px）
        ├── verify_R8_dai22mon.py                           解答例の答え・自分の計算・記事・付属プロンプト・生成画像の照合スクリプト
        └── zu/                                             生成済みの画像（解説図19枚、第1欄・第4欄・申請書の完成形、添削5枚のPNG・HTML）
```

## 使い方

- **新しい年度・問題を追加するとき**は、直下の共通プロンプト（土地なら `..._tochi_kyoutsu.md` 系、建物なら `..._tatemono_...` 系）をコピーし、【令和○年度】や「記入データ」の部分だけをその年の問題に差し替えます。
- **第22問（建物）の新しい年度を別チャットで作らせるとき**は、`irai-bun_tatemono_shinki-nendo.md` の依頼文を、冒頭の【対象年度】の1行だけ書き換えて貼り付けます。
- **第21問（土地）の会話形式の新しい年度を別チャットで作らせるとき**は、`irai-bun_tochi_shinki-nendo.md` の依頼文を、同じく【対象年度】の1行だけ書き換えて貼り付けます。
- 直下の共通プロンプトそのものは、問題固有の数値を書き込まずに汎用のまま保つこと。
- 年度・問題ごとのフォルダ（`R7/Q21/` のように）には、その回の記事と、実際に埋めた値入りのプロンプト、照合スクリプトを保存します。
- 記事を書き終えたら、`qa-checklist-kijutsu.md` に従ってダブルチェックします。新しい種類の誤りが見つかったら、指示書末尾の改善記録に残し、指示書と執筆プロンプトの両方を更新します。

## 計算方法の前提

記述式の座標計算は、キヤノン F-789SG の複素数モードを前提に統一しています（詳細は共通プロンプト内）。

## 学習漫画（画像パネル形式）との違い

`CHATGPT_MANGA_WORKFLOW.md`（リポジトリ直下）は、キャラクターの立ち絵入り漫画**画像**をChatGPTの画像生成機能で1ページずつ作る別のワークフローで、素材・成果物はこのリポジトリの外（OneDrive）で管理している。本フォルダ（`note-articles-Kijyutsu/`）の記事は、画像パネルではなく**テキストのnote記事**（会話形式でも文章主体）であり、挿絵は本文中に生成箇所を明示するだけで、記事自体はこのリポジトリにそのままコミットする。2026-12-10、このOneDrive側の漫画は下の学習まんが（はめ込み方式）に置き換えた（ユーザー明示）。

### 学習まんが（このリポジトリの中で作る版、2026-12-09 試作）

会話形式の記事を原作に、1問を3〜4の編に分けた学習まんがのプロンプトを `manga/` で作る（型は `manga/KATA.md`。毎日ドリル夜の仕組みを読み込んで使う）。上の OneDrive 側のワークフローはこの仕組みに置き換えた（2026-12-10）。R8第21問は全体像編・計算編「K点の出し方」まで。
画像は Codex で作る「はめ込み方式」：図・式・数・電卓の画面は Claude が作った PNG（`manga/fig/`）を、生成後に `tools/gakushu_manga/paste_fig.py` で白い枠に貼る（手順は `manga/KATA.md`）。
