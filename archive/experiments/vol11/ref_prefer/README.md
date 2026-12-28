# vol11 context_guard_ref_prefer 实验（只读交数据）

- 基线：cv v0.5.9 + 语料 v17 的 seed_admit（正式产物备份，未存包）。
- 实验：册 yaml `params.seed_admit` 加 `context_guard_ref_prefer: true`，`guji pipeline keben_body_v2 vol11 --from seed_admit --to seed_admit`，其余步不变。
- 没有存产物包、没有推库。跑完后已恢复 v0.5.9 正式产物与原 yaml（见下）。

## 汇总

| | v0.5.9 基线 | ref_prefer |
|---|---|---|
| 送审（admit=false） | 104 | 105 |
| 放行 | 17584 | 17583 |

变化 5 格（cells_changed.tsv）：
- 放行→送审 1 格：vol11:21:1:12，象→送审，doubt=ctx_guard_ref。
- 放行字变 4 格，都是 channel 从 context 改为 coord_fallback（doubt=lane_coord_fallback）：
  - 34:1:3 在→衽
  - 62:1:15 藏→𧃲
  - 67:1:10 則→朗
  - 83:1:6 正→丘（没有降审，回到 v0.5.7 同格的字「丘」，仍放行）

## 复现
- 比对是临时脚本，没有随结果提交；要复现时按 cell_id 读两边 seed_admit 比较 admit、char、channel。
- 比对键是 cell_id（seed_admit 的位置 ID），不做 bbox 配对；这里的数字是同一批产物之间的比较，不是跨版本的。
