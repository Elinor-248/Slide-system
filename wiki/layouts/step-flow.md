---
type: layout
summary: 步驟流程：有先後順序的步驟或階段，等寬橫排，步驟之間用方向符號連接
maturity: usable
semantic_relation: sequence
item_count: {min: 3, max: 5}
updated: 2026-11-24
---
# 步驟流程（step-flow）

> item_count 為目前來源觀察到的步驟數範圍，不是上限。

## 適用內容
- 有先後順序的步驟或階段，例如導入流程、工作方法、專案階段（使用者指示 2026-11-24：用於展示步驟、階段）
- 每步有名稱＋說明，不需要標示具體日期

## 不適用
- 事件有年份或日期、需要放在時間軸上 → [[layouts/timeline]]
- 項目之間沒有先後順序（即使有編號）→ [[layouts/parallel-cards]]

## 結構
- 步驟由左至右等寬排列
- 步驟之間有指向右的方向符號（箭頭），這是和列點陳述最主要的差別
- 每步有編號、步驟名稱、說明；圖示是加分項（見 [[components/icon-marker]]）
- 說明用列點

## 變體
- 卡片＋三角箭頭：白卡左上缺角放大編號，卡內圖示，名稱與說明在卡外下方 — [[sources/2026-11-24-steps-onboarding-jp]]
- 色條標頭＋箭頭虛點：圖示圓在上，色條寫「01 名稱」，白卡內列點 — [[sources/2026-11-24-steps-business-process]]
- 箭頭分隔線：無卡片，直立分隔線中段折成「>」，超大編號＋名稱並排 — [[sources/2026-11-24-steps-chevron-dividers]]

## 規則
- [確認｜步驟、階段頁，簡報類型未指定] 展示步驟、階段時使用本版面 — 使用者指示 2026-11-24
- [候選｜通用範本] 步驟由左至右等寬排列 — sources/2026-11-24-steps-business-process p.1、sources/2026-11-24-steps-chevron-dividers p.1（網頁情境也相同：steps-onboarding-jp）
- [候選｜通用範本] 步驟之間有指向右的方向符號 — sources/2026-11-24-steps-business-process p.1（圓形箭頭＋虛點）、sources/2026-11-24-steps-chevron-dividers p.1（分隔線折成 >）（網頁情境：steps-onboarding-jp 實心三角）
- [確認｜全部] 圖示一律是加分項，不是必要元素 — 使用者指示 2026-11-24
- [候選｜通用範本] 每步有編號 — sources/2026-11-24-steps-business-process p.1、sources/2026-11-24-steps-chevron-dividers p.1（網頁情境也相同）
- [淘汰] ~~[候選｜通用範本] 每步有圖示~~ — 被「圖示一律是加分項」（確認｜全部，使用者指示 2026-11-24）取代
- [候選｜通用範本] 每步有粗體步驟名稱＋說明 — sources/2026-11-24-steps-business-process p.1、sources/2026-11-24-steps-chevron-dividers p.1（網頁情境也相同）
- [候選｜通用範本] 說明用列點 — sources/2026-11-24-steps-business-process p.1、sources/2026-11-24-steps-chevron-dividers p.1（網頁情境用段落：steps-onboarding-jp）
- [觀察｜通用範本] 編號字級大於步驟名稱 — sources/2026-11-24-steps-chevron-dividers p.1（約 3 倍，估計）；反例：sources/2026-11-24-steps-business-process 同字級（網頁情境支持：steps-onboarding-jp）
- [觀察｜通用範本] 不用卡片，以直立分隔線分欄，箭頭做進分隔線 — sources/2026-11-24-steps-chevron-dividers p.1
- [觀察｜網頁服務說明] 步驟說明附上所需時間或責任歸屬（※） — sources/2026-11-24-steps-onboarding-jp p.1

## 文字上限
> 依 brand.yaml text_capacity 推算（估計）：全寬每行 30 字（內文 28pt）／36 字（24pt）；半寬 14／17 字；標題下可用 9／10 行。小標 30pt 約為 28pt 字數的 0.93 倍，標題 42pt 約 0.67 倍。
- 步驟之間要留箭頭寬度（約 1.5 字）：
  - 3 步：每行約 8 字（28pt）／10 字（24pt）；名稱約 8 字；說明約 40 字（28pt）／50 字（24pt）
  - 4 步：每行約 6 字（28pt）／7 字（24pt）；名稱約 6 字；說明約 30 字（28pt）／35 字（24pt）
  - 5 步：28pt 每行只有約 4 字，不可行；24pt 每行約 5 字，說明約 25 字
- 建議 4 步以內；5 步需 24pt 且說明極短

## 常見錯誤
- 有先後順序卻沒有方向符號，觀眾會讀成並列（推論，依本頁結構規則）

## 代表範例（最多 3 個）
- [[sources/2026-11-24-steps-chevron-dividers]] p.1 — 可直接套用
- [[sources/2026-11-24-steps-business-process]] p.1 — 需調整（多色相 → accent＋灰階）
- [[sources/2026-11-24-steps-onboarding-jp]] p.1 — 網頁，需調整（底色、插畫圖示）
