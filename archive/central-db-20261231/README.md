# 中心库归档（2026-12-31）

四库总目整本归档时，从中心库（D1）导出并删除的待审、决定、裁定表。恢复、核对见 guji-manager v0.8.225 的 `guji db restore-book`。

| 文件 | 表 | 行数 |
|---|---|---|
| pending_items.jsonl.gz | 待审条目（全部历史版本） | 17,309 |
| text_decision.jsonl.gz | 单字决定（人裁、AI、机器、读者） | 82,801 |
| ctx_ruling.jsonl.gz | 大模型文意裁定 | 61,273 |
| decision_void_log.jsonl.gz | 决定作废记录 | 1,260 |
| events.jsonl.gz | 旧裁定事件（含 rulings、vision 流） | 5,790 |

- 格式：每行一个 JSON 数组，列顺序见 manifest.json 的 `cols`；manifest 记行数、行哈希和（各行 sha256 相加模 2^256，整数值的浮点写成整数）、gz 哈希。
- 导出时刻在 manifest 的 `_meta.at`。导出之后只有一类改动：2,404 条「已确认未落地」的决定里 2,399 条被标成已处理（`consumed=1`，版本 `noop-archive-20261231`，清单在 ai-team 外的项目报告里），备份里仍是未标状态。
- 完整 30 张表（含字形库、锚点、身份账等）另存在私有备份桶 `openguji-private-backup/book-archive/96mid1ogzk/20261231/`。
- 对账：最终决定与 book-text 约 2,100 格字不一致（多为刊/刋、別/别、删/刪、巳/已异体），用户 12-31 决定不再查，以现有 book-text 为准。
