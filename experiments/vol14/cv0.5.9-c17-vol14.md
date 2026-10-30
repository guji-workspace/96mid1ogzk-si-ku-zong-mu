# cv0.5.9-c17 vol14 整条重跑（未存包，停在 diff）

## 基本信息

- 册：vol14（《春秋類·卷二十八~三十》，238 页）
- 状态：整条 pipeline 跑完（15 步全新鲜，0 失败）。按协调者指令停在第 10 步 diff：未 `products pack push`，未 `db sync`。
- 基线：cv 0.5.7 / 语料 16 的产物（包 `products/siku-zongmu/vol14/cv0.5.7-c16-g-cc7769-v057-full`，`pack fetch` 取回）

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 |
|---|---|---|---|---|---|
| 0.5.9 | a8779fe | 17（底库 8、册 17） | 8 | — | h1:4751:cc776994c322195e |

## 命令

- 原图：`ia_download_zongmu.py --vols 14`（tif.zip），转 8-bit RGB PNG 为 `data_full/zongmu/vol14/1.png…238.png`
- 册 yaml：`corpus: 17`、`cv_version: "0.5.9"`
- `guji corpus pin --vol vol14 --from-n 16 --global-ver 8 --book-ver 17 --note "vol14 整条重跑 cv 0.5.9 + 语料 v17"`
- `guji pipeline keben_body_v2 vol14 --jobs 4 -w <书目录>`
- `guji products pack fetch vol14 --to <S>/base`
- `guji products diff vol14 --a <S>/base --b <书目录>/products --out <S>/diff-vol14`

## 结果（diff）

| | 格 | 送审 | 人审率 | 机器放行 |
|---|---|---|---|---|
| 基线 cv0.5.7 c16 | 38248 | 355 | 0.93% | 37893 |
| cv0.5.9 c17 | 38106 | 246 | 0.65% | 37860 |

- 两边都有的页：238
- 变了的列：cells 87、text 68、state 14、geom 107
- 逐格变化：admit→review 31、review→admit 92、切没了 223、切没了·原是送审 77、新切出 81、新切出·送审 29
- **放行字变 24 格**（两边都放行、字不同），逐格对照见 `vol14-cells.tsv`（`flip=是`），字块图见 `flip-crops/`（`_a` 基线、`_b` 新版，用 `core.anchor.crop_patch` 裁，bbox 原点在右上）

## 产物文件

- `vol14-cells.tsv`：逐格（新旧按 bbox IoU≥0.5 配对），放行字变标「是」，带字组、cov、ctx_margin
- `vol14-group_flow.tsv`：按通道统计放行 / 送审或弃权
- `vol14-columns.tsv`、`vol14-diff-report.md`：diff 原始报告
- `flip-crops/`：24 格 × 新旧两张
