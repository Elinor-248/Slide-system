---
type: principle
summary: 視覺層級與降噪：用大小、粗細、顏色深淺排出閱讀順序；非重點弱化，強調手法只留給重點
maturity: usable
updated: 2026-11-29
---
# 視覺層級與降噪（visual-hierarchy）

> 情境「設計通則」：使用者指示 2026-11-24，設計文章的建議不分商業／教學簡報，合併計次。

## 原則
- [觀察｜設計通則] 觀眾第一眼看到的，要等於你希望他第一眼看到的 — sources/2026-11-24-newslens-modular-slides「一眼看出重點」（來源說明）
- [候選｜設計通則] 層級靠「差異」建立：大小、粗細、顏色深淺 — sources/2026-11-24-deckary-design-guide「Visual Hierarchy」、sources/2026-11-24-newslens-modular-slides「面：對比」、sources/2026-11-24-scalar-presentation-matters「Contrast」
- [觀察｜設計通則] 全部一樣大、一樣粗，就沒有重點 — 推論（由上一條反推，來源沒有直接寫）
- [候選｜設計通則] 降噪：弱化非重點，讓重點凸顯 — sources/2026-11-24-newslens-modular-slides「資訊降噪」、sources/2026-11-24-artofslide-arms-race「解決方法」
- [觀察｜設計通則] 先弱化非重點，再強化重點 — 推論（sources/2026-11-24-newslens-modular-slides 列出弱化、強化、兩者並用三種方式，沒有規定順序）
- [觀察｜設計通則] 最基礎的資訊越樸素，重點越不需要額外手法（避免設計元素的「軍備競賽」） — sources/2026-11-24-artofslide-arms-race「問題解析」（來源說明）

## 規則
- [候選｜設計通則] 標題是頁面最大、最粗的文字，其餘依層級遞減；層級用大小、粗細、顏色深淺的差異建立 — sources/2026-11-24-deckary-design-guide「Visual Hierarchy」、sources/2026-11-24-newslens-modular-slides「面：對比」fig-05、sources/2026-11-24-scalar-presentation-matters fig-05
- [候選｜設計通則] 非重點資訊弱化（灰色、細線、純文字、不加框），強調手法只留給重點 — sources/2026-11-24-artofslide-arms-race fig-04、sources/2026-11-24-newslens-modular-slides fig-03
- [觀察｜設計通則] 最基礎的資訊不加填色、圓角框等設計；否則較高層級只能用更強手法，最後重點沒有手法可凸顯 — sources/2026-11-24-artofslide-arms-race（來源說明）fig-02、fig-03
- [淘汰] ~~[觀察｜設計通則] 標題 28–36pt 粗體、內文 18–24pt，內文不低於 18pt（明示；brand.yaml 建立後以其字級為準） — sources/2026-11-24-deckary-design-guide~~ — 與 brand.yaml type_scale 不同（標題 42pt、小標 30pt、內文 28pt、最小 24pt），H3 優先（brand.yaml 回補 2026-11-29）
- [候選｜設計通則] 強調用粗體，不用底線或斜體 — sources/2026-11-24-deckary-design-guide、sources/2026-11-24-scalar-presentation-matters（粗體標示關鍵字）
- [觀察｜設計通則] 3 公尺外瞇眼看，仍讀得出標題和關鍵訊息 — sources/2026-11-24-deckary-design-guide
- [觀察｜設計通則] 圖表降噪：要強調的數列加粗上色，其他數列維持灰色細線 — sources/2026-11-24-newslens-modular-slides fig-03
- [觀察｜設計通則] 主標用最多手法（粗、大、大寫、周圍留白、顏色、小形狀），副標用部分，關鍵句用粗體＋淺灰底框，內文最簡 — sources/2026-11-24-scalar-presentation-matters fig-05（品牌對應：淺灰底＝block；block 上的 text 色字需 ≥24pt，見 forbidden_pairs）

## 用到的版面
- [[layouts/key-message]]：一頁一個重點，讓它最先被看到
- [[layouts/comparison-table]]：打勾醒目、叉叉淡化，是同一個降噪邏輯
- [[layouts/hierarchy-tree]]：分組標題 vs 項目

## 範例
- [[sources/2026-11-24-artofslide-arms-race]] fig-05 — Before／After：拿掉基礎資訊的填色框後，重點欄不用紅虛線框也最醒目
- [[sources/2026-11-24-newslens-modular-slides]] fig-03 — 折線圖：只強化一條線 vs 強化兩條線＋訊息式標題
