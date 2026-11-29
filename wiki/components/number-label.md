---
type: component
summary: 項目編號標籤：列點頁用來指稱項目（不代表順序）；步驟頁用來表示先後順序
maturity: usable
updated: 2026-11-24
---
# 編號標籤（number-label）

## 用途
- 列點陳述頁：每個項目的識別標籤，讓講者和觀眾可以說「第 2 點」，不代表先後順序
- 步驟流程頁：表示先後順序，搭配步驟之間的方向箭頭使用（[[layouts/step-flow]]）
- 判斷是否有順序看的是有沒有方向箭頭，不是有沒有編號（推論：依使用者「列點有編號也不是流程」的指示，以及 step-flow 3/3 來源都有方向符號）

## 做法
- 兩位數格式：01、02、03…
- 字級明顯大於項目標題（範本中約 2 倍，估計）
- 編號是項目中最醒目的元素，讓視線可以只沿編號掃過整組

## 變體
- 橫條列表：獨立的編號方塊，夾在圖示方塊和文字區之間 — [[sources/2026-11-24-list-template-pack]] 3d4b
- 橫條列表：左端斜切色塊標籤，大字編號＋小字標註 — [[sources/2026-11-24-list-template-pack]] 13df
- 直式卡片：卡片外上方，編號 → 細短橫線 → 小標 — [[sources/2026-11-24-list-template-pack]] ed40
- 直式卡片：卡片內頂端，編號在標題上方 — [[sources/2026-11-24-three-cards-icons]]
- 直式並列：大號淡灰數字疊在圖示後方 — [[sources/2026-11-24-scalar-presentation-matters]] fig-06

## 規則
- [確認｜列點陳述頁，簡報類型未指定] 編號是每個項目的必要元素 — 使用者指示 2026-11-24
- [確認｜列點陳述頁，簡報類型未指定] 有編號不代表是流程，列點陳述仍屬並列 — 使用者指示 2026-11-24
- [候選｜通用範本] 用兩位數編號，字級明顯大於項目標題 — sources/2026-11-24-list-template-pack 3d4b、13df、ed40；sources/2026-11-24-three-cards-icons p.1
- [淘汰] ~~[觀察｜設計通則] 編號用大號淡灰色，疊在圖示後方當背景層 — sources/2026-11-24-scalar-presentation-matters fig-06~~ — 違反 H5：淡灰（block）字在白底對比約 1.26，低於 3:1（brand.yaml 回補 2026-11-29）
- [觀察｜通用範本] 編號旁加「STEP」字樣 — sources/2026-11-24-list-template-pack 13df（列點陳述不適用，見常見錯誤）

## 常見錯誤
- 在列點陳述頁的編號旁加「STEP」「步驟」等字樣，會讓觀眾誤以為有先後順序（推論，依使用者「列點不是流程」的指示）

## 用到的版面
- [[layouts/parallel-cards]]
- [[layouts/step-flow]]（範本中編號有一位數 1、2、3，也有兩位數 01）

## 範例
- [[sources/2026-11-24-list-template-pack]] 3d4b、ed40
- [[sources/2026-11-24-three-cards-icons]] p.1
