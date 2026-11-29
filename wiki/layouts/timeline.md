---
type: layout
summary: 時間軸：事件依時間釘在一條橫向軸上，上下交錯排列；分等距、比例刻度、進度三型
maturity: usable
semantic_relation: sequence
item_count: {min: 5, max: 7}
updated: 2026-11-24
---
# 時間軸（timeline）

> 用於 Milestone／Timeline 頁。和 [[layouts/step-flow]] 同屬「順序」，但這頁的順序是**時間點**，不是操作步驟。
> item_count 為目前來源觀察到的事件數範圍，不是上限。

## 適用內容
- 依時間發生的事件、里程碑，每個事件有年份或日期＋說明（階段名稱可搭配年份軸使用，如 B 型）
- 選哪一型（使用者確認的分類）：
  - 重點是先後順序，時間間隔長短不重要 → A 等距里程碑軸
  - 時間間隔本身有意義（例如哪些階段擠在同一年）→ B 比例刻度軸
  - 要表達「現在走到哪」（專案進度、路線圖）→ C 進度軸

## 不適用
- 沒有年份或日期的步驟、階段（只有階段名稱）→ [[layouts/step-flow]]
- 沒有先後順序的列點 → [[layouts/parallel-cards]]

## 結構
- 一條橫向時間軸，由左至右代表時間往後
- 事件在軸的上下兩側交錯排列（奇數在上、偶數在下）
- 每個事件在軸上有一個節點標記
- 時間標籤（年份或階段名）是每個事件最醒目的文字
- A、C 型：事件等距；B 型：事件依實際時間落點，間距不均

## 變體
- A 等距：波浪曲線軸＋尾端箭頭，節點短柄連到圓形圖示 — [[sources/2026-11-24-timeline-wave]]
- A 等距：分段色條軸，年份與圖示分到軸的兩側 — [[sources/2026-11-24-timeline-icon-stems]]
- A 等距：分段細線軸，大字年份壓在軸上，事件以旗形直線拉出 — [[sources/2026-11-24-timeline-flag-years]]
- B 比例刻度：一排逐年刻度格當軸，事件以虛線引線釘在實際年份上 — [[sources/2026-11-24-timeline-year-scale]]
- C 進度：已過段實心、未來段淡灰，節點實心／空心區分 — [[sources/2026-11-24-timeline-progress-bar]]

## 規則
- [確認｜Milestone／Timeline 頁，簡報類型未指定] 依傳達目的分三型：A 等距（順序）、B 比例刻度（時間距離有意義）、C 進度（現在位置） — 使用者確認 AI 分類 2026-11-24
- [候選｜通用範本] 時間軸橫放，由左至右代表時間往後 — sources/2026-11-24-timeline-progress-bar、timeline-wave、timeline-year-scale、timeline-icon-stems、timeline-flag-years（皆 p.1）
- [候選｜通用範本] 事件在軸的上下兩側交錯排列 — 同上 5 份來源
- [候選｜通用範本] 每個事件在軸上有一個節點標記（圓點、三角指標或旗形轉角） — 同上 5 份來源
- [候選｜通用範本] 時間標籤（年份或階段名）是每個事件最醒目的文字，字級最大或加強調色 — 同上 5 份來源（品牌對應：強調色文字用 accent_text；每個事件同等重要時整組算一個焦點，有一個特別重要時其他改灰階，見 [[principles/color-allocation]] 焦點確認規則）
- [觀察｜通用範本] 事件內容依序為「時間標籤 → 粗體短標題 → 說明」 — 支持：timeline-progress-bar、timeline-wave、timeline-flag-years；反例：timeline-icon-stems、timeline-year-scale 無短標題
- [觀察｜通用範本] 事件文字用細線（直柄或虛線引線）連到軸上的節點 — 支持：timeline-wave、timeline-year-scale、timeline-icon-stems、timeline-flag-years；反例：timeline-progress-bar 只靠位置對應
- [觀察｜通用範本] 圖示出現在 3/5 來源，非必要 — timeline-wave、timeline-icon-stems、timeline-flag-years 有；timeline-progress-bar、timeline-year-scale 無（與 [[components/icon-marker]]「圖示是加分項」一致）
- [觀察｜通用範本] C 進度軸：已過去的軸段與節點用實心，未來段用淡灰、節點空心 — sources/2026-11-24-timeline-progress-bar p.1（品牌對應：已過去 accent、未來 block）
- [觀察｜通用範本] B 比例刻度軸：起點與終點的刻度格和事件標題加強調 — sources/2026-11-24-timeline-year-scale p.1
- [觀察｜通用範本] 最外側的事件文字往畫面內側對齊，避免超出畫面 — sources/2026-11-24-timeline-year-scale p.1
- [觀察｜通用範本] 軸尾加箭頭，暗示時間延續 — sources/2026-11-24-timeline-wave p.1
- [淘汰] ~~[觀察｜通用範本] 時間軸位在畫面高度約 53–55%，軸寬約佔畫面 90% 以上或出血（估計） — timeline-progress-bar、timeline-year-scale、timeline-flag-years~~ — 「出血」違反 H6：所有元素不得超出 page_margin。軸寬上限為邊距內全寬（brand.yaml 回補 2026-11-29）

## 文字上限
> 依 brand.yaml text_capacity 推算（估計）：全寬每行 30 字（內文 28pt）／36 字（24pt）；半寬 14／17 字；標題下可用 9／10 行。小標 30pt 約為 28pt 字數的 0.93 倍，標題 42pt 約 0.67 倍。
- 事件上下交錯，每段文字可用約 2 個事件間距的寬度：
  - 5 個事件：每行約 12 字（28pt）／14 字（24pt）
  - 6 個事件：每行約 10 字（28pt）／12 字（24pt）
  - 7 個事件：每行約 8 字（28pt）／10 字（24pt）
- 軸上下各約 4 行：時間標籤 1 行＋小標 1 行＋說明 2 行
- 6 個事件時，說明約 20 字（28pt）／24 字（24pt）

## 常見錯誤
- （待收錄）

## 代表範例（最多 3 個）
- [[sources/2026-11-24-timeline-wave]] p.1 — A 等距，需調整（多色相）
- [[sources/2026-11-24-timeline-year-scale]] p.1 — B 比例刻度，需調整（漸層底）
- [[sources/2026-11-24-timeline-progress-bar]] p.1 — C 進度，需調整（軸出血、多色相）
