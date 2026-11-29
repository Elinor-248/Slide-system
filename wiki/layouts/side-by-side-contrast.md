---
type: layout
summary: 對比：兩組相反性質的項目（優缺點、Do/Don't、教學正誤示意、前後對照）分兩區並排比較
maturity: usable
semantic_relation: contrast
item_count: {min: 2, max: 2}
updated: 2026-11-29
---
# 對比分區（side-by-side-contrast）

> item_count 指「對比的組數」；目前來源都是 2 組。每組內的項目數另見「結構」。
> 檔名寫 side-by-side，但「上下分區」也收在這頁，屬於排列方向不同的變體。

## 適用內容
- 兩組性質相反的清單：優點／缺點、Do／Don't、正面／負面
- 教學用的正確／錯誤示範、改前／改後的比較（使用者指示 2026-11-29）
- 使用時機（優缺點）：闡述一個提案、評估一個做法的利弊（使用者指示 2026-11-24）

## 不適用
- 比較兩個以上方案各自的特點（例如方案 A／B／C）→ [[layouts/parallel-cards]]
- 多個對象屬性相同、可以逐格比較（例如競品比較）→ [[layouts/comparison-table]]
- 只有優點、沒有缺點（例如提案賣點）→ [[layouts/parallel-cards]]
- 優缺點數量差很多（例如 4 比 1）：原則上仍用本版面，依情況判斷

## 結構
- 正面組放在第一順位（左或上），負面組在後；前後對照例外：改前在左、改後在右
- 標記顏色依情境：提案、做法評估 → 正面強調色、負面灰階；教學正誤示意 → 兩組都用灰階，強調色只留在示意圖本身
- 兩組項目數相同，位置一一對齊
- 每個項目前有組色標記，後接文字（見 [[components/icon-marker]]）
- 目前來源每組 3–4 項（觀察自截圖，非硬規則）

## 變體
- 上下分區：上正面、下負面，左側放箭頭標頭，右側項目橫排 — [[sources/2026-11-24-pros-cons-arrows]]
- 左右雙卡片：兩張等寬卡片並排，頂端圓形圖示當組名，項目直排 — [[sources/2026-11-24-dos-donts-cards]]
- 教學正誤示意：左右兩區各放一張示意圖，組名與勾／叉用灰階（依規則段確認規則）
- 前後對照：左改前、右改後（依規則段確認規則）
- 左右欄＋中央連接線：頂端箭頭橫幅寫組名，項目為淺色底框，極性圖示排在靠中央的一側並以細線串起 — [[sources/2026-11-24-pros-cons-banners]]

## 規則
- [確認｜提案、做法評估] 正面組用強調色（accent 標記、accent_text 文字）＋打勾，負面組用灰階（heading／text）＋叉叉；以組名和圖示區分正負 — 使用者指示 2026-11-29（取代已淘汰的青綠／紅橘配色）
- [確認｜教學正誤示意] 教學用的正確、錯誤示範，標記（組名、打勾、叉叉）一律用灰階，強調色只留在示意圖本身 — 使用者指示 2026-11-29（與「正面組用強調色＋打勾」是情境差異，不是衝突：那條的情境是提案、做法評估）
- [確認｜前後對照] 改前改後的比較，改前放左邊、改後放右邊 — 使用者指示 2026-11-29（與候選「正面放在第一順位」是情境差異：那條的情境是通用範本）
- [確認｜錯誤示意圖] 只有標明「錯誤」或「改前」的示意圖可以違反 brand.yaml 的規則（例如示範顏色過多、使用襯線字），其他示意圖都要遵守 — 使用者指示 2026-11-29（brand.yaml 尚未寫入這項例外，見 open-questions）
- [確認｜提案、做法評估] Pros/Cons 版面用在闡述一個提案、比較一個做法的利弊時 — 使用者指示 2026-11-24
- [確認｜提案、做法評估] 比較兩個以上方案各自的特點時，不用 Pros/Cons，改用列點陳述 — 使用者指示 2026-11-24
- [確認｜提案、做法評估] 只有優點、沒有缺點時，不用 Pros/Cons，改用列點陳述 — 使用者指示 2026-11-24
- [確認｜提案、做法評估] 優缺點數量差很多時，原則上仍用 Pros/Cons，依情況判斷 — 使用者指示 2026-11-24
- [候選｜通用範本] 正面放在第一順位（上或左），負面在後 — sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-dos-donts-cards p.1、sources/2026-11-24-pros-cons-banners p.1
- [確認｜提案、做法評估] 正面組用強調色＋打勾，負面組用灰階＋叉叉；靠組名與圖示區分，不靠兩種色相 — 使用者指示 2026-11-29（與本段第一條重複，同一次指示）
- [淘汰] ~~[候選｜通用範本] 兩組用一對對比色：正面用青綠色系，負面用紅橘色系 — sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-dos-donts-cards p.1、sources/2026-11-24-pros-cons-banners p.1~~ — 違反 H1：青綠、紅橘不在品牌色內。替代做法待決定，見 open-questions（brand.yaml 回補 2026-11-29）
- [候選｜通用範本] 每個項目前都有一個組色標記（圖示或圓點） — sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-dos-donts-cards p.1、sources/2026-11-24-pros-cons-banners p.1
- [候選｜通用範本] 兩組項目數相同，位置一一對齊 — sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-dos-donts-cards p.1、sources/2026-11-24-pros-cons-banners p.1
- [觀察｜通用範本] 每個項目是「短標題＋說明」 — 支持：sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-dos-donts-cards p.1；反例：sources/2026-11-24-pros-cons-banners p.1 只有說明（2026-11-24 由候選降回觀察）
- [淘汰] ~~[觀察｜通用範本] 每組有一條實心組色標頭，白色粗體大寫寫出組名 — 支持：sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-pros-cons-banners p.1；反例：sources/2026-11-24-dos-donts-cards p.1 只用圖示~~ — 違反 H4／pairings：accent 底不可放白字，內容頁也沒有「accent 底＋文字」的允許搭配。組名改用 accent_text 或 heading 粗體字（≥24pt）＋accent 色條（brand.yaml 回補 2026-11-29）
- [觀察｜通用範本] 正面項目用打勾圖示當標記 — 支持：sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-pros-cons-banners p.1；反例：sources/2026-11-24-dos-donts-cards p.1 用圓點。負面圖示不一致：驚嘆號（arrows）、叉叉（banners）
- [淘汰] ~~[觀察｜通用範本] 用組色的極淺色調當底色分區，不加框線 — 支持：sources/2026-11-24-pros-cons-arrows p.1（整帶）、sources/2026-11-24-pros-cons-banners p.1（項目框）；反例：sources/2026-11-24-dos-donts-cards p.1 用白卡~~ — 違反 H1：淺色調不在品牌色內；底色分區只能用 block（brand.yaml 回補 2026-11-29）
- [觀察｜通用範本] 項目標題用組色 — sources/2026-11-24-pros-cons-arrows p.1；項目標題用中性深灰 — sources/2026-11-24-dos-donts-cards p.1（品牌對應：組色文字需用 accent_text，且 ≥24pt；小標 30pt 符合）
- [觀察｜通用範本] 組名可只用圓形極性圖示（讚／倒讚），放在卡片頂端正中 — sources/2026-11-24-dos-donts-cards p.1
- [觀察｜通用範本] 卡片底部加一條組色色條 — sources/2026-11-24-dos-donts-cards p.1
- [觀察｜通用範本] 極性圖示排在靠中央的一側，兩欄各以一條灰色細線串起 — sources/2026-11-24-pros-cons-banners p.1
- [觀察｜通用範本] 標頭做成箭頭形：上下分區時正面朝上、負面朝下（方向帶語意）；左右分欄時朝外（裝飾） — sources/2026-11-24-pros-cons-arrows p.1、sources/2026-11-24-pros-cons-banners p.1（兩者用法不同，不合併計次）

## 文字上限
> 依 brand.yaml text_capacity 推算（估計）：全寬每行 30 字（內文 28pt）／36 字（24pt）；半寬 14／17 字；標題下可用 9／10 行。小標 30pt 約為 28pt 字數的 0.93 倍，標題 42pt 約 0.67 倍。
- 每組寬度為半寬，扣掉項目標記後每行約 12 字（28pt）／15 字（24pt）
- 組名標頭（30pt）：約 11 字
- 每組可用約 8 行（28pt）／9 行（24pt）：
  - 3 項：每項小標 1 行＋說明約 24 字（2 行，28pt）
  - 4 項：每項小標 1 行＋說明約 12 字（1 行，28pt）／15 字（24pt）

## 常見錯誤
- （待收錄）

## 代表範例（最多 3 個）
- [[sources/2026-11-24-pros-cons-arrows]] p.1 — 需調整（兩色相、滿版色帶）
- [[sources/2026-11-24-dos-donts-cards]] p.1 — 需調整（漸層、光暈、陰影、兩色相）
- [[sources/2026-11-24-pros-cons-banners]] p.1 — 需調整（兩色相）
