# 96mid1ogzk 《欽定四庫全書總目》武英殿刻本

| | |
|---|---|
| book-index 条目 | [`96mid1ogzk`](https://www.kaiyuanguji.com/book-index?id=96mid1ogzk)（book-index 里作 `Book/g/z/k/96mid1ogzk-欽定四庫全書總目武英殿刻本.json`） |
| 所属作品 Work | `d59dh3vo9af4`《欽定四庫全書總目》 |
| 所属丛编 | `8rlcsybg2hhd` 武英殿刻書叢編 |
| 底本 | 浙大 CADAL 600dpi 扫描（IA `06061300.cn` 起连续编号，CText 影像库镜像） |
| 来历 | `siku-zongmu-workspace` `c5ac413`（2026-09-20）；该仓已删，史见 [ORIGIN.md](ORIGIN.md) |

《欽定四庫全書總目》武英殿刻本数字化工作区。**这里放这本书的数据，不放引擎代码**——
识别引擎在 [open-guji-cv](https://github.com/open-guji/open-guji-cv)。

本目录即引擎所认的 `GUJI_WORKSPACE`。路径勿手抄，从 id 取：
`export GUJI_WORKSPACE=$(python3 ../scripts/ws.py path 96mid1ogzk)`

## 为什么分仓

引擎仓原本自带这本书的全部数据（原图 134 MB、字形库 88 MB、产物 86 MB），
加上历史里几十个 `glyph.db` 版本（每个 74–82 MB），clone 一份要 3.59 GB。
引擎不该自带某一本书的数据，于是拆开。

## 目录

| 路径 | 内容 | 体积 |
|---|---|---|
| `data_full/zongmu/` | 原图。2026-10-23 起不进 git，在 R2 页表 `96mid1ogzk/01`–`20`（含 IA 源件 zip），`guji source pull vol03 -w <本目录>` 取 | 385 MB |
| `output/glyph_store/` | **字形库真源**：16,557 张刻例 PNG + JSONL。进 git，不可再生 | 88 MB |
| `output/glyph.db` | 库的 SQLite 索引。**不进 git**，可从 glyph_store 重建 | 96 MB |
| `output/vol01/` `vol02/` | v2 产物 | 84 MB |
| `output/vol01_v2view/` | v2 审查视图 | 2.4 MB |
| `output/book9/` | v1 时代的产物（book9 就是本书卷首一），留作备查 | 58 MB |
| `corpus/` | 整理本：`zongmu_wenyuange_wikisource.txt`（现役，维基文库《文淵閣四庫全書》全本，2026-09-11 起 pipeline 唯一语料）；另两份旧语料已退役备查。2026-10-20 起在中心库（`guji db pull` 拉到数据目录），本仓已删 | — |
| `books/` | 册配置 `vol01.yaml`–`vol10.yaml` | — |
| `review/` `feedback/` | 人工审查的批次与裁断 | 16 MB |
| `reports/` | vol01、vol02 的报告 | 9 MB |
| `config/variants/books/` | 本书用字账（异体三层表的中间层） | 70 KB |

## 怎么用

引擎通过 `GUJI_WORKSPACE` 指到这里：

```bash
cd /path/to/guji-workspace
export GUJI_WORKSPACE=$(python3 scripts/ws.py path 96mid1ogzk)
cd /path/to/open-guji-cv
guji pipeline keben_body_v2 vol01 --pages dev_set
```

也可以只指某一项（优先级高于 `GUJI_WORKSPACE`）：

```bash
export GUJI_GLYPH_DB=/path/to/glyph.db
export GUJI_GLYPH_STORE=/path/to/glyph_store
export GUJI_RAW_ROOT=/path/to/images
```

什么都不设时，引擎用它仓内自带的小样本库——够跑测试，跑不了真书。

## 重建库索引

`glyph.db` 不进 git（二进制，历史会撑爆仓库）。clone 之后要先重建：

```bash
cd /path/to/open-guji-cv
GUJI_WORKSPACE=/path/to/guji-workspace/96mid1ogzk-欽定四庫全書總目武英殿刻本 \
  python -m open_guji_cv glyph-db rebuild --store $GUJI_WORKSPACE/output/glyph_store
```

## 纪律

**字形库是不可再生的人工产出。** 16,557 条刻例里，人裁确认的那部分代表了
上千次逐字判断。动它之前：

- 改判走「撤库 + 重放」，不要直接覆盖（`admit_instance` 的幂等闸是防重复入库的，
  不是改判入口——这个坑咬过三次）
- 同步真源用 `scripts/snapshot_glyph_store.py --force`，**别直接调 `glyph-db export`**
  （那条路径会建空库、读到 0 行、把 store 里的 PNG 全当孤儿删掉）
- 字形与释读分开存：`shape` 进字形索引，`reading` 进释读列，整理本字永远不覆盖 `char`

## 相关文档

进度与设计文档在 overview 仓 `项目进展/图片初步数字化/`，
正本技术文档在 open-guji-cv 的 `.claude/doc/`。

## 经验

人写的经验、实验记录、决定记录在 [经验/README.md](经验/README.md)（索引）。

## 归档

已退役的早期产物（`book9`、`vol01`、`vol02`、各轮自评、早期 `reports/` 与 `experiments/`）已于 2026-12-28 迁入 [`archive/`](archive/README.md) 集中保存；2026-09 的 `feedback/*.bak-*` 临时备份已清理。

**4f 归档状态（2026-12-29）**：本书已完成 `4e` 质检与 `4f` 分层归档，**正式转入 `GM6` 归档后反馈与持续迭代（不再整册重跑）**。
- 质检基线与逐图核实：[`archive/qc4e-20261228/`](archive/qc4e-20261228/README.md)
- SCADA 监控与报警闸门：[`open-guji-core/guji-scada#26`](https://github.com/open-guji-core/guji-scada/pull/26)、[`#29`](https://github.com/open-guji-core/guji-scada/pull/29)
- 待正常推库落地的 2 条尾项：`v2:44:84:9:21 春`（撤例 JSONL 已备）、`27:137:7 目`（`manual-cells` 待正式钉入）。
