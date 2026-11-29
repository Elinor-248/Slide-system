---
name: slide-loop
description: 只用 LLM Wiki（簡報設計美編系統）當知識來源，產出一份教學型 HTML 簡報，並以「程式檢查 → 內容審查＋視覺審查 → 依報告修正」的 loop 跑到通過或改滿 3 輪。當使用者說「用 wiki 做教學簡報」「跑 slide loop」時使用。
---

# Slide Loop v3

## 目標
只用 wiki 的內容，產出一份讓「完全不懂簡報美編的人」能理解基本概念的教學 HTML 簡報。
簡報本身的視覺也必須遵守 `config/brand.yaml` 和 wiki 裡的版面、原則、元件規則。

**不可以使用 wiki 以外的知識。** wiki 沒寫的主張、數字、規則，一律不放進簡報。
可以為了教學補上連接句和換句話說，但不能新增主張。

## 權限
- 可以寫：`output/`、`run-log.md`、`.gitignore`、`.venv/`
- 只能讀：`wiki/`、`config/`、`raw/`、`CLAUDE.md`、`tests/`
- 發現 wiki 寫得不清楚或有缺口：記在 `output/wiki-gaps.md`，**不要改 wiki**

## 路徑
| 項目 | 路徑 |
|---|---|
| Wiki 索引 | `wiki/index.md` |
| 品牌設定 | `config/brand.yaml` |
| HTML 範本 | `skills/slide-loop/templates/base.html` |
| 大綱 | `output/plan.md` |
| 輸出簡報 | `output/slides.html` |
| 程式檢查 | `skills/slide-loop/checks/check_slides.py` |
| 內容審查指示 | `skills/slide-loop/reviewer.md` |
| 視覺審查指示 | `skills/slide-loop/visual-reviewer.md` |
| 檢查報告 | `output/reports/round-0-precheck.json`、`round-N-check.json`、`round-N-shots/`、`round-N-review.json`、`round-N-visual.json` |
| 未處理問題總表 | `output/reports/open-issues.md` |
| Wiki 缺口 | `output/wiki-gaps.md` |
| 執行紀錄 | `run-log.md` |

---

## 流程

```
S0 準備 → S1 查 Wiki＋可信度過濾 →〔停止判斷〕→ S2 大綱 →〔使用者確認〕→ S3 產生 HTML
      → S4 程式檢查＋截圖 → S5a 內容審查 ┐
                          → S5b 視覺審查 ┘→〔只看阻擋級：全過？〕─是→ 結束
                                                 └否→ S6 依報告修正 → 回到 S4（最多 3 輪）
```

### S0 準備
1. 確認執行環境：在使用者電腦上的 Claude Code 執行。若無法正常執行 git（例如刪不掉 lock 檔），跳過所有 git 步驟並在 run-log 註明，不要硬做。
2. 若尚未 `git init`，初始化；`.gitignore` 加入 `.venv/`、`.DS_Store`。
3. 準備 Python 環境（macOS 的系統 Python 常不允許直接 pip install）：
   ```
   python3 -m venv .venv
   .venv/bin/pip install playwright pyyaml pillow
   .venv/bin/playwright install chromium
   ```
   已有 `.venv` 且套件可匯入就跳過。之後所有 Python 指令都用 `.venv/bin/python`。
4. **確認電腦已安裝思源黑體（Noto Sans TC）。** S4 的 C15 會檢查；第一次跑 S4（或 S3 自測）時 C15 失敗，就**立刻停止**，run-log 寫 `S0 | STOP | 未安裝 Noto Sans TC`，請使用者安裝後再執行。不可以只註明後繼續。
5. 若 `run-log.md` 不存在，用最下方格式建立。新增一個區塊 `## Run <日期時間> (skill v3)`。

### S1 查 Wiki＋可信度過濾
1. 讀 `wiki/index.md`，依主題「簡報美編入門」找出相關頁面。
2. **只使用 `layouts/`、`principles/`、`components/` 中 `maturity: usable` 的頁面。** stub、draft 頁不使用、不引用。
3. 頁面內只使用狀態為 **候選** 或 **確認** 的規則。**觀察**、**淘汰**（含刪除線 `~~ ~~`）的規則一律不放進簡報。
4. `sources/` 摘要頁只能拿來理解範例長什麼樣子（「可觀察」段落），不當作引用出處。
5. 逐頁列出可用的重點（概念、規則、數字），寫在 plan.md 開頭的「可用知識清單」。
6. **停止判斷：可用頁面少於 3 頁 → 立刻停止**，run-log 寫 `S1 | STOP | 可用頁面只有 N 頁`，告訴使用者缺哪些主題。不要用自己的知識補。

### S2 大綱
寫 `output/plan.md`，每頁一行：頁碼／類型（cover、chapter、content）／標題／教學目的／用哪個 wiki 版面排／引用頁面／要放的重點。
- 總頁數 8–15 頁。
- 教學順序：為什麼重要 → 基本概念逐一介紹（先定義、再舉例）→「內容 → 版面」的判斷方式 → 前後對照範例 → 總結。
- 每條規則改寫成「原則 → 為什麼 → 正確與錯誤示意」，不要直接貼 wiki 的規則行。
- 封面、章節頁依 `brand.yaml` 的 `defaults.cover`、`defaults.chapter` 規格。
- 每頁註明打算用哪個 wiki 版面頁（例如 `layouts/parallel-cards`），讓簡報本身也遵守 wiki 的版面規則。

**確認點：寫完大綱後停下來，把大綱給使用者看，等使用者回覆再進 S3。** 只有使用者在啟動指令中明確說「不用確認大綱」時才跳過。run-log 記錄 `S2 確認 | 使用者同意` 或使用者要求的修改。

### S3 產生 HTML
複製 `templates/base.html` 成 `output/slides.html`，依 plan.md 填入內容。必須符合以下規格（S4 依賴這些規格）：

- 單一 HTML 檔，CSS、JS 都內嵌，不載入外部資源。
- 顏色、字級、間距、圓角只用範本 `:root` 裡的變數（來自 brand.yaml）。
- 每頁是 `<section class="slide" data-kind="cover|chapter|content" data-sources="...">`，固定 1280×720 px。
- `data-sources` 填路徑（相對 repo 根目錄），逗號分隔，例如 `wiki/layouts/step-flow.md,config/brand.yaml`。
- **封面、章節頁不放出處和頁碼。** 其他每頁都有可見的 `<p class="source">來源：…</p>` 和 `<span class="page-no">`。
- `.source` **只顯示頁面名稱，不顯示檔案路徑**。名稱 = wiki 頁第一行標題 `#` 後、全形括號「（」前的文字（例如 `# 配色分配與背景（color-allocation）` → 「配色分配與背景」）；`config/brand.yaml` 寫「品牌規範」。完整路徑只放在 `data-sources`。
- 字級（1pt ≈ 1.333px）：標題 56px、小標題 40px、內文 37.33px、內文最小 32px；**示意圖內的文字同樣最小 32px**；只有 `.source`、`.page-no` 可以用 21.33px（brand.yaml caption 16pt）。
- 所有文字都在 page_margin（64px）以內。
- **示意圖一律包在 `<div class="demo">`**，裡面的文字是假資料（例如範例年份、範例項目名稱），不需要出處，但不能藏主張或規則。
- **示意圖必須和旁邊的說明文字一致**：說明寫「等距」，圖就要真的等距；說明寫「邊界不同」，圖就要真的不同。
- **故意做錯的示意圖**（錯誤示範、改前）加上 `class="demo demo-wrong"`。只有這種示意圖可以違反品牌規則（例如示範顏色用太多、用襯線字），程式會略過它的顏色、字級、效果檢查。同一頁必須有可見的 `<p class="wrong-label">`，文字包含「錯誤」或「改前」。沒有做錯的示意圖不可以加 `demo-wrong`。
- **教學用的正確／錯誤示範**：依 wiki 規則，「正確」「錯誤」的標記（組名、打勾、叉叉）都用灰階，強調色只留在示意圖本身。
- **改前改後對照**：依 wiki 規則，改前在左、改後在右。
- **每頁標題要和該頁內容一致**：標題講 A，示意圖和說明就要講 A。
- **範例用 HTML／CSS／SVG 依品牌色重畫**，不要使用 `raw/` 的截圖，也不要轉成 base64 嵌入。
- 純序號（步驟 1、2、3、第 2 頁、01）用 `<span class="no-num">` 包起來。**有意義的數字（字級、比例、色碼、「3 個原則」）不可以包。**
- 不使用陰影、漸層、濾鏡；圓角只用 0 或 `var(--radius)`（圓形圖示除外）。
- 強調色面積每頁不超過 10%（封面例外），一頁只有一個焦點。
- 一般瀏覽：一次一頁，左右鍵／點擊切換，等比例縮放；網址帶 `?check=1` 時全部頁面原尺寸垂直排列（範本已內建，不要改這段 JS）。

**自測**：commit 前可以先跑一次 S4 檢查，但結果必須存成 `output/reports/round-0-precheck.json`（指令同 S4，`--out` 換成這個檔名），並在 run-log 記錄自測發現幾個問題、修了什麼。這份報告保留初稿的原始狀況，不可以刪除或覆蓋。

完成後 `git add -A && git commit -m "loop round 0: initial slides"`。

### S4 程式檢查＋截圖（每輪必跑）
```
.venv/bin/python skills/slide-loop/checks/check_slides.py output/slides.html \
  --wiki-root . --brand config/brand.yaml \
  --out output/reports/round-N-check.json --shots output/reports/round-N-shots
```
檢查 C1–C15：出處（封面與章節頁除外、只顯示頁面名稱）、引用頁存在且為 usable、數字與色碼有依據（排除淘汰與觀察規則）、no-num 格式、頁數、溢出與邊距、字級（含示意圖）、品牌色、文字對比、禁止效果、圓角、強調色面積、raw 截圖、錯誤示意圖有標示、品牌字型已安裝。`demo-wrong` 區塊略過顏色、字級、對比、效果、圓角、強調色面積的檢查。
每頁截圖存在 `round-N-shots/slide-NN.png`，給 S5b 用。

每個檢查項目在 run-log 寫一行。

### S5 審查（兩個全新的 subagent，互相看不到對方）
**S5a 內容審查**：開一個新的 subagent，讀 `reviewer.md`。
只給它：`output/slides.html`、簡報引用到的 wiki 頁面、`wiki/index.md`、`config/brand.yaml`（與 reviewer.md 的清單一致）。
輸出 `output/reports/round-N-review.json`。

**S5b 視覺審查**：開另一個新的 subagent，讀 `visual-reviewer.md`。
只給它：`round-N-shots/` 的截圖、`config/brand.yaml`、各頁在 plan.md 中標註使用的 wiki 版面頁與 `wiki/principles/` 的 usable 頁面。
輸出 `output/reports/round-N-visual.json`。

兩者都**不要給** plan.md 的內容理由、本 Skill、先前的對話、先前輪次的報告或對方的報告。
在交代 subagent 的指示中寫明：「只讀上述檔案，不要讀其他檔案，包括 CLAUDE.md」。這是靠指示約束，不是技術隔離，結束時要在限制中說明。
結果寫入 run-log。

**更新未處理問題總表**：每輪 S4、S5a、S5b 結束後，把所有 advisory 問題合併進 `output/reports/open-issues.md`（頁碼／問題／來自哪一輪、哪個檢查／狀態：未處理、已修、已不適用）。下一輪審查者沒有再提出的問題，**不可以因此標成已修**；只有實際修改過才能標已修。

### 判斷與 S6 修正
- 只有 `level: "blocking"` 的問題算沒通過；`advisory` 只記錄，最後列給使用者。
- S4、S5a、S5b 都沒有 blocking → 寫 `RESULT | PASS`，結束。
- 有 blocking → 進入 S6：
  - **只修報告中列出的 blocking 問題**，不要順手改其他頁面或重寫整份簡報。
  - 修內容問題時，依據仍然只能是 wiki；wiki 沒有依據就刪掉該說法，不要另找說法。
  - **改到描述示意圖的文字時，必須一起檢查並修改示意圖**；改到示意圖時，也要檢查說明文字。兩者要保持一致。
  - 每修一個問題，在 run-log 寫一行：哪一頁、哪個問題（檢查 ID）、怎麼修、**可能影響到哪裡**。
  - 修完 `git commit -m "loop round N: <修了什麼>"`，回到 S4。
- 改滿 **3 輪** 仍有 blocking → 停止，寫 `RESULT | STOP (3 rounds)`，列出剩下的問題交給使用者。

### 結束時
回報給使用者：
1. 結果（PASS／STOP）與跑了幾輪
2. `output/slides.html` 的位置
3. `output/reports/open-issues.md` 中狀態為「未處理」的問題（合併所有輪次）
4. `output/wiki-gaps.md` 的內容（wiki 需要補的地方）
5. 本次執行的限制，至少包含：審查者的隔離是靠指示約束，不是技術隔離；若有自測，說明自測修了什麼

---

## run-log.md 格式
```markdown
# Run Log

## Run 2026-11-30 14:00 (skill v3)
| 輪次 | 節點 | 結果 | 說明 | 修正動作 |
|---|---|---|---|---|
| 0 | S1 查 Wiki | PASS | 可用 12 頁（usable），排除 stub 1、draft 2 | – |
| 0 | S2 確認 | 使用者同意 | 第 6 頁改用 step-flow | – |
| 0 | S4 C6 溢出與邊距 | FAIL | 第 5 頁文字超出 page_margin | – |
| 0 | S5a 內容審查 | FAIL | blocking 1：第 4 頁引用觀察規則 | – |
| 0 | S5b 視覺審查 | PASS | advisory 2 | – |
| 1 | S6 修正 | – | 第 5 頁 C6 | 4 點條列合併為 3 個色塊 |
| 1 | S6 修正 | – | 第 4 頁 S5a-1 | 刪除該句 |
| 1 | S4 全部 | PASS | – | – |
| 1 | RESULT | PASS | 共 2 輪 | commit a1b2c3d |
```
每一列都要是實際發生的結果，不可以預先填寫或推測。
