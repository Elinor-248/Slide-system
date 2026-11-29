# 待決定事項

## [2026-11-24] config/brand.yaml 尚未建立
- 影響：收錄時無法判斷「可移植性」（可直接套用／需調整／不相容）、無法執行 4.3「沒有違反 brand.yaml 的規則被寫成候選或確認」、文字上限無法用 brand.yaml 字級表示、規則無法引用 brand.yaml 的顏色與間距名稱
- 暫行做法（待你確認）：可移植性一律標「待 brand.yaml」，顏色、間距先用描述性文字，等 brand.yaml 建立後回頭補標
- 狀態：已解決 2026-11-29：config/brand.yaml 已建立，已回補所有可移植性、文字上限，並檢查硬規則（見 log）

## [2026-11-24] CLAUDE.md 章節編號不一致
- 開頭「待執行的 lint（見第 6 節）」→ lint 實際在第 7 節
- 4.1 步驟 2「格式見第 7 節」→ log 格式實際在第 10 節
- 狀態：已解決 2026-11-29：使用者授權修正，兩處已改為第 7 節、第 10 節

## [2026-11-24] scenarios.md 位置
- CLAUDE.md 規定在 tests/scenarios.md，目前在根目錄
- 狀態：已解決 2026-11-29：已確認位於 tests/scenarios.md

## [2026-11-24] 列點陳述：什麼情況改用直式卡片？
- 使用者說「通常用橫式欄位，某些情況會用直式欄位」，已記為確認規則，但「某些情況」的條件不明
- 我的理解（待確認）：「橫式欄位」＝每項一條橫條、上下堆疊；「直式欄位」＝每項一張直卡、左右並排
- 需要：改用直式的判斷條件（例如項目數、每項字數、是否要並排比較）
- 影響頁面：[[layouts/parallel-cards]]
- 狀態：已解決 2026-11-24：理解正確；直式用於需要橫向比較、或說明文字少的情況，已寫入 parallel-cards 確認規則

## [2026-11-24] 左右圖文版面的語意關係
- 新頁 [[layouts/visual-text-split]]（圖表／照片＋說明）不完全屬於六種語意關係，暫標 emphasis
- 選項：維持 emphasis／新增一種語意關係（例如「圖文對應」）
- 狀態：已解決 2026-11-24：使用者決定標為 emphasis

## [2026-11-24] 設計文章的情境標註
- deckary、artofslide、newslens 標為「商業簡報」，scalar 標為「教學簡報」，因此商業三篇之間一致的說法升為候選
- 若你認為這些文章的建議應視為「通用」，可放寬情境（同比較表格的處理方式）
- 狀態：已解決 2026-11-24：使用者決定放寬，文章規則情境改為「設計通則」，合併計次

## [2026-11-24] 衝突：標題可不可以用襯線字型
- 類型：未解決（情境同為「設計通則」，兩條都是觀察）
- A：投影簡報用無襯線字型（襯線在螢幕上會糊） — sources/2026-11-24-deckary-design-guide
- B：襯線標題＋無襯線內文是經典組合 — sources/2026-11-24-scalar-presentation-matters fig-15(a)
- 影響頁面：[[principles/typography]]
- 備註：brand.yaml 決定字型後，這題可能自然解決
- 狀態：已解決 2026-11-24：使用者指示統一使用無襯線字體（中文襯線字體不適合簡報），A 併入確認規則、B 淘汰

## [2026-11-29] 可移植性的判斷標準（回補時採用，請確認）
- 可直接套用：只要把顏色換成 brand token、字型換成 Noto Sans TC，版面就成立
- 需調整：用到 H9 效果、元素出血（H6）、靠多種非品牌色相區分項目（H1），或強調色可能超量（H7），但拿掉或改成 accent＋灰階後版面仍成立
- 不相容：效果依賴被禁止的手法。本次回補沒有任何來源被判為不相容
- 狀態：已解決 2026-11-29：使用者確認採用此標準

## [2026-11-29] 每個項目都用強調色的標記，算幾個焦點？（H7）
- 背景：brand.yaml 規定單頁焦點上限 1、強調色只能用在焦點上；章節頁已明定「整組章節列表視為一個焦點」
- 受影響的規則：timeline（每個時間標籤上強調色）、comparison-table（每個打勾用 accent）、side-by-side-contrast（每項組色標記）、parallel-cards（編號）、hierarchy-tree（每組組名）
- 選項：A. 比照章節列表，同一組重複標記整組算一個焦點；B. 重複標記一律用灰階，強調色只留給單一重點
- 狀態：已解決 2026-11-29：每項同等重要用 A，有一項特別重要用 B；寫入 principles/color-allocation 確認規則

## [2026-11-29] Pros/Cons 正負兩組怎麼區分（青綠／紅橘配色因 H1 淘汰）
- 建議（推論）：正面 accent＋打勾，負面灰階（heading 或 text）＋叉叉，靠組名與圖示區分；scalar 有「負面內容用灰階、正面用品牌色」的觀察可支持
- 也會受上一題（H7 焦點）影響
- 狀態：已解決 2026-11-29：使用者採用建議，寫入 side-by-side-contrast 確認規則

## [2026-11-29] forbidden_pairs「白色在 accent 上」是否也適用圖示？
- brand.yaml 這條沒有寫 when，回補時視為圖示也適用（icon-marker、comparison-table 已據此註記）
- 若只限文字，實心 accent 圓＋白色圖示就可以用
- 狀態：已解決 2026-11-29：白色圖示可以用，底色改用 accent_text（加深橘）

## [2026-11-29] 建議修改 brand.yaml：允許 accent_text 底＋白色圖示
- 你的指示（2026-11-29）：白色圖示可放，底色用 accent_text
- brand.yaml 現況：pairings 的「accent_text 底＋#FFFFFF」標 only: 章節編號方塊；依優先順序 brand.yaml 高於確認規則，Agent 讀到時可能判為違規
- 建議：在 pairings 加一條 {background: accent_text, icon: "#FFFFFF"}，或把 only 擴大為「章節編號方塊、白色圖示」
- 狀態：已解決 2026-11-29：brand.yaml v1.4 已將 only 擴大為「章節編號方塊、白色圖示」，並在 forbidden_pairs 註明白字與白色圖示都不放在 accent 上

## [2026-11-29] 建議修改 brand.yaml：錯誤示意圖例外
- 你的指示（2026-11-29）：只有標明「錯誤」或「改前」的示意圖可以違反 brand.yaml 的規則，其他示意圖都要遵守
- brand.yaml 現況：hard_rules 沒有例外；依第 11 節 brand.yaml 高於確認規則，Agent 可能判定這條不能用
- 建議：在 hard_rules 前加一條例外，內容同你的指示；並請你決定例外是否包含 H6（不超出 page_margin）與 H3（字級下限）
- 影響頁面：[[layouts/side-by-side-contrast]]、[[principles/color-allocation]]、[[principles/typography]]
- 狀態：待決定
