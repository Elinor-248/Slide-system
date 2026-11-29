# 變動紀錄

只追加、不修改既有紀錄（唯一例外：把「進行中」改成「完成」或「未完成」）。

## [2026-11-24] setup | 建立骨架 | 完成
- 新增資料夾：config/、tests/、raw/inbox/、wiki/sources/、wiki/layouts/、wiki/principles/、wiki/components/
- 新增：wiki/index.md、wiki/log.md、wiki/open-questions.md
- 新增 6 個 layout stub：parallel-cards、step-flow、side-by-side-contrast、hierarchy-tree、cause-effect、key-message
- 備註：config/brand.yaml 尚未建立；scenarios.md 仍在根目錄，尚未移到 tests/

## [2026-11-24] ingest | 2026-11-24-pros-cons-arrows | 完成
- 新增：sources/2026-11-24-pros-cons-arrows
- 更新：layouts/side-by-side-contrast（stub→draft，新增 7 條觀察、1 個變體）
- 升級：無
- 衝突：無
- 備註：brand.yaml 不存在，可移植性標「待 brand.yaml」，4.3 品牌檢查項暫跳過

## [2026-11-24] ingest | 2026-11-24-dos-donts-cards | 完成
- 新增：sources/2026-11-24-dos-donts-cards
- 更新：layouts/side-by-side-contrast（新增 3 條觀察、1 個變體；2 條觀察改寫為反映兩來源共同點）
- 升級：5 條觀察→候選（正面在前、青綠/紅橘配色、項目組色標記、短標題＋說明、兩組等量對齊）
- 衝突：無（差異皆為變體）
- 備註：與 pros-cons-arrows 的獨立性依視覺判斷（字型、配色、元件風格皆不同），出處未能完全驗證

## [2026-11-24] ingest | 2026-11-24-pros-cons-banners | 完成
- 新增：sources/2026-11-24-pros-cons-banners
- 更新：layouts/side-by-side-contrast（4 條候選補第 3 來源；新增 2 條觀察、1 個變體）
- 升級：無；降級 1 條：「短標題＋說明」候選→觀察（本來源為反例）
- 衝突：無
- 自上次 lint 累計成功收錄：3 份

## [2026-11-24] ingest | 2026-11-24-list-template-pack | 完成
- 原始檔：raw/inbox/3d4b9e62d552f636b2561ae085e0b99e.jpg、745cd1ce8ea585dd9874e13b2efd0960.jpg、13df130ebddb974bb33483dc01848d18.jpg、ed4056732134b6476a4d618abf52a2c2.jpg（同一作者範本組，計為 1 份來源）
- 使用者指示：本批為「列點陳述」用版面，非流程；配色可忽略；使用者通常用橫式、某些情況用直式
- 新增：sources/2026-11-24-list-template-pack
- 更新：layouts/parallel-cards（stub→draft，新增 2 條確認、8 條觀察、2 個變體）
- 升級：無
- 衝突：無（13df 範本標 STEP，依使用者指示歸並列）
- 待決定：open-questions 新增 1 項（何時用直式）

## [2026-11-24] ingest | 2026-11-24-three-cards-icons | 完成
- 原始檔：raw/inbox/735c425bd63b62384b8e276f37510bee.jpg
- 新增：sources/2026-11-24-three-cards-icons
- 更新：layouts/parallel-cards（draft→usable；結構段落補齊；新增 1 條觀察、1 個變體）
- 升級：5 條觀察→候選（兩位數編號、每項圖示、短標題＋說明、等大等距、直式卡片配置）
- 衝突：無
- 自上次 lint 累計成功收錄：5 份 → 觸發 lint

## [2026-11-24] lint | 完成
- 自上次 lint 收錄 5 份（首次 lint）
- 衝突：無未解決衝突
- 違反品牌：無法檢查（brand.yaml 不存在）
- 過時：無
- 升級：無新增可升級項目；候選→確認：暫不建議（證據皆來自外部範本）
- 卡住的觀察：尚無（未滿後續 5 份）
- 成熟度：parallel-cards 確認為 usable；side-by-side-contrast 維持 draft（「不適用」無來源）；其餘 4 頁為 stub
- 連結：無斷連、無孤兒頁
- 範例過多：無；頁面過長：無（最長 63 行）
- 待決定：「圖示」「編號」在兩個版面頁都出現，尚無 components 頁，建議建立（見回報）

## [2026-11-24] update | 使用者指示與 lint 建議 | 完成
- 新增：components/number-label、components/icon-marker（lint 建議，使用者同意）
- 更新：layouts/parallel-cards（新增 2 條確認：直式使用條件、必要元素；2 條候選改為淘汰；補常見錯誤 1 條）；layouts/side-by-side-contrast（加連結到 icon-marker）
- 淘汰：「每個項目都有圖示」「短標題＋說明」兩條候選，被 2026-11-24 使用者確認取代
- open-questions：「何時用直式」已解決

## [2026-11-24] update | 使用者指示 | 完成
- 更新：layouts/side-by-side-contrast（新增 1 條確認：用於闡述提案、比較做法；適用內容補使用時機）
- 備註：「不適用」仍待補，維持 draft

## [2026-11-24] update | 使用者指示 | 完成
- 更新：layouts/side-by-side-contrast（新增 3 條確認；「不適用」補齊；draft→usable）
- 更新：layouts/parallel-cards（適用內容補：多方案比較、只列優點時用本版面）

## [2026-11-24] ingest | timeline 批次（5 份） | 完成
- 原始檔：raw/inbox/a2f2a0bfcf4923dd99aafa874211731c.jpg、712e0e806cd251927eaaed1b263418ee.jpg、7324adf9eeda3fc1c18c9f00a796b650.jpg、0fecff42dab85afa430bc22db0a2e2eb.jpg、74a7ae25c97df4c92037202971f705a3.jpg
- 5 張作者風格皆不同，計為 5 份獨立來源，依檔案時間順序逐份處理
- 使用者指示：用於 Milestone／Timeline 頁；使用者確認 AI 提出的 A 等距／B 比例刻度／C 進度 三型分類
- 新增：layouts/timeline（新頁，semantic_relation: sequence；依第 9 節條件 2、3：有時間刻度、判斷條件與 step-flow 不同）
- 新增：sources/2026-11-24-timeline-progress-bar、timeline-wave、timeline-year-scale、timeline-icon-stems、timeline-flag-years
- 更新：layouts/step-flow（不適用補連到 timeline）
- 逐份紀錄：
  - timeline-progress-bar：新建 timeline 頁，觀察多條
  - timeline-wave：橫向軸、上下交錯、節點標記、時間標籤最醒目 4 條觀察→候選
  - timeline-year-scale：4 條候選補第 3 來源；新增 B 型相關觀察 2 條
  - timeline-icon-stems：4 條候選補第 4 來源；「時間標籤→短標題→說明」出現反例，維持觀察
  - timeline-flag-years：4 條候選補第 5 來源
- 升級：4 條觀察→候選；1 條確認（使用者確認三型分類）
- 衝突：無
- 自上次 lint 累計成功收錄：5 份 → 觸發 lint

## [2026-11-24] lint | 完成
- 自上次 lint 收錄 5 份（timeline 批次）
- 衝突：無未解決衝突
- 違反品牌：無法檢查（brand.yaml 不存在）
- 過時：無
- 升級：無額外可升級項目
- 卡住的觀察：side-by-side-contrast 有 7 條單一來源觀察，之後 7 份資料都沒再出現；但後續資料都不是對比頁，屬於「沒有機會出現」，暫不處理，待收到更多對比頁再評估
- 成熟度：timeline 新建即為 usable；其餘無變化
- 連結：無斷連、無孤兒頁；修正：components/icon-marker 補連到 layouts/timeline
- 範例過多：無；頁面過長：無（最長 63 行）

## [2026-11-24] ingest | 2026-11-24-competitor-table-pitch | 完成
- 原始檔：raw/inbox/783144655a9db1b35bb5bd46734938e3.jpg
- 使用者指示：比較競品時常會使用比較表格
- 新增：sources/2026-11-24-competitor-table-pitch、layouts/comparison-table（新頁：與 side-by-side-contrast 同為 contrast，但矩陣結構有本質差異、判斷條件不同）
- 更新：layouts/side-by-side-contrast、layouts/parallel-cards（不適用／適用補連到 comparison-table）；components/icon-marker（用到的版面）
- 升級：無；新增 1 條確認（比較競品用表格）
- 衝突：情境差異 1 項（與「多方案比較 → 列點陳述」的確認規則，以「是否共用同一組屬性」區分，待使用者確認）

## [2026-11-24] ingest | 2026-11-24-pricing-table-web | 完成
- 原始檔：raw/inbox/d26abcf23b9a17aa66f8e37a36505cfb.jpg
- 新增：sources/2026-11-24-pricing-table-web
- 更新：layouts/comparison-table（新增觀察 3 條、變體 1 個）
- 升級：無（情境為網頁定價表，與 competitor-table-pitch 的提案簡報不同，相同做法不合併計次）
- 衝突：無
- 自上次 lint 累計成功收錄：2 份

## [2026-11-24] update | 使用者指示 | 完成
- 情境放寬：比較表格不分簡報／網頁，comparison-table 的規則情境改為「比較表格」，兩份來源合併計次
- 升級：4 條觀察→候選（欄對象列屬性、表頭 logo＋名稱＋補充資訊、實心打勾 vs 淡叉叉、細格線）
- 新增確認：屬性相同才用表格，特點沒有完整對應改用列點陳述
- 使用者表示「自家欄突出」不是她的做法：維持觀察並註明不作為預設
- comparison-table draft→usable；parallel-cards、side-by-side-contrast 分流條件同步更新

## [2026-11-24] ingest | 步驟流程批次（3 份） | 完成
- 原始檔：raw/inbox/385f68606cc4ea1e32d62c5c27dd0b4e.jpg、3863282c98cf61f1799f9f74b59962a3.jpg、fd33bee43962150837dd16368843597d.jpg
- 3 張作者風格皆不同，計為 3 份獨立來源，依序處理
- 使用者指示：展示步驟、階段的頁面設計
- 新增：sources/2026-11-24-steps-onboarding-jp、steps-business-process、steps-chevron-dividers
- 更新：layouts/step-flow（stub→usable；1 條確認、6 條候選、3 條觀察、3 個變體）；layouts/timeline（適用／不適用改以「有無年份或日期」與 step-flow 分界）；components/icon-marker（用到的版面）
- 逐份紀錄：
  - steps-onboarding-jp（網頁服務說明）：新增觀察多條
  - steps-business-process（通用範本）：觀察補第 2 來源，但情境與 jp 不同，不升級
  - steps-chevron-dividers（通用範本）：與 business-process 同情境，6 條觀察→候選
- 升級：6 條觀察→候選；新增 1 條確認
- 衝突：無
- 自上次 lint 累計成功收錄：5 份 → 觸發 lint

## [2026-11-24] lint | 完成
- 自上次 lint 收錄 5 份（比較表格 2 份＋步驟流程 3 份）
- 衝突：無未解決衝突；情境差異 1 項：圖示在列點頁為加分項（確認），在步驟頁範本中每步都有（候選），待使用者決定是否統一
- 違反品牌：無法檢查（brand.yaml 不存在）
- 過時：components/number-label 的用途寫「不代表順序」，與 step-flow 不一致 → 已修正為依版面區分
- 升級：無額外可升級項目
- 卡住的觀察：side-by-side-contrast、parallel-cards 的單一來源觀察，後續資料都不是同類版面，暫不處理
- 成熟度：step-flow 新升 usable；剩 hierarchy-tree、cause-effect、key-message 為 stub
- 連結：無斷連、無孤兒頁
- 範例過多：無；頁面過長：無（最長 63 行）

## [2026-11-24] update | 使用者指示 | 完成
- 新增確認：圖示一律是加分項（情境：全部，使用者明確說「一律」）
- 更新：components/icon-marker（確認規則情境擴大為全部）；layouts/parallel-cards（同步）；layouts/step-flow（結構段落修正）
- 淘汰：step-flow「每步有圖示」候選，被上述確認取代
- lint 待決定的情境差異 1 項：已解決

## [2026-11-24] ingest | 設計文章批次（4 篇） | 完成
- 原始檔：raw/inbox/deckary-design-guide/、artofslide-2017-12/、scalar-presentation-matters/、newslens-modular-slides/
- 依 CLAUDE.md 4.2（使用者 2026-11-24 新增的網頁文章規則）存成 meta.md＋page.html＋article.md＋images/
- 4 篇作者不同，計 4 份獨立來源；依序處理：deckary → artofslide → scalar → newslens
- 情境判定：deckary、artofslide、newslens 為商業簡報（職場／顧問／企業）；scalar 為教學簡報
- 新增 sources：2026-11-24-deckary-design-guide、artofslide-arms-race、scalar-presentation-matters、newslens-modular-slides
- 新增 principles：visual-hierarchy、alignment-grid、whitespace-proximity、consistency-repetition、color-allocation（usable）、typography（draft）
- 新增 layouts/visual-text-split（usable，semantic_relation 暫定 emphasis）；新增 components/callout-box（draft）
- 更新：layouts/key-message、hierarchy-tree（stub→draft）；comparison-table（scalar fig-17 補第 3 來源）；parallel-cards、components/icon-marker、number-label、side-by-side-contrast（補觀察、色盲註記）
- 逐份紀錄：
  - deckary（商業）：建立 principles 頁，皆為觀察
  - artofslide（商業）：降噪、強調色只給重點 2 條→候選
  - scalar（教學）：情境不同，只新增觀察；comparison-table 依「比較表格」情境合併計次：新增 2 條候選、「無用細叉叉」拆出降為觀察
  - newslens（商業）：層級、對齊、留白、一致、左右圖文、一頁一訊息 6 條→候選
- 升級：10 條觀察→候選；降級 1 條（比較表格「無」的符號樣式）
- 衝突：已解決 1 項（deckary 兩框並排比較 vs 使用者確認的比較表格規則，依確認規則）；情境差異 2 項（紅綠色盲 vs Pros/Cons 配色；字型襯線）
- 待決定：open-questions 新增 2 項（visual-text-split 語意關係、文章情境標註）
- 未寫入：deckary 動畫規則（與版面美編關聯低，只記在 sources 頁）
- 自上次 lint 累計成功收錄：4 份

## [2026-11-24] update | 使用者指示 | 完成
- 情境放寬：4 篇設計文章的規則情境由「商業簡報／教學簡報」改為「設計通則」，合併計次（principles 6 頁、visual-text-split、key-message、hierarchy-tree、callout-box，以及 parallel-cards、icon-marker、number-label 中來自文章的規則）
- 升級：8 條觀察→候選（強調用粗體、相關元素靠近、同色同義、最多兩種字型、淡底框標重點、3–4 欄並列取代段落列點、圖示風格統一；另有 5 條候選補上 scalar 為第 3 來源）
- 成熟度：principles/typography、components/callout-box draft→usable
- 新增未解決衝突 1 項：標題可否用襯線字型（deckary vs scalar），寫入 open-questions
- visual-text-split 語意關係：使用者決定維持 emphasis

## [2026-11-24] update | 使用者指示 | 完成
- 新增確認：[確認｜全部] 統一使用無襯線字體，不用襯線（理由：中文襯線字體不適合簡報）
- 淘汰：deckary「投影用無襯線」（併入確認）、scalar「襯線標題＋無襯線內文」（被確認取代）
- 更新：principles/typography（規則、常見錯誤、範例）；open-questions 襯線衝突已解決
- 備註：使用者原文為「統一都不使用無襯線字體」，依其理由判讀為不使用襯線字體，已在回覆中請使用者確認

## [2026-11-29] update | 使用者指示 | 完成
- CLAUDE.md：修正兩處章節編號（lint 見第 7 節、log 格式見第 10 節），使用者授權
- open-questions：章節編號、scenarios.md 位置改為已解決；brand.yaml 改為部分解決（檔案已建立，待回補）

## [2026-11-29] backfill | brand.yaml 回補 | 完成
- 觸發：使用者建立 config/brand.yaml（v1），要求回補
- 可移植性：19 份 sources 全部重新判斷，不再有「待 brand.yaml」
  - 可直接套用：steps-chevron-dividers、artofslide fig-04；scalar、newslens 部分配圖
  - 需調整：其餘範本與案例（主因：H1 多色相、H9 陰影／漸層／光暈、H6 出血）
  - 不相容：無；不適用：deckary 4 張資訊圖、scalar／newslens 示意圖
- 文字上限：8 個版面頁依 text_capacity 推算填入（cause-effect 為 stub，待收錄）
- 硬規則檢查，淘汰 10 條：
  - side-by-side-contrast：青綠／紅橘配色（候選，H1）、實心組色標頭＋白字（觀察，H4）、淺色調底（觀察，H1）
  - parallel-cards：陰影層疊（H9）；timeline：軸出血（H6）；comparison-table：小字副說明（H3）
  - visual-hierarchy：28–36／18–24pt 字級（type_scale）；color-allocation：4.5:1 對比（H5 取代）；typography：最多 2 種字型（H2 取代）；alignment-grid：0.75 吋邊界（page_margin）
  - number-label：淡灰大數字（H5）
- 註記品牌對應 9 處（accent_text 用於強調文字、block 用於底色、圖示不可白色在 accent 上等）；visual-text-split 刪除「照片出血」
- 發現：comparison-table 在 24pt 下約 7 欄 × 7–8 列為上限；step-flow 5 步在 28pt 不可行
- 待決定：open-questions 新增 4 項（可移植性標準、H7 重複標記焦點、Pros/Cons 正負配色、白色圖示是否受 H4 限制）

## [2026-11-29] update | 使用者指示 | 完成
- 可移植性判斷標準：使用者確認採用
- 新增確認（全部）：重複強調標記的焦點判定（同等重要 → 整組一個焦點；有一項特別重要 → 其他改灰階）→ principles/color-allocation；timeline、hierarchy-tree、comparison-table、parallel-cards 改為引用此規則
- 新增確認（提案、做法評估）：Pros/Cons 正面強調色＋打勾、負面灰階＋叉叉 → layouts/side-by-side-contrast、components/icon-marker
- 新增確認（全部）：白色圖示可放，底色用 accent_text → principles/color-allocation、components/icon-marker、comparison-table
- open-questions：4 項標為已解決；新增 1 項「建議修改 brand.yaml pairings」（白色圖示＋accent_text 目前只允許章節編號方塊）

## [2026-11-29] update | 使用者指示 | 完成
- config/brand.yaml 升為 v1.4（使用者授權）：accent_text 底＋白色圖示納入允許搭配；forbidden_pairs 註明 accent 上不放白字與白色圖示
- open-questions：「建議修改 brand.yaml：允許 accent_text 底＋白色圖示」改為已解決

## [2026-11-29] backfill | brand.yaml v1.4 重新檢查 | 完成
- brand.yaml 變更：pairings 新增 accent_text 底＋白色圖示；forbidden_pairs 白色在 accent 上明定含圖示；accent_text role 更新。其餘區段未變
- 一致性：白色圖示確認規則與 v1.4 一致，移除 color-allocation 的待處理註記
- 補品牌對應註記 2 處：color-allocation「純白或近白」（近白不在品牌色內）、visual-hierarchy「淺灰底框」（＝block，字 ≥24pt）
- 重新掃描所有確認／候選／觀察規則：未發現新的硬規則違反；可移植性判斷不受 v1.4 影響
- open-questions：「建議修改 brand.yaml pairings」標為已解決；目前無待決定事項

## [2026-11-29] update | 使用者指示 | 完成
- 新增確認 3 條（layouts/side-by-side-contrast）：教學正誤示意標記用灰階、前後對照改前左改後右、錯誤示意圖可違反 brand.yaml
- 補狀態標記：principles 6 頁「原則」段落（對照 raw 原文後，把只有部分獲支持的句子拆開）；side-by-side-contrast 規則 1 條（提案、做法評估，依原句註明的使用者指示）
- 「原則」標記結果：候選 6 條、觀察 13 條、淘汰 1 條（兩種字型，H2 取代）
- 更新：principles/typography（襯線的情境差異註記）、principles/color-allocation（用到的版面過時說明）、components/icon-marker（極性標記分情境）、index
- 衝突：情境差異 3 項（標記顏色、左右順序、襯線示範）；未解決 1 項（錯誤示意圖例外與 brand.yaml 順位），寫入 open-questions

## [2026-11-29] update | 使用者指示 | 完成
- 升級：2 條觀察→確認（使用者指示「升為確認」，情境維持設計通則）：color-allocation「強調色用在越多地方就越無效」、alignment-grid「元素差幾個像素沒對齊，觀眾會下意識覺得亂」
- index：頁面與成熟度未變，不需更新
