---
type: principle
summary: 對齊與網格：所有元素貼齊共同邊界或網格；教學簡報範例用 4×3 模組網格
maturity: usable
updated: 2026-11-29
---
# 對齊與網格（alignment-grid）

> 情境「設計通則」：使用者指示 2026-11-24，設計文章的建議不分商業／教學簡報，合併計次。

## 原則
- [確認｜設計通則] 元素差幾個像素沒對齊，觀眾會下意識覺得亂 — 使用者確認 2026-11-29；sources/2026-11-24-deckary-design-guide「Alignment」（來源說明）
- [候選｜設計通則] 把畫面想成有格線的方格紙，元素依格線對齊 — sources/2026-11-24-deckary-design-guide「Alignment」（invisible grid）、sources/2026-11-24-newslens-modular-slides「面：對齊」、sources/2026-11-24-scalar-presentation-matters「Alignment」
- [觀察｜設計通則] 網格固定邊界與欄寬，同一網格可以換出不同版面，各頁仍然一致 — sources/2026-11-24-scalar-presentation-matters fig-02–04（「各頁仍然一致」為推論）

## 規則
- [候選｜設計通則] 所有元素貼齊共同邊界或網格，不憑目測擺放 — sources/2026-11-24-deckary-design-guide「Alignment」、sources/2026-11-24-newslens-modular-slides「面：對齊」、sources/2026-11-24-scalar-presentation-matters「Alignment」fig-01–04
- [觀察｜設計通則] 先決定左、右、上邊界，所有元素貼齊這三條線 — sources/2026-11-24-deckary-design-guide
- [觀察｜設計通則] 標題左緣與內文左緣在同一條直線 — sources/2026-11-24-newslens-modular-slides fig-05
- [淘汰] ~~[觀察｜設計通則] 16:9 投影片用 4 欄 × 3 列模組網格，邊界 0.75 吋、欄間距 0.35 吋（明示） — sources/2026-11-24-scalar-presentation-matters fig-02–04~~ — 邊界與 brand.yaml page_margin 48pt（約 0.67 吋）不同，H6 優先；4×3 網格的分欄做法仍見下一條（brand.yaml 回補 2026-11-29）
- [觀察｜設計通則] 同一網格做不同頁型（開場、內容、總結），只換元素佔幾欄幾列 — sources/2026-11-24-scalar-presentation-matters fig-02–04
- [觀察｜設計通則] 跨欄並列時，各欄的圖示、小標對齊同一條基線 — sources/2026-11-24-scalar-presentation-matters fig-02

## 用到的版面
- [[layouts/parallel-cards]]、[[layouts/visual-text-split]]、[[layouts/step-flow]]（等寬分欄都依賴網格）

## 範例
- [[sources/2026-11-24-scalar-presentation-matters]] fig-02／03／04 — 同一 4×3 網格的三種版面
