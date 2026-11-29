---
type: layout
summary: 比較表格：多個對象用同一組屬性逐格比較（競品比較、方案比較），欄為對象、列為屬性
maturity: usable
semantic_relation: contrast
item_count: {min: 5, max: 9}
updated: 2026-11-24
---
# 比較表格（comparison-table）

> item_count 指「比較對象（欄）」的數量；目前來源 5–9 欄，屬性（列）8–10 列。
> 情境「比較表格」：使用者指示 2026-11-24，比較表格的做法不分簡報或網頁，來源情境合併計算。

## 適用內容
- 比較競品（使用者指示 2026-11-24）
- 判斷條件：多個對象有**同一組屬性**、可以逐格對應 → 本版面

## 不適用
- 各對象的特點沒有完整對應、屬性不共用 → [[layouts/parallel-cards]]
- 只有一個提案或做法的利弊 → [[layouts/side-by-side-contrast]]

## 結構
- 欄＝比較對象，列＝屬性；列標題靠左
- 表頭以 logo／圖示開頭，搭配名稱和一項補充資訊（例如用戶數、價格）
- 有／無用符號表示：「有」用強調色打勾（實心圓底時：accent_text 底＋白色勾）；「無」的樣式來源不一致
- 所有打勾同等重要時整組算一個焦點；要凸顯某一欄（例如自家）時，其他欄的打勾改灰階，見 [[principles/color-allocation]] 焦點確認規則
- 數值或短文字可以和符號混用；例外用符號＋表下註解
- 格線細，不用粗框格

## 變體
- 自家突出表：自家放第一欄並以整欄色帶突出，其餘為競品 — [[sources/2026-11-24-competitor-table-pitch]]（使用者表示不是她的做法，不作為預設）
- 方案階梯表：方案由低到高排列，沒有突出欄，打勾數往右遞增 — [[sources/2026-11-24-pricing-table-web]]

## 規則
- [確認｜競品比較] 比較競品時使用比較表格 — 使用者指示 2026-11-24
- [確認｜比較表格] 對象之間屬性相同、可逐格比較才用表格；特點沒有完整對應時改用列點陳述 — 使用者指示 2026-11-24
- [候選｜比較表格] 欄＝比較對象，列＝屬性；列標題靠左 — sources/2026-11-24-competitor-table-pitch p.1、sources/2026-11-24-pricing-table-web p.1、sources/2026-11-24-scalar-presentation-matters fig-17（列標題非粗體）
- [候選｜比較表格] 表頭以 logo／圖示開頭，搭配名稱和一項補充資訊（用戶數、價格）；順序兩來源不同 — sources/2026-11-24-competitor-table-pitch p.1（logo → 用戶數 → 名稱）、sources/2026-11-24-pricing-table-web p.1（圖示 → 名稱 → 價格）；sources/2026-11-24-scalar-presentation-matters fig-17 只有 logo（品牌對應：補充資訊也是內文，需 ≥24pt（H3））
- [候選｜比較表格] 「有」用實心彩色圓形打勾 — sources/2026-11-24-competitor-table-pitch p.1、sources/2026-11-24-pricing-table-web p.1、sources/2026-11-24-scalar-presentation-matters fig-17
- [觀察｜比較表格] 「無」用細小中性色叉叉，視覺重量集中在打勾 — 支持：competitor-table-pitch、pricing-table-web；反例：sources/2026-11-24-scalar-presentation-matters fig-17 用紅色實心圓叉叉（2026-11-24 由候選拆出並降為觀察）
- [候選｜比較表格] 儲存格可混用符號與短文字或數值（例如 Medium、100 MB） — sources/2026-11-24-pricing-table-web p.1、sources/2026-11-24-scalar-presentation-matters fig-17
- [候選｜比較表格] 例外或部分支援用符號（第三種圖示或 *、**）標出，並在表下加註解 — sources/2026-11-24-competitor-table-pitch p.1、sources/2026-11-24-scalar-presentation-matters fig-17
- [候選｜比較表格] 格線細，不用粗框格 — sources/2026-11-24-competitor-table-pitch p.1（細實線，表頭下一條粗線）、sources/2026-11-24-pricing-table-web p.1（細虛線）、sources/2026-11-24-scalar-presentation-matters fig-17（細實線）
- [觀察｜比較表格] 自家放第一欄，以整欄淡色色帶＋較大的 logo 突出 — sources/2026-11-24-competitor-table-pitch p.1（使用者表示不是她的做法 2026-11-24，不作為預設）
- [觀察｜比較表格] 表頭下方一條粗線，其餘格線很細 — sources/2026-11-24-competitor-table-pitch p.1
- [觀察｜比較表格] 數量差異用粗體數值，有／無差異用符號；數值列在上、符號列在下 — sources/2026-11-24-pricing-table-web p.1
- [淘汰] ~~[觀察｜比較表格] 列標題分兩層：粗體屬性名＋灰色小字副說明 — sources/2026-11-24-pricing-table-web p.1~~ — 違反 H3：副說明為小於 24pt 的內文；caption 只能用於資料來源與註記（brand.yaml 回補 2026-11-29）

## 文字上限
> 依 brand.yaml text_capacity 推算（估計）：全寬每行 30 字（內文 28pt）／36 字（24pt）；半寬 14／17 字；標題下可用 9／10 行。小標 30pt 約為 28pt 字數的 0.93 倍，標題 42pt 約 0.67 倍。
- 表格文字都是內文，最小 24pt（H3）；以 24pt 計，每列約 36 字寬
- 列標題欄：約 8 字
- 比較對象（欄）上限：
  - 儲存格以符號為主：約 7 個對象（每欄約 4 字寬）
  - 儲存格以短文字為主：約 4 個對象（每格約 7 字）
- 屬性（列）上限：約 7–8 列（標題下 10 行，扣掉表頭 2 行）
- 超過上限 → 拆成兩頁或刪減屬性。competitor-table-pitch 的 9 欄 × 10 列在品牌字級下放不下

## 常見錯誤
- 對象的特點沒有完整對應，卻硬塞進表格，造成大量空格或勉強對應（依使用者指示 2026-11-24 推論）

## 代表範例（最多 3 個）
- [[sources/2026-11-24-competitor-table-pitch]] p.1 — 需調整（陰影、色帶出血、欄列數超過字級上限）
- [[sources/2026-11-24-pricing-table-web]] p.1 — 網頁定價表，底列 Sign up 不移植；需調整（陰影、小字副說明）
- [[sources/2026-11-24-scalar-presentation-matters]] fig-17 — 圖庫比較表（教學文章配圖），需調整（綠／紅符號）
