# 第二次執行紀錄（用改版後的 graph 跑 mrs-tiggy-winkle）

目的：第一次執行時 graph 一邊跑一邊改，規則是照前五篇的錯訂出來的。這次用改好的 graph 跑一篇沒跑過的故事，看錯誤是不是在比較前面的關卡被擋下。
限制：只有一篇，樣本很小，結果只能說「這次」，不能說「證明一定比較好」。

## 跑之前改了什麼（2026-11-29）
- lint 加第 7 項「故事頁每條都有英文原句」、第 8 項「其他頁引用的段落故事頁都有」（log.md 2026-11-29 兩筆 fix）。
- AGENTS.md 進度、topic-slides.md 的 graph 與現況對齊。

## 第一次執行的基準（來源：wiki/log.md、reviews/review-1.md）
| 節點 | 第一次 | 來源 |
|---|---|---|
| lint（每篇 ingest 後） | peter-rabbit 2 輪（格式 1、log 範例 1）；benjamin-bunny 1 輪；flopsy-bunnies＋mr-tod 2 輪（出處排序 1）；mrs-tittlemouse 2 輪（出處排序 1，同類第 2 次） | log.md ingest、lint 各筆 |
| 自我重讀 | benjamin-bunny 1 處、flopsy＋mr-tod 3 處、mrs-tittlemouse 2 處（都是推論沒標或說太滿） | log.md |
| 新對話審查 1（Wiki，4 篇） | 37 個問題：忠實度 16、推論未標 11、缺連結 5、不一致 3、缺頁 2 | reviews/review-1.md、log.md |
| 階段二退回 Wiki 補英文 | 3 次（簡報第 1 版、審查 2、審查 3） | log.md |

## 比較項目（跑之前先定好）
1. 每一關跑了幾輪才通過。
2. 每一關抓到幾個問題、哪一類（審查用審查 1 的五類：忠實度、推論未標、缺連結、不一致、缺頁）。
3. 同一類錯，這次在哪一關被抓到；特別看「Wiki 缺英文原句」是否在 lint 就擋下、階段二是否還要退回 Wiki。
4. 跨篇認定（Peter、Benjamin 是否同一隻）有沒有依規則標推論。

## 執行紀錄
（每一關跑完記一筆）

### 1. 讀原文（plan_reading.py）
- 腳本判定 62 段 > 60，分 2 段讀。我在對話中事先說錯「不用分段讀」，腳本擋下。（「做完了由腳本決定」的例子）

### 2. ingest（LLM）＋ lint（腳本）
- lint 第 1 輪全過（84 頁、1276 個出處、502 個英文引句）。第一次執行 5 次 ingest 中有 3 次第 1 輪失敗（格式、出處排序）。
- 新規則第 7、8 項：寫頁時就照規則每條附原文，第 1 輪即通過，沒有出現「缺英文」。
- 跨篇認定 3 處都有標（推論）：Peter、Benjamin 是否同一隻；紅手帕是否同一條；「主角是人類，和前五篇不同」。
- 自我重讀修正 3 處（lint 抓不到）：外部知識 1（pinny 字源）、翻譯過度 1（stile）、狀態檔過時 1（sources.md）。
- 新發現：sources.md 狀態欄過時，和 AGENTS.md 第 12 節同一類，沒有關卡檢查 → 候選改進：lint 檢查「stories/ 有頁的篇章，sources.md 狀態要是 ingest」。
