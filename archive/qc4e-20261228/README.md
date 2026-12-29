# 4e 质量控制基线与收尾报告（2026-12-28）

本目录按 `4f` 归档规范（可归档历史数据统一放 GitHub 工作仓 `archive/`，不放 R2）保存殿本《欽定四庫全書總目》（`96mid1ogzk`）2026-12-28 全量 `4e` 质检结果与门禁快照。

## 文件索引

| 文件 | 说明 |
|---|---|
| `qc4e_gates_20261228.json` | 正式 `guji_manager.qc4e check-gates` 汇总结果（`overall: FAIL`，见下方遗留项） |
| `siku_4c_metrics.json` | 4c 字形库元数据核查指标（52,231 条活跃刻例） |
| `siku_4c_visual_metrics.json` | 视觉 4c 切片余弦聚类指标（11,316 切片 / 1,197 簇，`mean_loo=0.9501`） |
| `siku_4d_metrics.json` | 4d 独立参校本（`wyg-cd`）对齐指标（99/99 册，精确对齐 98.92%） |
| `siku_index_meta.json` | `book-text` `default/index.json` 元数据快照 |
| `siku_4c_4d_spec_and_report.md` | 4c 与 4d 详细报告 |
| `siku_closeout_and_seg_repair_plan.md` | `seg_defect` + 选字排查与坐标修复清单 |

## 待收尾遗留项（如实记录）

1. **`GLYPH_STALE_PROV_DIFF_CNT = 2`（FAIL 项）**：2 条活跃 `human_stale_20260917` 刻例与现行 `book-text` 异标（如 `02:108:7:18 u=17527 lib=巳 bt=已`），需走正常撤库/更新流程处理。
2. **`agy/siku-u-backfill`（48,107 行）**：此前直写 D1 未更新校验值导致拉库失败、派单暂停，**待 CV0 复核**决定撤回或按正常推库流程认下。
3. **`agy/siku-seg-fix`（5 行）**：直写已撤回，4 行已走正常流程重写，**`27:137:7` 留待审**。
4. **`卑 / 𤰞`**：存在 4 条更晚的 `reader` 投票选 `卑`（早先 AI 批选 `𤰞`），留待人裁定案。
5. **`GLYPH_LABEL_DIFF_U_CNT = 103`（WARN 项）**：按 `u` 精确命中但库标≠`book-text`（多为归一键滞后如 `刋/刊`、`删/刪`）。
6. **`VISUAL_OUTLIERS_LT_035 = 1`（WARN 项）**：`v2:44:84:9:21 春`（`0.3285`，切片吞左外框，正文无误）。
