---
type: component
summary: 項目旁的圖示與標記：列點頁的內容圖示（加分項），對比頁的極性標記（區分陣營）
maturity: usable
updated: 2026-11-29
---
# 圖示與標記（icon-marker）

## 用途
這個元件有兩種用途，判斷條件不同：
- **內容圖示**：在列點、步驟、時間軸等版面，用來代表項目主題，幫讀者快速理解內容 → 一律是加分項，不是必要
- **極性標記**：在對比頁，用來表示項目屬於哪一組（優點／缺點） → 每項都要有

## 做法
- 內容圖示：
  - 每項一個，風格統一（同一套線條或實心圖示）
  - 橫條列表放在橫條左端或右端；直式卡片放在卡片底部
- 極性標記：
  - 每項前一個，顏色跟該組一致
  - 形式可以是極性圖示（勾、叉、驚嘆號）或單純的組色圓點
  - 品牌配色（提案、做法評估）：正面用強調色＋打勾，負面用灰階＋叉叉（確認，使用者指示 2026-11-29）
  - 教學正誤示意：打勾、叉叉、組名一律灰階，見 [[layouts/side-by-side-contrast]]（確認，使用者指示 2026-11-29）

## 變體
- 單獨圖示，放在色塊方塊內 — [[sources/2026-11-24-list-template-pack]] 3d4b
- 實心圓形底＋白色線條圖示 — [[sources/2026-11-24-three-cards-icons]]、[[sources/2026-11-24-pros-cons-banners]]
- 組色小圓點 — [[sources/2026-11-24-dos-donts-cards]]

## 規則
- [確認｜全部] 白色圖示可以放在強調色底上，但底色用 accent_text（加深橘），不用 accent — 使用者指示 2026-11-29
- [確認｜全部] 內容圖示一律是加分項，不是必要元素；用來幫讀者快速理解內容 — 使用者指示 2026-11-24（原為列點陳述頁，同日擴大為所有版面）
- [候選｜通用範本] 對比頁每個項目前都有一個組色標記（圖示或圓點） — sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-dos-donts-cards p.1、sources/2026-11-24-pros-cons-banners p.1
- [候選｜通用範本] 直式卡片的內容圖示放在卡片底部 — sources/2026-11-24-list-template-pack ed40、sources/2026-11-24-three-cards-icons p.1
- [觀察｜通用範本] 對比頁正面項目用打勾圖示；負面用驚嘆號或叉叉，來源不一致 — sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-pros-cons-banners p.1
- [觀察｜通用範本] 圖示放在實心圓形底裡 — sources/2026-11-24-three-cards-icons p.1、sources/2026-11-24-pros-cons-banners p.1、sources/2026-11-24-dos-donts-cards p.1（組名圖示）；反例：sources/2026-11-24-list-template-pack 無圓形底（品牌對應：白色圖示要放在實心圓上時，圓用 accent_text，不用 accent；或改 block 圓底＋accent／heading 圖示，見 [[principles/color-allocation]] 確認規則）

- [候選｜設計通則] 同一組圖示風格統一（線條或實心擇一，不混用）、尺寸一致 — sources/2026-11-24-deckary-design-guide、sources/2026-11-24-scalar-presentation-matters fig-16
- [觀察｜設計通則] 圖示尺寸約 48–64px（明示） — sources/2026-11-24-deckary-design-guide

## 常見錯誤
- 為了湊齊而硬加意義不明的圖示：圖示的目的是幫助理解，不是必要元素（依使用者指示 2026-11-24 推論）

## 用到的版面
- [[layouts/parallel-cards]]
- [[layouts/side-by-side-contrast]]
- [[layouts/timeline]]（圖示出現在 3/5 來源，非必要）
- [[layouts/step-flow]]（範本中每步都有圖示，但依確認規則仍為加分項）
- [[layouts/comparison-table]]（儲存格的有／無符號：實心打勾 vs 細叉叉）

## 範例
- [[sources/2026-11-24-three-cards-icons]] p.1 — 內容圖示
- [[sources/2026-11-24-pros-cons-banners]] p.1 — 極性標記
