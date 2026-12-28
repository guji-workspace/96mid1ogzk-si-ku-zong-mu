# cv0.5.9-c17 vol15 整条重跑（未存包，停在 diff）

- 册：vol15（《春秋類·卷三十一~三十二》，154 页）
- 状态：整条 pipeline 跑完，15 步全新鲜，0 失败。停在 diff：未 `products pack push`，未 `db sync`。
- 版本：cv 0.5.9（a8779fe），语料 17（底库 8，册 17），人裁指纹 h1:4751:cc776994c322195e
- 基线：cv 0.5.7 / 语料 16（包 `cv0.5.7-c16-g-cc7769-v057first`）

## 命令

- 原图：`ia_download_zongmu.py --vols 15`，转 8-bit RGB PNG 为 `data_full/zongmu/vol15/1.png…154.png`
- 册 yaml：`corpus: 17`，`cv_version: "0.5.9"`
- `guji corpus pin --vol vol15 --from-n 16 --global-ver 8 --book-ver 17 --note "vol15 整条重跑 cv 0.5.9 + 语料 v17"`
- `guji pipeline keben_body_v2 vol15 --jobs 4 -w <书目录>`
- `guji products pack fetch vol15 --to <S>/base`；`guji products diff vol15 --a <S>/base --b <书目录>/products`

## 结果（diff）

| | 格 | 送审 | 人审率 | 机器放行 |
|---|---|---|---|---|
| 基线 cv0.5.7 c16 | 24258 | 268 | 1.10% | 23990 |
| cv0.5.9 c17 | 24216 | 143 | 0.59% | 24073 |

- 变了的列：cells 50、text 36、state 10、geom 73
- 逐格：admit→review 18、review→admit 81、切没了 89、切没了·原是送审 69、放行字变 9、新切出 47、新切出·送审 7

## 产物文件

- `vol15-cells.tsv`：逐格，新旧 bbox IoU≥0.5 配对，放行字变标「是」，列 new_channel、new_provenance、group、group_mode、cov、ctx_margin
- `vol15-group_flow.tsv`、`vol15-columns.tsv`、`vol15-diff-report.md`
- `flip-crops/`：放行字变 9 格，新旧各一张（`_a` 基线，`_b` 新版），用 `core.anchor.crop_patch` 裁，bbox 原点在右上
- `seed_admit_dump.tsv`：放行字变格的逐字段 dump（`dump_cells.py`）
- `export_pairs.py`、`dump_cells.py`：导出脚本
