# vol14 诊断：影子闸、整理本对位、dump 修正（只读）

## ① 影子闸 judge（v0.5.9 重现，conf_thr 0.8，模型 shadow_gate_v1）

| 格 | 版本 | 当前字（判时） | 影子 pick | conf | cur_conf | 结论 |
|---|---|---|---|---|---|---|
| 98:7:17 | v0.5.7 | 𣏌 | 𣏌 | 0.908 | 0.005 | 记录里是 veto（differs）。判时 cur=相 |
| 98:7:17 | v0.5.9 | 相 | 𣏌 | 0.791 | 0.005 | 不降级：conf 低于 0.8 |
| 215:9:17 | 两版 | 㳫 / 書 | 杳 | 0.50 / 0.51 | — | 不降级（differs_below_thr） |
| 117:9:21 | v0.5.7 | 牽 | 牽 | 0.963 | 0.963 | agree，不降级 |
| 117:9:21 | v0.5.9 | 事 | 牽 | 0.731 | 0.025 | 不降级（differs_below_thr） |

注意：这里是离线重现，用的是产物里的最终字；线上 shadow 在 coord/lane 之前判，cur 取当时的字，所以 v0.5.7 那一行的 cur 与这里不同，conf 也因上游信号（rare、lib）不同而不同。影子降级只在 conf≥0.8 时发生，v0.5.9 里三格都没有降级。

## ② 整理本对位为何不同

- 两版对位参考的语料指纹不同：v0.5.7 是 `corpus-v16`，v0.5.9 是 `corpus-803c25883898c046`。参考文本（语料 v17）变了，对位结果跟着变。
- layout_prior 没有影响这几页：row_segment 的列几何（n_body_slots、ref_w、period、content_x）两版逐字相同。
- 117 列 9：v0.5.7 对位到 slot 21（牽，equal）；v0.5.9 对位在 slot 20 结束，slot 21 没有 align_char。原因是参考文本变了，ngram 锚定后末端不再对上。
- 227、215 同理。215:9:17 两版都没有 align_char。
- 60:1:5：v0.5.7 是 拱（replace，ref_run 1），v0.5.9 是 撰（equal，ref_run 1）。参考文本变了，撰成了对位字。

结论：对位差异来自语料 v16→v17 的参考文本改变，不是 layout_prior，也不是 row_segment 的切分。要确认是 v17 哪个参考文件改了，需要拿 v16 的参考文件逐行对比，这一步我没做完。

## ③ dump 修正
103:3:3 的 B 侧现在取 id_b（vol14:103:3:4）：B 的字是 百（context，margin 0.7446，glyph top 百:0.958）。
