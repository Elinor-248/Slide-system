# Run Log

## Run 2026-11-29 18:50 (skill v2)
| 輪次 | 節點 | 結果 | 說明 | 修正動作 |
|---|---|---|---|---|
| 0 | S0 git | PASS | 執行 git init，.gitignore 已寫入 .venv/、.DS_Store | – |
| 0 | S0 Python 環境 | PASS | 建立 .venv，安裝 playwright、pyyaml、pillow 與 chromium | – |
| 0 | S0 字型 | 註明 | 未找到系統安裝的 Noto Sans TC；微軟正黑體只在 Office App 套件內，瀏覽器未必能用。截圖字寬可能不準 | – |
| 0 | S1 查 Wiki | PASS | usable 15 頁（layouts 6、principles 6、components 3），排除 draft 2、stub 1 | – |
| 0 | S1 停止判斷 | PASS | 可用 15 頁，未低於 3 頁 | – |
| 0 | S2 大綱 | 完成 | output/plan.md，12 頁；wiki-gaps 8 項；等待使用者確認 | – |
| 0 | S2 確認 | 使用者同意 | 使用者回覆：1 照建議（原則句只用兩個以上來源）、2 好（正誤示意用 side-by-side-contrast）、3 可以（不放章節頁） | – |
| 0 | S3 自測 | FAIL | commit 前以 check_slides.py 試跑初稿（輸出在 scratchpad）：C6 11 項，第 2–12 頁標題超出上邊距（替代字型字框較高）；另見來源路徑斷行 | h1 加上內距、.rule 上距縮小、來源路徑不斷行；第 10 頁「不硬塞表格」改為「不用表格」（原句出自推論） |
| 0 | S3 產生 HTML | 完成 | 12 頁 output/slides.html | commit bca9be8 |
| 0 | S4 C1 每頁都有出處 | PASS | 0 項 | – |
| 0 | S4 C2 引用頁存在且可信 | PASS | 0 項 | – |
| 0 | S4 C3 數字與色碼有依據 | PASS | 0 項 | – |
| 0 | S4 C4 no-num 格式 | PASS | 0 項 | – |
| 0 | S4 C5 總頁數 8–15 | PASS | 0 項 | – |
| 0 | S4 C6 溢出與邊距 | PASS | 0 項 | – |
| 0 | S4 C7 字級下限 | PASS | 0 項 | – |
| 0 | S4 C8 只用品牌色 | PASS | 0 項 | – |
| 0 | S4 C9 文字對比 | PASS | 0 項 | – |
| 0 | S4 C10 禁止效果（陰影、漸層、濾鏡） | PASS | 0 項 | – |
| 0 | S4 C11 圓角一致 | PASS | 0 項 | – |
| 0 | S4 C12 強調色面積 | PASS | 0 項 | – |
| 0 | S4 C13 不使用 raw/ 截圖 | PASS | 0 項 | – |
| 0 | S5a 內容審查 | FAIL | blocking 1（第 7 頁 S5a-1）、advisory 8 | – |
| 0 | S5b 視覺審查 | FAIL | blocking 4（第 1 頁 S5b-1、第 3 頁 S5b-2、第 11 頁 S5b-3、第 4 頁 S5b-4）、advisory 8 | – |
| 1 | S6 修正 | – | 第 7 頁 S5a-1 | 說明改為「每頁邊界、標題字級相同／不同」 |
| 1 | S6 修正 | – | 第 1 頁 S5b-1 | 來源與頁碼放大到 24pt；未採建議的「移除」，因 SKILL 規定每頁都要有來源與頁碼 |
| 1 | S6 修正 | – | 第 3 頁 S5b-2 | 示意內容減為 3 行，文字放大到 24pt 以上 |
| 1 | S6 修正 | – | 第 11 頁 S5b-3 | 示意框加高、文字放大到 24pt 以上 |
| 1 | S6 修正 | – | 第 4 頁 S5b-4 | 正確組的組名、色條、打勾改灰階，強調色只留給橫條 |
| 1 | S4 C1 每頁都有出處 | PASS | 0 項 | – |
| 1 | S4 C2 引用頁存在且可信 | PASS | 0 項 | – |
| 1 | S4 C3 數字與色碼有依據 | PASS | 0 項 | – |
| 1 | S4 C4 no-num 格式 | PASS | 0 項 | – |
| 1 | S4 C5 總頁數 8–15 | PASS | 0 項 | – |
| 1 | S4 C6 溢出與邊距 | PASS | 0 項 | – |
| 1 | S4 C7 字級下限 | PASS | 0 項 | – |
| 1 | S4 C8 只用品牌色 | PASS | 0 項 | – |
| 1 | S4 C9 文字對比 | PASS | 0 項 | – |
| 1 | S4 C10 禁止效果（陰影、漸層、濾鏡） | PASS | 0 項 | – |
| 1 | S4 C11 圓角一致 | PASS | 0 項 | – |
| 1 | S4 C12 強調色面積 | PASS | 0 項 | – |
| 1 | S4 C13 不使用 raw/ 截圖 | PASS | 0 項 | – |
| 1 | S5a 內容審查 | PASS | blocking 0、advisory 7 | – |
| 1 | S5b 視覺審查 | PASS | blocking 0、advisory 8 | – |
| 1 | RESULT | PASS | 共 2 輪（第 0 輪與第 1 輪），修正 1 次 | commit 45fd28f |

## Run 2026-11-29 22:45 (skill v3)
| 輪次 | 節點 | 結果 | 說明 | 修正動作 |
|---|---|---|---|---|
| 0 | 開始前 | 完成 | 依使用者指示將 output/ 改名為 output-v2/；run-log.md 保留 | – |
| 0 | S0 git | PASS | 儲存庫已存在、可寫入；.gitignore 已有 .venv/、.DS_Store | – |
| 0 | S0 Python 環境 | PASS | .venv 已存在，playwright、pyyaml、pillow 可匯入 | – |
| 0 | S0 字型 | STOP | 未安裝 Noto Sans TC。用 check_slides.py 的 C15 偵測函式單獨測試：Noto Sans TC、Noto Sans CJK TC 皆為 False；未進 S1，未產生大綱 | 等使用者安裝後再執行 |
| 0 | S0 字型 | PASS | 使用者指示由 Claude 安裝：自 Google Fonts 官方 GitHub 下載 Noto Sans TC 可變字型到 ~/Library/Fonts；C15 偵測函式回 True，Regular、Bold 截圖確認 | – |
| 0 | S1 查 Wiki | PASS | 可用 15 頁（usable：layouts 6、principles 6、components 3），排除 draft 2、stub 1；觀察、淘汰規則不採用 | – |
| 0 | S1 停止判斷 | PASS | 15 頁，未低於 3 頁 | – |
| 0 | S2 大綱 | 完成 | output/plan.md，12 頁；wiki-gaps 10 項；等待使用者確認 | – |
| 0 | S2 確認 | 使用者同意 | 使用者回覆：1 升為確認、2 預設即可（改前改後標記用灰階）、3 同意例外 | 依使用者指示在流程外更新 wiki：2 條觀察→確認；plan.md 第 4、5 頁補「為什麼」 |
| 0 | S3 自測 | PASS | round-0-precheck.json：C1–C15 共 0 個問題（含 C15 字型） | 未修改 |
| 0 | S3 產生 HTML | 完成 | 12 頁 output/slides.html | commit 8847914（同一 commit 另含 skills v3、wiki 更新、output-v2 改名） |
| 0 | S4 C1 每頁都有出處 | PASS | 0 項 | – |
| 0 | S4 C2 引用頁存在且可信 | PASS | 0 項 | – |
| 0 | S4 C3 數字與色碼有依據 | PASS | 0 項 | – |
| 0 | S4 C4 no-num 格式 | PASS | 0 項 | – |
| 0 | S4 C5 總頁數 8–15 | PASS | 0 項 | – |
| 0 | S4 C6 溢出與邊距 | PASS | 0 項 | – |
| 0 | S4 C7 字級下限 | PASS | 0 項 | – |
| 0 | S4 C8 只用品牌色 | PASS | 0 項 | – |
| 0 | S4 C9 文字對比 | PASS | 0 項 | – |
| 0 | S4 C10 禁止效果（陰影、漸層、濾鏡） | PASS | 0 項 | – |
| 0 | S4 C11 圓角一致 | PASS | 0 項 | – |
| 0 | S4 C12 強調色面積 | PASS | 0 項 | – |
| 0 | S4 C13 不使用 raw/ 截圖 | PASS | 0 項 | – |
| 0 | S4 C14 錯誤示意圖有標示 | PASS | 0 項 | – |
| 0 | S4 C15 品牌字型已安裝 | PASS | 0 項 | – |
| 0 | S5a 內容審查 | PASS | blocking 0、advisory 5 | – |
| 0 | S5b 視覺審查 | PASS | blocking 0、advisory 7 | – |
| 0 | 未處理問題總表 | 完成 | output/reports/open-issues.md，12 項未處理 | – |
| 0 | RESULT | PASS | 共 1 輪，沒有進 S6 | commit 8847914 |
