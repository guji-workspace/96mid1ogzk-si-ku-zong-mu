# vol14 沙箱：seed_admit 加 context_guard_ref_prefer: true（只读材料，不存包不推库）

- 沙箱：仅在 /home/user/scratch-a30/sandbox-ref-prefer 里改了 vol14 册 yaml（params.seed_admit 加 context_guard_ref_prefer: true），用 `--from seed_admit --to seed_admit` 重落 seed_admit，正式产物未动。
- 对比基线：当前 v0.5.9 正式产物（products/vol14）。

| | 格 | 送审 | 人审率 | 机器放行 |
|---|---|---|---|---|
| v0.5.9 当前 | 38106 | 246 | 0.65% | 37860 |
| 沙箱 ref_prefer | 38106 | 248 | 0.65% | 37858 |

- 新降审 2 格（admit 由真变假，doubt 含 ctx_guard_ref）：186:3:6 一→綱、186:3:15 二→秋（见 newly-demoted-ctx_guard_ref.tsv）。
- 相对 v0.5.7，放行字变剩 20 格（cells 格式在 vol14-cells-refprefer.tsv，flip=是）。
