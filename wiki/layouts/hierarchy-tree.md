---
type: layout
summary: 層級：分組（總）＋各組項目（分）的結構，可含跨組共通項目
maturity: draft
semantic_relation: hierarchy
item_count: {min: 3, max: 3}
updated: 2026-11-24
---
# 層級結構（hierarchy-tree）

> item_count 指「分組」數，目前唯一來源為 3 組；每組 2–4 項。

## 適用內容
- 內容先分成幾個大類，每類底下再列項目（總分結構）

## 不適用
- （待收錄）

## 結構
- （待累積候選規則後補）

## 變體
- 分欄無框：每組一欄，組名當欄頭，項目純文字，欄間細虛線 — [[sources/2026-11-24-artofslide-arms-race]] fig-04

## 規則
- [觀察｜設計通則] 每組一欄；組名用強調色粗體當欄頭，項目用純文字，不加框或填色 — sources/2026-11-24-artofslide-arms-race fig-04（品牌對應：組名用 accent_text、30pt 粗體；各組同等重要時整組算一個焦點；要強調某一組時，其他組名改用 heading，見 [[principles/color-allocation]] 焦點確認規則）
- [觀察｜設計通則] 欄與欄之間用細虛線分隔 — sources/2026-11-24-artofslide-arms-race fig-04
- [觀察｜設計通則] 跨組的共通項目放在底部，用一條括號狀細線把所有欄包住 — sources/2026-11-24-artofslide-arms-race fig-04
- [觀察｜設計通則] 要強調的組用淡色底＋細框，見 [[components/callout-box]] — sources/2026-11-24-artofslide-arms-race fig-04

## 文字上限
> 依 brand.yaml text_capacity 推算（估計）：全寬每行 30 字（內文 28pt）／36 字（24pt）；半寬 14／17 字；標題下可用 9／10 行。小標 30pt 約為 28pt 字數的 0.93 倍，標題 42pt 約 0.67 倍。
- 3 組分欄：每行約 9 字（28pt）／11 字（24pt）；組名（30pt）約 8 字
- 每組約 8 行：4 個項目時，每項約 2 行，約 18 字（28pt）
- 跨組共通項目放底部一列，用全寬計算

## 常見錯誤
- 組、項目每一層都加填色框，最後重點只能再加粗紅框 — sources/2026-11-24-artofslide-arms-race fig-02（來源說明）

## 代表範例（最多 3 個）
- [[sources/2026-11-24-artofslide-arms-race]] fig-05 — Before／After，After 可直接套用
