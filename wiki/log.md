---
type: log
---
# Log

## [2026-11-21] setup | 建立 Wiki 骨架
- 需求訪談完成，需求摘要經 Joanna 確認；建立 AGENTS.md、CLAUDE.md（@AGENTS.md）。
- 版權檢查：Beatrix Potter 卒於 1943，台灣保護期 1993 年底屆滿，通過。記於 [[sources]]。

## [2026-11-21] setup | 切篇腳本 scripts/split_potter.py
- 第 1 版：把每篇開頭的 header 整塊跳過。驗證（原始 HTML `<p>` 數 vs raw ¶ 數）發現 3 篇不符：漏掉 pie-and-the-patty-pan 與 tailor-of-gloucester 的題詞、tailor-of-gloucester 的 1 張插圖、samuel-whiskers 的副標題。
- 第 2 版：header 只跳過標題，題詞、副標題保留並加標記。驗證結果：20 篇段落數全部一致；插圖 602 張 = 對照表 602 列。
- 發現原文含看不見的 U+FEFF（396 處）、U+2011、…，已寫入 AGENTS.md lint 第 1 項正規化規則，避免引句比對假警報。

## [2026-11-21] fix | AGENTS.md 依三份依據補缺口
- 對照老師作業說明、課程講義、Karpathy gist 逐項核對後補上：
  - 觸發條件（講義 p.21 loop 五件事之一）：使用者說「ingest 某篇」才開始。
  - AI 審查第 9 項加入「缺少的交叉連結」（Karpathy lint）。
  - 新增 7.5 節 Query：簡報大綱存回 Wiki 並記 log（Karpathy：好答案存回 Wiki）。
- 刻意不做：Karpathy lint 的「用網路搜尋補資料缺口」，因本 Wiki 鐵則禁止外部知識。

## [2026-11-21] fix | 觸發可一次指定多篇
- Joanna 確認：「觸發」管 ingest 開始前，「前兩篇先報告重點」管 ingest 中途，兩者不衝突。改為可一次觸發多篇，依序做完一起報告。

## [2026-11-21] setup | 腳本 lint scripts/lint.py
- 實作 AGENTS.md 第 7 節第 1-6 項；報告存到 reports/。
- 驗證：在暫存複本放一頁故意寫錯的測試頁。6 種錯誤（AI 改寫引句、段落不存在、ID 打錯、斷連結、孤兒頁、未列 index、raw 無版權紀錄）全部抓到；2 個正確寫法（直引號、`...` 省略）沒有被誤判。
- 額外：沒有出處的長條列只列為「提醒」，因為腳本無法可靠判斷一行是不是事實，需人工判斷。

## [2026-11-21] fix | 「每條都要有出處」改為腳本強制
- 原本 lint 只把「沒出處的條列」列為提醒，因為頁面格式自由，腳本分不出哪行是事實。
- 改法：AGENTS.md 規定 books/ 頁面只能用標題、條列、表格；每條條列與每列表格都要有 [src:]（只放連結、格式為 `標籤：[[連結]]`的條列除外）。lint 第 2 項改為強制失敗。
- 驗證：測試頁中「Peter 吃了紅蘿蔔。」（無出處）、自由段落、無出處的表格列都被抓到；正確的條列、推論條列、純連結條列通過。
- 測試時發現 lint 誤判：表格標題列被要求出處 → 修正為跳過標題列與分隔列。
- 限制：腳本只能確認「有標出處、出處存在」，無法判斷中文摘要是否忠於原文（例：¶10 原文是 radishes 小蘿蔔，插圖描述卻是 carrot；若寫「吃了紅蘿蔔 [src: peter-rabbit ¶10]」腳本會通過）。這類錯誤交給新對話的 AI 審查。

## [2026-11-21] ingest | The Tale of Peter Rabbit
- 觸發：Joanna 說「ingest peter-rabbit」。
- 寫頁面前先報告 5 行重點；Joanna 決定 Flopsy、Mopsy、Cottontail 各一頁，配角（Mrs. McGregor、麻雀、老鼠、白貓）只寫在故事頁。
- 新增頁面（20）：stories/peter-rabbit；characters/peter、mrs-rabbit、flopsy、mopsy、cottontail、mr-mcgregor、benjamin-bunny-character；places/mr-mcgregors-garden、fir-tree-rabbit-hole、the-wood；vocabulary/naughty、mischief、lettuces、radishes、parsley、frightened、sieve、camomile-tea；potter-overview。
- 更新頁面：index。
- 跨篇線索：¶27 提到表弟 Benjamin Bunny，已建角色頁等下一篇補充。
- lint 第 1 輪失敗 2 處：(1) 故事頁「所屬：」那行忘了加 `- `，違反條列格式（AI 寫頁錯誤）；(2) log.md 中說明規則用的範例 `標籤：[[連結]]` 被當成斷連結（lint 誤判）。
- 修正：(1) 補上 `- `；(2) lint.py 改為忽略反引號內的文字，log 範例加上反引號。
- lint 第 2 輪：全過（23 頁、112 個出處、24 個英文引句）。
- 其他：總覽檔名改為 potter-overview.md（避免日後 Alice 撞名），AGENTS.md 同步更新。

## [2026-11-21] ingest | The Tale of Benjamin Bunny
- 觸發：Joanna 說「ingest benjamin-bunny」。寫頁面前先報告 5 行重點（第 2 次，最後一次需確認的 ingest）。
- Joanna 決定：(1) Mrs. McGregor 第二次出現，依規則建頁；(2) 本篇的貓原文只寫 "The cat"，不建頁、不和第一篇的白貓連結，故事頁註明不能推定為同一隻；(3) 8 個單字照提案。
- 新增頁面（11）：stories/benjamin-bunny；characters/old-mr-benjamin-bunny、mrs-mcgregor；vocabulary/cousin、widow、poorly、scarecrow、clogs、onions、basket、greenhouse。
- 更新頁面（14）：stories/peter-rabbit（上下篇連結、Mrs. McGregor 移出配角）；characters/benjamin-bunny-character、peter、mrs-rabbit、mr-mcgregor、flopsy、mopsy、cottontail；places 三頁；vocabulary/lettuces、camomile-tea；potter-overview；index。
- 跨篇連結：稻草人衣服（peter-rabbit ¶31 → benjamin-bunny ¶12、¶23）、兔媽媽是寡婦（peter-rabbit ¶4 → benjamin-bunny ¶7）、從 Benjamin 聽說貓（peter-rabbit ¶27 → benjamin-bunny ¶37-41）。
- 寫入程式第 1 次執行失敗：Python 3.10 f-string 引號衝突，整支未執行，無半成品；修正後重跑。
- lint 第 1 輪：全過（34 頁、231 個出處、42 個英文引句）。
- 自我檢查發現 1 處腳本抓不到的問題：fir-tree-rabbit-hole 把「最整齊的兔子洞」直接寫成冷杉樹下的家，實為接合 ¶6 與 ¶9 的推論 → 改標（推論）並寫出根據。lint 重跑全過。
- 其他：新增 .gitignore 忽略 Obsidian 的 .obsidian/ 設定資料夾。

## [2026-11-21] setup | 長篇分段閱讀機制 scripts/plan_reading.py
- 起因：mr-tod 有 156 段，是 peter-rabbit 的 4 倍多。原本「分段讀」只是對話裡的口頭計畫，換對話或換工具就會遺失，因此寫進規則與腳本。
- 規則（AGENTS.md 第 6 節第 2 步）：超過 60 段就由腳本平均切段；每段讀完把重點寫進 notes/短ID.md；全部讀完才寫 wiki。
- 門檻 60 為依目前資料選定（前兩篇 37、58 段一次讀完沒有問題），非研究標準，之後可調整。
- 試跑：peter-rabbit 37、benjamin-bunny 58、flopsy-bunnies 57 段不分段；mr-tod 156 段分 3 段（¶1-52、¶53-104、¶105-156）。

## [2026-11-21] ingest | The Tale of the Flopsy Bunnies
- 觸發：Joanna 說「ingest flopsy-bunnies 和 mr-tod」（一次觸發兩篇，依 B 規則連續做完一起報告；本篇起不需寫前確認）。
- plan_reading.py：57 段，一次讀完。
- 新增頁面：stories/flopsy-bunnies；characters/flopsy-bunnies-children、thomasina-tittlemouse（本篇主要救援者，雖只出現一篇仍建頁）；places/mr-mcgregors-rubbish-heap、mr-mcgregors-house；vocabulary/soporific、slumber、sack、rubbish、doleful、despair、resourceful、improvident。
- 跨篇連結：Benjamin 長大娶 Flopsy、Peter 開苗圃借高麗菜、萵苣第三次出現。
- 第 5 篇候選線索：Thomasina Tittlemouse 說她認識 Peter [src: flopsy-bunnies ¶16]；sources.md 裡有一篇 mrs-tittlemouse，是否同一隻需讀原文才能確定。

## [2026-11-21] ingest | The Tale of Mr. Tod
- plan_reading.py：156 段，分 3 段（¶1-52、¶53-104、¶105-156）讀；每段讀完寫入 notes/mr-tod.md，三段讀完才寫 wiki。
- 新增頁面：stories/mr-tod；characters/mr-tod-character（故事頁已用 mr-tod 檔名）、tommy-brock；places/mr-tod-stick-house、bull-banks-house；vocabulary/disagreeable、badger、snoring、oven、tunnel、furious、pail、grinning。
- 原文名字差異（依第 8 節照原文記錄）：Benjamin 的爸爸在 benjamin-bunny 篇叫 old Mr. Benjamin Bunny，本篇叫 old Mr. Benjamin Bouncer／old Mr. Bouncer；本篇明說其子為 Benjamin Bunny，判定同一角色，兩名並記。
- 數字差異照原文記錄、不推定：flopsy-bunnies 篇數到 6 隻，本篇 Benjamin 說 7 隻。
- 本篇的兔子洞是 Benjamin 一家的，不能推定是冷杉樹下 Peter 家，未寫入 fir-tree-rabbit-hole。

## [2026-11-21] lint | 兩篇 ingest 後
- 兩篇合計：新增 26 頁、更新 12 頁。
- 第 1 輪失敗 1 處：flopsy-bunnies 故事頁把 ¶20、¶23 兩個出處並排在引句後，引句實際在 ¶23，lint 以緊接引句的出處比對而失敗（AI 寫頁錯誤）。修正為各句各標。
- 第 2 輪全過（60 頁、473 個出處、82 個英文引句）。
- lint 過後自我重讀，發現 3 處腳本抓不到的問題並修正：
  1. potter-overview「四篇最後都靠家人或朋友救出」與原文衝突（peter-rabbit ¶18 是自己逃出）→ 改寫為四篇各自的脫身方式並附出處。
  2. mr-tod 故事頁「兩人角色互換」是比較詮釋，未標（推論）→ 補標。
  3. tommy-brock 頁把「後來害了他」寫在連結條列的標籤裡，繞過「純連結條列免出處」的規則 → 移除，改為附出處的條列。
- 發現規則漏洞：`標籤：[[連結]]` 的標籤本身可以夾帶沒出處的說法，lint 目前無法檢查。待與 Joanna 討論補法。

## [2026-11-21] fix | 連結條列標籤白名單（檢查往前移）
- Joanna 選 A：AGENTS.md 第 4 節加「允許的標籤」白名單，lint 直接讀 AGENTS.md 這一行（單一來源，避免規則與腳本不一致）。不在白名單的標籤 → lint 第 2 項失敗。
- 上線後在既有 Wiki 抓到 7 個白名單外標籤（potter-overview 4、flopsy 1、old-mr-benjamin-bunny 1、the-wood 1）。修正方式：描述性內容改成附出處的條列，標籤改用白名單詞。
- 同時又出現一次 log 範例被當斷連結（上一筆 log 說明漏加反引號），已補。
- 驗證：測試頁中「篇章：」通過、「後來害了他：」被擋下。修正後 Wiki lint 全過（60 頁、487 個出處）。
- 意義：原本只能靠 AI 審查發現的「標籤夾帶說法」，改成在寫入當下就由 lint 擋下（講義 p.26：檢查往前移）。

## [2026-11-23] review | 依審查報告 1 修正
- 審查：Joanna 另開新對話執行 reviews/review-prompt-1.md，審查者只讀 AGENTS.md、wiki/books/、sources.md、raw/potter 4 篇，未讀 log/notes/reports。報告存於 reviews/review-1.md。
- 結果：57 頁、約 487 條出處全數檢查；37 個問題（高 0、中 12、低 25）；類型：忠實度 16、推論未標 11、缺連結 5、不一致 3、缺頁 2。lint 全過的狀態下仍有 37 個問題，lint 一個都抓不到。
- Joanna 的決定：
  1. 親屬稱謂直譯，需分輩分或父系母系時兩種都寫並附原文（brother → 哥哥/弟弟、cousin → 表哥/表弟、aunt → 阿姨/姑姑、nephew → 姪子/外甥）；白名單同步更新。
  2. radishes 頁「插圖描述是 carrot」一條刪除（出處格式指不到 images.md），教訓留在 log。
  3. mr-tod 故事頁「閱讀方式」一條是工作紀錄，移除（本 log 已有）。
  4. #31、#32 新增地點頁：Joanna 決定配角的地點寫進故事頁、不另建頁。#31 Benjamin 一家的兔子洞是第四篇主角的家與開頭結尾場景，依先前建議建頁（若 Joanna 不同意可刪除）。
  5. AGENTS.md 新增規則：跨篇、跨段認定同一角色或地點，一律標（推論）。
- 已修正：#1-#30、#33-#37（#31、#32 待決定）。另依 Joanna 決定 1 全域處理「阿姨」「表弟」等，並修正 index 與兩處把 foxey 直譯成狐狸的地方。
- lint：修正後第 1 輪全過（60 頁、531 個出處、88 個英文引句）。
- 已知限制：引句格式不能包含內層引號（例如 ¶2 的 “soporific.”），所以改引 ¶4 的完整句。

## [2026-11-23] fix | 審查報告 1 剩餘 #31、#32
- #31：新增 places/benjamin-family-rabbit-hole，並由 mr-tod 故事頁、old-mr-benjamin-bunny、flopsy、benjamin-bunny-character、flopsy-bunnies-children、potter-overview、index 連入。依新規則，未與冷杉樹下的洞合併，並標（推論）說明。
- #32：Cottontail 山上的家、Mr. Tod 的柳樹住處寫進 mr-tod 故事頁「其他地點」；Cottontail 的黑兔丈夫寫進 mr-tod 配角；Peter 的苗圃寫進 flopsy-bunnies 故事頁「其他地點」。
- lint：第 1 輪全過（61 頁、550 個出處）。審查報告 1 的 37 個問題全部處理完畢。

## [2026-11-23] ingest | The Tale of Mrs. Tittlemouse（第 5 篇）
- 觸發：Joanna 說「ingest mrs-tittlemouse」（並確認 #31 要建頁）。
- 選篇依據：用腳本計算 20 篇中提到前 4 篇角色名的次數，除已 ingest 的 4 篇外只有 mrs-tittlemouse 明顯相關，且 ¶53 出現 Mrs. Thomasina Tittlemouse。
- plan_reading.py：72 段，分 2 段（¶1-36、¶37-72）；筆記 notes/mrs-tittlemouse.md。
- 新增頁面：stories/mrs-tittlemouse；characters/mr-jackson；places/mrs-tittlemouse-house；vocabulary/tidy、storeroom、cross、intrusion、honey、visitors、toad、spring-cleaning（spring-cleaning 同時引 mr-tod ¶149，跨篇單字）。
- 更新頁面：thomasina-tittlemouse（加第五篇內容與跨篇推論）、mr-tod、potter-overview、index。
- 依新規則標（推論）：Mrs. Tittlemouse 與第三篇 Thomasina 為同一隻（兩篇皆稱 wood mouse、全名相同）；Mr. Jackson 是蟾蜍（只有熊蜂罵他 toad，敘述未直說）。
- lint 第 1 輪失敗 1 處：引句後兩個出處排序錯（¶55 排在 ¶57 引句後），與 flopsy-bunnies 那次是同一類錯誤，第 2 次出現。修正後第 2 輪全過（72 頁、644 個出處、109 個英文引句）。
- 自我重讀修正 2 處：(1)「沒有兔子出場」是全篇歸納，改標（推論）；(2) 拿掉 mr-tod 與 mrs-tittlemouse 之間的「前一篇／下一篇」：前 4 篇的順序依劇情接續，第 5 篇與第 4 篇無劇情接續，raw 也沒有出版年份，不能排先後。
- 5 / 5 ingest 完成。

## [2026-11-23] fix | 簡報發現 wiki 缺英文原句（大圈退回到 wiki）
- Joanna 看簡報成品發現：很多頁只有中文、沒有英文，違反第 5 題「中文說明 + 英文原文」的決定。
- 追溯源頭：wiki 故事頁大部分條列只有中文摘要；簡報只能用 wiki 裡有的英文，所以缺。出處檢查只檢查「寫了的英文對不對」，沒檢查「該有英文的地方有沒有」。
- 修正（退回 wiki 這一關）：benjamin-bunny 故事頁 28 條、peter-rabbit 故事頁 2 條摘要下方補「原文：」子條列，英文一字不改。lint 第 1 輪全過（674 個出處、139 句英文引句）。
- 下一步：把「內容頁每條都要有英文」寫進簡報規格與 slides_check，讓缺英文在出處檢查就被擋下（檢查往前移）。

## [2026-11-23] review | 簡報審查報告 2 → 退回 wiki 補原文
- 新對話審查簡報 25 個問題中，劇情銜接缺口需要的英文原句 wiki 沒有 → 第二次「大圈退回」到 wiki：benjamin-bunny 補 8 句原文；角色頁「不怕貓」與故事頁「不放在眼裡」不一致 → 統一。lint 全過。
- 詳見 slides/benjamin-bunny/report.md。

## [2026-11-23] query | 簡報延伸段落與首頁
- 簡報加入跨 5 篇的延伸段落（第 17-19 頁），old-mr-benjamin-bunny 補 mr-tod ¶12 原文。lint 全過。
- 首頁 index.html 依 Joanna 的原則重新設計：清楚導覽、層次、依作業 6 項組織、每張卡片直連檔案、簡潔可讀。

## [2026-11-23] query | 跨篇整理：一個家族，五個故事
- Joanna 檢視後判斷：原簡報只講 benjamin-bunny 一篇，五篇沒有整合，不符合「以 wiki 為知識來源、整合重點與關聯」的目的 → 簡報主題退回「查詢 wiki」這一關重做。
- 決定：主軸 A「一個家族，五個故事」，B「危險在哪裡」當一章；整合答案依 Karpathy 存回 wiki（AGENTS.md 7.5），舊簡報保留在倉庫。
- 新增頁面：books/potter/queries/family-five-stories（家族三代、長大前後對照、危險在哪裡、第五篇怎麼接上）；potter-overview、index 加連結。答案只取自既有 wiki 頁，英文引句另對 raw/ 段落。
- lint 第 1 輪全過。

## [2026-11-23] query | 新簡報 family-five-stories（取代只講一篇的第一版）
- 覆蓋率關卡通過（5 個目標、29 個 wiki 頁）→ 大綱 18 頁，Joanna 確認後寫稿。
- 規格調整：跨篇主題在 slides/<主題>/sources.md 宣告「篇章:」，插圖可用這幾篇的（原規則是只能用同一篇）；新增 type: tree（家族樹，推論用虛線框）；localStorage 改用主題名稱當 key，兩份簡報不會互相覆蓋頁碼。
- 出處檢查第 1 輪全過（18 頁、75 條、58 句英文引句）；渲染檢查第 1 輪程式通過但截圖看到家族樹排版問題，修正後第 2 輪通過。
- 舊簡報 slides/benjamin-bunny 保留為第一版；首頁、README 改指向新簡報。

## [2026-11-23] fix | 檢查往前移：覆蓋率關卡要求跨篇整合
- 這次的錯在「查詢 wiki → 整理重點」節點：只查了一篇的頁面，沒有整合五篇；所有腳本都通過，直到使用者看成品才發現。
- slides_coverage.py 新規則：sources.md 必須有「角色之間的關聯」目標，且至少用到一頁 type: query 的整合頁。用舊簡報 benjamin-bunny 重跑 → 被擋下 2 處（證明這個錯現在會在覆蓋率關卡就停下）；新簡報 family-five-stories → 通過。

## [2026-11-23] query | 簡報第 3 版：先故事、後整合
- Joanna 回饋：第 2 版是依主題切的角色分析，零基礎讀者沒有故事框架；看不出 Wiki 做了什麼；要有故事線與翻頁圖示；中文改成筆畫粗細一致的字體。
- 退回「大綱」重排成 15 頁：Wiki 前後對照 → 故事線 → 五篇各一頁 → 跨篇整合（家族、長大、危險）→ 複習。wiki 內容不變。

## [2026-11-23] review | 審查 3（簡報第 3 版）→ 第三次退回 wiki
- 新對話審查 26 個問題（高 2、中 11、低 13），詳見 reviews/review-3.md。Joanna 決定全部修。
- 退回 wiki 修 query 頁 3 處：Peter「自己」扭身逃出 → 麻雀鼓勵後才逃出（¶17）；「安全的地方是樹林和家」→ 只講第一篇，並標（推論）第四篇的危險也在樹林；新增「篇章的先後」：①② 相接（推論）、③④ 先後原文沒說。
- mrs-tittlemouse 故事頁補 ¶61 原文（家被弄亂），簡報才有英文可用。

## [2026-11-23] review | 審查 4（簡報最終版）
- 新對話審查 16 個問題（中 5、低 11），並核對審查 3 的 26 條：22 條修好、4 條沒修完。全部修正，wiki 不用改。詳見 reviews/review-4.md、slides/family-five-stories/report.md。

## [2026-11-29] fix | lint 加第 7、8 項（中英對照檢查往前移到 Wiki）
- 起因：簡報階段三次退回 Wiki 補英文原句（簡報第 1 版、審查 2、審查 3 補 mrs-tittlemouse ¶61）。11/23 的修正把「每條中英對照」加在 slides_check（階段二第 6 步），但源頭在 ingest：寫 Wiki 時沒規定附原句，lint 也不檢查。
- 統計（腳本）：books/ 有出處的條列約四分之三沒有英文；角色、地點、整合頁引用的段落 83% 到 92% 故事頁也有引用。Joanna 決定：英文原句集中在故事頁，故事頁當總表。
- AGENTS.md 第 4 節加兩條規則、stories/ 內容要求；第 7 節 lint 加第 7、8 項，AI 審查改編號 9 到 11。
- lint.py 加第 7 項「故事頁每條都有英文原句」、第 8 項「其他頁引用的段落故事頁都有」。
- 加規則後第一次跑：第 7 項 109 處（mr-tod 31、peter-rabbit 28、flopsy-bunnies 22、mrs-tittlemouse 22、benjamin-bunny 6），第 8 項 41 處（28 個不重複段落）；第 1 到 6 項仍全過。

## [2026-11-29] fix | 依 lint 第 7、8 項補故事頁
- 第 7 項：5 篇故事頁 109 條補「原文：」子條列，英文從 raw 該段照抄（benjamin-bunny 6、peter-rabbit 28、flopsy-bunnies 22、mrs-tittlemouse 22、mr-tod 31）。
- 第 8 項：其他頁引用、故事頁沒有的 28 段，依段落順序寫進故事頁，每條附原文（mr-tod 19、flopsy-bunnies 4、benjamin-bunny 2、mrs-tittlemouse 2、peter-rabbit 1）。中文依原文與其他頁既有寫法，沒有新增推論。
- lint：補完後第 1 輪全過（73 頁、1055 個出處、407 個英文引句；加規則前是 789 個出處、169 個英文引句）。報告 reports/lint-2026-11-29_222109.md。
- 自我檢查修正 2 處：插入腳本用「條列引用的最小段落」找位置，peter-rabbit ¶20 被放到第 6 節（因為該節有一條推論引用 ¶7）、mr-tod ¶147 放在 ¶150 那條前面；手動移回依段落順序的位置。lint 抓不到「位置順序」，記為下一個可加的檢查。
- 只改故事頁；角色、地點、整合、總覽頁沒有改。

## [2026-11-29] fix | 規則檔與現況對齊
- AGENTS.md 第 1、12 節：進度停在「第 5 篇待決定」，改成已 ingest 5 篇、簡報最終版、下一篇 mrs-tiggy-winkle；第 12 節加「每次 ingest、簡報改版後更新」。
- AGENTS.md 第 7 節 AI 審查標題：原本寫「兔子系列 4 篇 ingest 完後」，改成「ingest 後開新對話執行」，對應首頁 graph 階段一第 7 步。
- topic-slides.md 的 graph 補「整理成 query 頁」與「新對話審查」兩個節點和退回路線，節點權限表加「新對話審查」一列；原本只寫在完成標準與 log.md，和首頁 graph 不一致。
- 這兩個問題都是「規則檔沒跟著改，也沒有關卡檢查」，Joanna 決定直接修正。

## [2026-11-29] ingest | The Tale of Mrs. Tiggy-Winkle（第 6 篇，第二次執行）
- 觸發：Joanna 說「ingest mrs-tiggy-winkle」。選篇依據：原文出現 Peter Rabbit、Benjamin Bunny，可測試跨篇認定規則（腳本計算角色名出現次數）。
- plan_reading.py：62 段，超過 60，分 2 段（¶1-31、¶32-62）；筆記 notes/mrs-tiggy-winkle.md。（ingest 前在對話中誤說「62 段不用分段讀」，腳本判定為準。）
- 新增頁面：stories/mrs-tiggy-winkle；characters/lucie、mrs-tiggy-winkle-character；places/little-town、mrs-tiggy-winkle-kitchen；vocabulary/pinny、stile、prickles、starch、washerwoman、hedgehog。
- 更新頁面：peter、benjamin-bunny-character、mrs-rabbit（加本篇段落與跨篇推論）、onions、basket、frightened（跨篇單字）、potter-overview、index、sources。
- 依規則標（推論）：本篇 Peter Rabbit、Benjamin Bunny 與前幾篇是同一隻；old Mrs. Rabbit 洋蔥味的紅手帕可能是第二篇 Peter 的紅色棉手帕；「和前五篇不同，主角是人類」。敘述者原文用 I，不寫性別。
- 依新規則寫：故事頁每條附原文、其他頁引用的段落都寫進故事頁。
- lint 第 1 輪全過（84 頁、1276 個出處、502 個英文引句）。
- 自我重讀修正 3 處：(1) pinny 的中文解釋原本加了「pinafore 的口語說法」，是外部知識，刪除；(2) stile 的解釋簡化成翻譯；(3) sources.md 狀態欄 mrs-tittlemouse 還寫「第 5 篇候選」，改成已 ingest。第 (3) 和 AGENTS.md 進度沒更新是同一類：狀態寫在檔案裡，沒有關卡檢查。

## [2026-11-29] query | 整合頁加入第六篇（第二次執行，階段二第 1 步）
- family-five-stories 標題改「一個家族，六個故事」（檔名不改，避免簡報網址與連結失效）；答案摘要加第六篇；新增「第六篇怎麼接上」一節，跨篇認定都標（推論）；寫明第六篇沒有危險、和其他篇的先後原文沒說。
- slides/family-five-stories/sources.md：篇章加 mrs-tiggy-winkle，目標表加相關 wiki 頁。
- lint 第 1 輪全過（84 頁、1305 個出處、509 個英文引句）。

## [2026-11-29] review | 審查 5（Wiki：第 6 篇＋今天補的原文）→ 退回階段一修正
- Joanna 另開新對話執行 reviews/review-prompt-5.md，報告 reviews/review-5.md。範圍：第 6 篇新頁 11 頁逐條、相關舊頁 7 頁、5 篇舊故事頁約 277 條「原文：」全數比對。
- 結果：28 個問題（高 0、中 11、低 17）；類型：忠實度 10、推論未標 8、中英不一致 3、不一致 2、缺連結 3、缺頁 2；外部知識 0。19 項在第 6 篇相關頁，9 項在舊頁。
- 最常見的仍是「跨篇、跨段認定沒標推論」（old Mrs. Rabbit、獻詞的 Lucie、the stile、that door，以及 benjamin-bunny、flopsy-bunnies 舊的連結段落）。這類錯目前只有新對話審查抓得到，記為下一個「檢查往前移」的候選。
- 審查者自述：寫完報告後執行了一次 git status（只讀），違反「不要執行 git」的指示；未改動任何檔案。照實記錄。
- Joanna 決定：(1) 同一篇同名不用標推論，同一篇用不同說法認定為同一個要標 → 寫進 AGENTS.md 第 4 節；(2) 第六篇不用「主角」標籤，Mrs. Tiggy-winkle、Lucie 都列主要角色，總覽與整合頁改成「篇名是 Mrs. Tiggy-winkle，故事從 Lucie 弄丟手帕開始」；(3) 第 1 到 26 項全修；第 27 項（Cat Bells 那座山的地點頁）、第 28 項（Sally Henny-penny、Cock Robin 角色頁）決定不建，故事頁已有段落與原文，之後期末專案需要再建。
- 修正 51 處，涉及 AGENTS.md、6 篇故事頁、peter、benjamin-bunny-character、mrs-rabbit、lucie、little-town、mrs-tiggy-winkle-kitchen、potter-overview、family-five-stories、4 個單字頁。
- lint：修正後第 1 輪全過（84 頁、1326 個出處、519 個英文引句）。

## [2026-11-29] query | 簡報第 4 版：加入第六篇（19 頁）
- 大綱 Joanna 確認（22:52）。新增第 9 頁（第六篇）、第 13 頁（第五、六篇怎麼接上）；危險頁標「前五篇」並加一句第六篇沒有危險；單字 oven 換 hedgehog；測驗各換一題。
- 規格調整：故事線頁上限 5 → 6 條（topic-slides.md、slides_check.py）。
- 發現：故事線圖、家族樹、Wiki 前後對照圖是寫死在 build_deck.py 的 SVG，不是從 Wiki 讀出來，圖上的字也沒有任何檢查（規格寫「只畫 wiki 角色頁有寫的親屬連結」，實作不符）。這次手動改圖加入第六篇；第 14 頁圖說「5 篇」也是寫死的，截圖才發現。
- 發現：feature_test.py 寫死頁碼，且 11/23 最終版已無法執行「展開」測試，修正後未重跑。改成自動找頁。
- 出處檢查 2 次全過；渲染檢查第 2 輪全過；功能測試全過（展開：略過）。詳見 slides/family-five-stories/report.md。

## [2026-11-29] review | 審查 6（簡報第 4 版）→ 修正
- Joanna 另開新對話執行 reviews/review-prompt-6.md，報告 reviews/review-6.md。審查者這次沒有執行 git。
- 審查 4 的 16 條：14 條仍修好；2 條只修一部分（英文句子重複、長大那頁沒有測驗題）。補上了「審查 4 修正後沒有複查」的空缺。
- 新問題 14 個（高 0、中 6、低 8），沒有一項需要退回 Wiki（第一次執行審查 2、3 都退回 Wiki）。
- 三張圖：數字都對，但第 14 頁把「Peter 在 ⑥」「Thomasina 在 ⑤」畫成實線，Wiki 裡是推論；第 10 頁 ⑥ 的虛線連錯框；第 3 頁 ⑥ 沒說怎麼連。→ 證實「圖沒有腳本檢查」，只有新對話審查抓得到。
- Joanna 決定：(1)「第五、六篇怎麼接上」移到家族樹後面（第 11 頁）；(2) 危險頁把 ⑥ 放進標題；(3) cousin 全份統一「表（堂）兄弟」；(4) 故事測驗 Q2 換成考長大那頁。其他照審查建議直接修。
- 修正：重排 11–13 頁；危險頁 5 條全換成不重複、中英一致的句子；第 10、15 頁換掉重複的句子；第 4、9、11 頁中文縮到英文支持的範圍；第 2 頁目標改「前五篇」；三張圖照審查改（家族樹在名字旁標 ⑥、推論連線改虛線、故事線 ⑥ 加說明）。
- 未修：#14 第 13 頁 ④ 圓圈比其他編號大（字型 fallback），記為下一步。
- 出處檢查、渲染檢查、功能測試全過；截圖已更新。

## [2026-11-29] setup | 首頁更新（補交第 10 週）
- 依 Joanna 決定，在首頁最前面新增「第二次執行」與「反思」兩節（比較表、這次才浮現的問題、反思三題），導覽列加連結。
- 其他更新：開頭改 6 篇；流程圖 lint 改 8 項；繳交重點卡片改為 6 篇、19 頁、六次審查；檢查紀錄時間軸補第 8 項審查 4。
- 自我核對修正 1 處：比較表原寫「第一次 ingest 後 lint 第 1 輪就過 5 次中 2 次」，對照 log.md 實際是 4 次 lint（flopsy-bunnies、mr-tod 兩篇一起跑）中 1 次；首頁與 notes/run-2.md 一併改正。

## [2026-11-30] fix | 首頁流程區塊補上 graph 改版
- Joanna 發現首頁流程圖沒有改：11/29 只改了 lint 的文字說明，圖上看不出 graph 改版。
- 修正：階段一流程圖 lint 節點標「8 項（11/29 +2）」；階段二審查退回線改為「11/29 起缺英文在階段一 lint 就擋下」；步驟說明補審查 5、審查 6、六篇、渲染檢查不檢查三張圖的限制；新增「graph 改版紀錄」表（第一版、第二版、第三版）。
- 第一版描述依 git commit 8466d41（AGENTS.md）、1ebfc4f（topic-slides.md）核對；階段二第一版規格寫於 11/23。
- Joanna 決定：「下一步」不畫進圖裡，只寫在反思（圖上只放實際在跑的東西）。

## [2026-11-30] fix | lint 8 → 10 項、故事摘要順序、簡報圈號
- Joanna 決定處理首頁「還沒改」清單的 1、2、3 項。
- lint 第 9 項：sources.md 狀態和故事頁一致（雙向）。第 10 項：故事頁「故事摘要」依段落順序（標（推論）開頭的除外）。AGENTS.md 第 7 節同步，AI 審查改編為 11–13。
- 第 10 項第一次跑抓到 5 處，對照 raw/ 都是真的錯：flopsy-bunnies ¶3/¶4 對調；mr-tod ¶147、¶148–149 移到 ¶150 前；mr-tod「裝睡偷看」拆成 ¶85、¶88 兩條（¶88 那條「前面的打鼾是裝的」標推論）；benjamin-bunny「原文只寫 The cat」移到 ¶38 那條後面。
- 故意弄錯驗證（在複本上）：sources.md 把 mrs-tiggy-winkle 改成候選、把 fierce-bad-rabbit 改成 ingest，第 9 項兩個方向都抓到；把 flopsy ¶3 移回去，第 10 項抓到。驗證時發現第 9 項的正規表示式要求「|」前一定有空格，太嚴，已放寬。
- 簡報第 13 頁 ④ 偏大：同一個字元（U+2463），只有它後面接英文（Mr. Tod），推論是瀏覽器換了一套字型。改成 build_deck.py 用 CSS 畫圈號；render_check.py 比對前兩邊都把圈號換成數字。
- 結果：lint 10 項全過；渲染檢查 19 頁全過；功能測試全過（展開：略過）；第 13 頁截圖已更新。
