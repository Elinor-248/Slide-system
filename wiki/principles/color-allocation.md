---
type: principle
summary: 配色分配與背景：強調色只給最想讓觀眾先看到的元素；三色角色；商業簡報用白底
maturity: usable
updated: 2026-11-29
---
# 配色分配與背景（color-allocation）

> 顏色、色碼以 brand.yaml 為準；本頁只記「顏色怎麼分配」。

> 情境「設計通則」：使用者指示 2026-11-24，設計文章的建議不分商業／教學簡報，合併計次。

## 原則
- [觀察｜設計通則] 專業感來自克制：顏色少、用法一致 — sources/2026-11-24-deckary-design-guide（來源說明）
- [觀察｜設計通則] 強調色是用來引導第一眼的 — sources/2026-11-24-deckary-design-guide「3-Color Rule」（來源說明）
- [確認｜設計通則] 強調色用在越多地方就越無效 — 使用者確認 2026-11-29（原為推論；相關來源：sources/2026-11-24-deckary-design-guide「3-Color Rule」、sources/2026-11-24-artofslide-arms-race「問題解析」，兩者都沒有直接寫這句）

## 規則
- [確認｜全部] 同一組重複出現的強調標記（編號、時間標籤、打勾、組名等）：每項同等重要時，整組算一個焦點，可全部用強調色；其中一項特別重要時，重複標記改用灰階，強調色只給那一項 — 使用者指示 2026-11-29
- [確認｜全部] 白色圖示可以放在強調色底上，但底色改用 accent_text（加深橘），不用 accent — 使用者指示 2026-11-29（與 brand.yaml v1.4 pairings 一致）
- [候選｜設計通則] 強調色只用在最想讓觀眾先看到的元素（deckary：每頁一個；與 brand.yaml focal_points_max: 1、accent_area_max 10% 一致） — sources/2026-11-24-deckary-design-guide「3-Color Rule」、sources/2026-11-24-artofslide-arms-race fig-04（全頁只有重點欄有底色）、sources/2026-11-24-scalar-presentation-matters（品牌色當點綴）
- [觀察｜設計通則] 顏色分三個角色：主色（標題、主視覺）、輔色（副標、輔助圖表）、強調色；品牌色超過 5 個時只挑 3 個 — sources/2026-11-24-deckary-design-guide（品牌對應：主色＝heading、輔色＝text、強調色＝accent／accent_text；與 brand.yaml 一致）
- [觀察｜設計通則] 不要只靠紅、綠區分資訊（約 8% 男性紅綠色盲），要搭配形狀或文字 — sources/2026-11-24-deckary-design-guide
- [觀察｜設計通則] 背景用純白或近白；深色背景只用於主題演講，不適合印出或分享 — sources/2026-11-24-deckary-design-guide（品牌對應：內容頁只用 background #FFFFFF，「近白」不在品牌色內；封面例外為 accent）
- [觀察｜設計通則] 文字不直接壓在圖片上；要壓時在文字下加 70–80% 不透明度的色塊（明示） — sources/2026-11-24-deckary-design-guide
- [淘汰] ~~[觀察｜設計通則] 文字對比度：內文至少 4.5:1、大標題至少 3:1（明示） — sources/2026-11-24-deckary-design-guide fig-03~~ — 由 H5 取代：24pt 以上 ≥3:1、24pt 以下 ≥4.5:1（brand.yaml 回補 2026-11-29）
- [觀察｜設計通則] 品牌色當點綴；負面內容可用灰階，只在正面內容用品牌色 — sources/2026-11-24-scalar-presentation-matters

## 用到的版面
- [[layouts/side-by-side-contrast]]：提案、做法評估的正負區分，教學正誤示意的灰階標記，錯誤示意圖的 brand.yaml 例外
- [[layouts/key-message]]：重點句用強調色

## 範例
- [[sources/2026-11-24-artofslide-arms-race]] fig-05 — Before 用 4 種以上填色；After 只剩重點欄一處底色
