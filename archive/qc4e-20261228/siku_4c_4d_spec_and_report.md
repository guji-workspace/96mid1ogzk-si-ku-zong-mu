# 四库总目（`96mid1ogzk`）4c 与 4d 正式定义、指标与实测报告（2026-12-28）

## 一、4c 字形库自检：正式定义与采集规范

- **目标**：校验本书字形库活跃刻例（排除 `glyph_evictions`）的**锚定完整性（`u`）**、**库标与现行 `book-text` 一致性**、**来源可靠性**与**几何异常**。
- **输入真源**：D1 `glyph_instances` + `glyph_admissions`（left join，排除 `glyph_evictions`）+ `open-guji/book-text` `default/*.char.json`。
- **注意坑点（本次实测已踩并修）**：`glyph_instances.source_id` 在 v2 管线里统一写 `v2`，**不能从 `source_id` 解析册号**，必须从 `instance_id` 中提取 `vol(\d+)`。
- **建议注册的 SCADA / TVQ 指标键**（前缀 `BOOK.<id>.ALL.LIB4C.*`）：
  | 指标键 | 定义 | 好方向 | 单位 |
  |---|---|---|---|
  | `ACTIVE_INSTANCES` | 排除撤库后的活跃刻例总数 | — | count |
  | `U_COVERAGE_RATE` | 带稳定 `u` 的活跃刻例占比 | max | 0–1 |
  | `MISSING_U_CNT` | 缺 `u` 的刻例数（失锚风险） | min | count |
  | `BT_MATCH_RATE` | 按 `u`（退回 `a`）与现行 `book-text` 同字占比 | max | 0–1 |
  | `LABEL_DIFF_U_CNT` | 按 `u` 精确命中但 `label != bt_char` 的条数 | min | count |
  | `LABEL_DIFF_ADDR_CNT` | 仅按旧地址 `a` 命中且异标的条数 | min | count |
  | `MISSING_CELL_CNT` | 在现行 `book-text` 查不到的孤儿刻例数 | min | count |
  | `STALE_PROV_ACTIVE_CNT` | 带过期来源标记（如 `human_stale_*`）仍活跃的刻例数 | min | count |
  | `GEOM_FLAG_CNT` | `TINY_W` / `TINY_H` / `LOW_INK` / `HIGH_INK` / `VERY_WIDE` 异常数 | min | count |
- **出口门禁**：复抽送审 A 档 60 格错 ≤ 3；`MISSING_U_CNT` / 失锚原标错 = 0。

### 4c 实测结果（全量 52,231 条活跃刻例）
- JSON 指标：[siku_4c_metrics.json](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b829d4e0-4c3a-4876-91f1-a9a0d1bd087a/siku_4c_metrics.json)
- 问题明细 TSV（2,616 行）：[siku_4c_glyph_audit_20261228.tsv](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b829d4e0-4c3a-4876-91f1-a9a0d1bd087a/siku_4c_glyph_audit_20261228.tsv)

| 指标 | 数值 | 说明 |
|---|---:|---|
| 活跃刻例总数 | **52,231** | `glyph_instances` 53,508，剔除已撤 |
| 带 `u` 覆盖率 | **97.87%** | 有 `u` 51,120 / **缺 `u` 1,111** |
| 与 `book-text` 同字（`MATCH`） | **49,675（95.11%）** | 按 `u` 同字 49,216 + 按 `a` 同字 459 |
| 异标（`LABEL_DIFF`） | **580（1.11%）** | **按 `u` 精确异标仅 103**；按旧地址 `a` 异标 477（集中 `vol 01`: 370、`vol 02`: 88） |
| 孤儿刻例（`MISSING_CELL`） | **1,976** | 现行 `book-text` 无对应格（多为旧切分删格/重编未撤） |
| `human_stale_20260917` 仍活跃 | **58** | 其中 **2 条** `LABEL_DIFF`（如 `02:108:7:18 u=17527 lib=巳 bt=已`） |
| 几何异常 | **8** | `TINY_H`: 7、`LOW_INK`: 1 |

**4c 新发现的高价值样例**：
- `01:106:9:15 (u=15655)`：`lib=土` vs `bt=士`（`human`，形近字矛盾）
- `02:108:7:18 (u=17527)`：`lib=巳` vs `bt=已`（`human_stale_20260917`）
- `02:9:8:10 (u=1378)`：`lib=卑` vs `bt=𤰞`（`auto`，符合「无点录 `𤰞`」口径，库标可同步改）
- `03/04` 多条 `lib=刋` vs `bt=刊`、`01/02` 多条 `lib=删` vs `bt=刪`、`岀/出`、`屛/屏`（归一键同步滞后）

---

## 二、4d 独立参校本对照：正式定义与采集规范

- **目标**：用**独立于管线**的参校本（殿本用 `wyg-cd`）与现行 `book-text` `default/` 逐卷对齐，**专找 4c 看不到的书文错字与可恢复缺字（`□`）**。
- **输入真源**：`open-guji/book-text` `default/*.char.json` vs `wyg-cd/*.md`（99/99 册全量）。
- **建议注册的 SCADA / TVQ 指标键**（前缀 `BOOK.<id>.ALL.REF4D.*`）：
  | 指标键 | 定义 | 好方向 | 单位 |
  |---|---|---|---|
  | `VOLS_COMPARED` | 完成对齐的册数 | max | count |
  | `ALIGN_COVERAGE_RATE` | 与独立参校本精确匹配的汉字占比 | max | 0–1 |
  | `LACUNA_RECOVER_CNT` | `default` 为 `□/〓/▣` 且两侧 2 字吻合、`wyg-cd` 有真字的数量 | min | count |
  | `ISOLATED_SUB_ALL_CNT` | 两侧各 2 字精确吻合的单字替换总数 | min | count |
  | `ISOLATED_SUB_RARE_CNT` | 全书字对频次 ≤ 3 的孤立单字替换数（高纯度真错候选） | min | count |
- **出口门禁**：参校通道放行格抽 60 格书文错 ≤ 3；`LACUNA_RECOVER_CNT` 核图清零。

### 4d 实测结果（全量 99 册 / 2,608,864 字）
- JSON 指标：[siku_4d_metrics.json](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b829d4e0-4c3a-4876-91f1-a9a0d1bd087a/siku_4d_metrics.json)
- 候选清单 TSV（1,353 行）：[siku_4d_ref_diff_20261228.tsv](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b829d4e0-4c3a-4876-91f1-a9a0d1bd087a/siku_4d_ref_diff_20261228.tsv)

| 指标 | 数值 | 说明 |
|---|---:|---|
| 对比册数 | **99 / 99** | 覆盖全书 2,608,864 字 |
| 精确对齐覆盖率 | **98.92%** | 匹配 2,580,617 字（质量极高） |
| **`LACUNA_RECOVER`（`□` 可恢复）** | **2** | **全书 260 万字里仅剩 2 格！已核原图全部确认！** |
| 孤立单字替换（全部） | **26,179** | 绝大部分为稳定异体/版本习惯（如 `卷/巻 2769`、`類/𩔖 2554`、`別/别 2479`、`已/巳 1898`、`刊/刋 1355`、`𠮓/變 1106`） |
| **孤立单字替换（罕见 ≤ 3 次）** | **1,351** | 最高信噪比的真错候选池（含如 `01:67:1:9 富/當`、`01:67:9:9 筍/笱`、`01:70:4:4 鴻/鳩`） |

**4d 刚核图确认的 2 格真缺字恢复**：
- **`06:39:3:12`（`u=6068`）**：`寓理於□後天因` → 原图可见残损的 **`易`**（与 `wyg-cd` 一致）
- **`35:67:8:4`（`u=10647`）**：`一事旋□篋笥撮` → 原图清晰可见磨损的 **`貯`**（与 `wyg-cd` 一致）
