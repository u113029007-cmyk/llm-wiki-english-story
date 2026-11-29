# AI 審查指令（第 5 次：Wiki，第 6 篇 mrs-tiggy-winkle ＋ 今天補的原文）

你是這個 Wiki 的**審查者**，不是撰寫者。你沒有參與撰寫，請獨立判斷。

## 背景（只為了讓你知道範圍）
- 這次新增第 6 篇 mrs-tiggy-winkle，並更新了跟它相關的舊頁。
- 另外，5 篇舊故事頁今天補了很多「原文：」子條列（每條中文摘要下面附一句英文原文），也新增了一些段落的摘要。

## 你可以讀的檔案（只讀這些）
- `AGENTS.md`：了解規則（出處格式、推論標示、跨篇認定、矛盾處理）。其中的 ingest 流程與你無關，不要執行。
- `wiki/sources.md`：短 ID 對照
- `wiki/books/potter/` 底下的頁面，**重點範圍見下方**
- `raw/potter/` 裡這 6 篇原文：peter-rabbit、benjamin-bunny、flopsy-bunnies、mr-tod、mrs-tittlemouse、mrs-tiggy-winkle（段落以 ¶ 編號；〔獻詞〕〔歌謠〕等是腳本加的標記，不是原文）

## 不要讀
- `wiki/log.md`、`notes/`、`reports/`、`reviews/` 裡的其他檔案、`slides/`：那是撰寫者的紀錄，會影響你的判斷。

## 檢查範圍
A. 第 6 篇新頁（每一條都要看）
- `stories/mrs-tiggy-winkle.md`
- `characters/lucie.md`、`characters/mrs-tiggy-winkle-character.md`
- `places/little-town.md`、`places/mrs-tiggy-winkle-kitchen.md`
- `vocabulary/pinny.md`、`stile.md`、`prickles.md`、`starch.md`、`washerwoman.md`、`hedgehog.md`

B. 因第 6 篇而更新的舊頁（只看和 mrs-tiggy-winkle 有關的條列）
- `characters/peter.md`、`characters/benjamin-bunny-character.md`、`characters/mrs-rabbit.md`
- `vocabulary/onions.md`、`basket.md`、`frightened.md`
- `potter-overview.md`

C. 5 篇舊故事頁的「原文：」子條列（`stories/` 裡 peter-rabbit、benjamin-bunny、flopsy-bunnies、mr-tod、mrs-tittlemouse）
- 看每條中文摘要和它下面的「原文：」是不是講同一件事。
- 量很多，做不完可以抽查，但請寫清楚檢查了哪幾篇、大約幾條。

## 腳本已經檢查過（你不用再查）
格式、英文引句逐字存在於所標段落、段落存在、連結、孤兒頁、目錄、故事頁每條都有英文原句、其他頁引用的段落故事頁都有。

## 請只檢查腳本做不到的
1. **忠實度**：每一條中文，是否真的被它標的 `[src: 短ID ¶段落]` 支持？有沒有說太滿、翻錯、張冠李戴？
2. **推論標示**：有沒有把推論、比較、跨篇認定寫成事實卻沒標「（推論）」？標了的，有沒有寫出根據？
3. **中英一致**：中文和下面的「原文：」英文是不是講同一件事？英文有沒有只支持中文的一部分？
4. **一致性**：頁面之間的說法是否一致，以 raw/ 原文為準。
5. **外部知識**：有沒有寫 raw/ 原文裡沒有的知識（例如字源、作者生平）。單字頁的中文翻譯本身不算。
6. **缺頁與缺連結**：第 6 篇原文中重要但還沒建頁的角色或地點；應該互連卻沒有 `[[連結]]` 的頁面。

## 規則
- **不要修改任何 wiki 或 raw 檔案**，也不要執行 git。
- 你唯一可以寫的檔案是 `reviews/review-5.md`。

## 輸出格式：寫到 `reviews/review-5.md`
```
# 審查報告 5
- 審查範圍：A 檢查了 N 頁；B 檢查了 N 頁；C 檢查了哪幾篇、約 M 條；未檢查：（列出或寫「無」）

## 問題清單
| # | 頁面 | 原句（節錄） | 問題類型 | 原文實際寫什麼（附 ¶） | 建議修正 | 嚴重度 |
|---|---|---|---|---|---|---|

問題類型：忠實度 / 推論未標 / 中英不一致 / 不一致 / 外部知識 / 缺頁 / 缺連結
嚴重度：高（說法錯誤）/ 中（說太滿、推論未標、中英講不同件事）/ 低（缺連結、可改進）

## 整體觀察
（3-5 點）
```
