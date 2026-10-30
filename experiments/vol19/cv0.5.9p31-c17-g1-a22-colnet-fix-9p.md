# cv0.5.9p31-c17-g1-a22-colnet-fix-9p

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| border_detect | 2 | 0.5.9+31 | 10-23 14:32 → 10-23 14:32 | 0.1 分 |
| border_detect_gate | 2 | 0.5.9+31 | 10-23 14:32 → 10-23 14:32 | 0.0 分 |
| seal_detect | 2 | 0.5.9+31 | 10-23 14:32 → 10-23 14:32 | 0.0 分 |
| column_warp | 2 | 0.5.9+31 | 10-23 14:32 → 10-23 14:32 | 0.0 分 |
| column_gate | 2 | 0.5.9+31 | 10-23 14:32 → 10-23 14:32 | 0.0 分 |
| row_segment | 2 | 0.5.9+31 | 10-23 14:32 → 10-23 14:33 | 0.4 分 |
| row_segment_gate | 2 | 0.5.9+31 | 10-23 14:33 → 10-23 14:33 | 0.0 分 |
| cell_shrink | 2 | 0.5.9+31 | 10-23 14:33 → 10-23 14:33 | 0.0 分 |
| glyph_match | 2 | 0.5.9+31 | 10-23 14:33 → 10-23 14:33 | 0.2 分 |
| rare_candidates | 2 | 0.5.9+31 | 10-23 14:33 → 10-23 14:33 | 0.1 分 |
| align_ref | 2 | 0.5.9+31 | 10-23 14:33 → 10-23 14:33 | 0.1 分 |
| context_decide | 2 | 0.5.9+31 | 10-23 14:33 → 10-23 14:33 | 0.0 分 |
| seed_admit | 2 | 0.5.9+31 | 10-23 14:33 → 10-23 14:34 | 0.4 分 |

## 基本信息

- 册：vol19
- 存包：2026-10-23T23:37:49Z
- 基线（存包时该册的 main）：`cv0.5.7-c16-g-cc7769-full`
- 包：`products/siku-zongmu/vol19/cv0.5.9p31-c17-g1-a22-colnet-fix-9p`（40 个文件，0.1 MB）；取回 `guji products pack fetch vol19 --label cv0.5.9p31-c17-g1-a22-colnet-fix-9p --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.5.9+31 | db0e7f81d8c4 | 17 | 8 | 1 | — | siku-zongmu@main:95038（2 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部·樂類·卷三十八~三十九（IA 06061318.cn），vol19；164 页（IA imagecount；第 1 页为书脊标签）。
# 2026-10-22 新册立档（从 vol10 配置派生，去掉 vol10 专属 preclean/版面先验；bottom_gap/period_prior 待 Step1–2 后 calibrate 补）。
id: vol19
title: 欽定四庫全書總目·經部·樂類·卷三十八~三十九（vol19）
corpus: 17
glyph_pin: 1
cv_version: "0.5.9"
edition: keben
raw_dir: data_full/zongmu/vol19
raw_pattern: "{page}.png"
expected_cols: 9
chars_per_line: 21
dev_set: []

# 2026-10-22 guji calibrate vol19 --pages all --with-bottom-gap（整册原图现算中位）；period_prior 待 column_gate 后补测。
bottom_gap: 331
period_prior: 113   # column_warp 后 calibrate 实测（正文页中位）

# Step9-9.3 对勘的证人（整理本）。来历与质量分级见 overview 仓
# 项目进展/图片初步数字化/进度/Step9-结果整理/05-整理本清单.md（唯一真相源）。
# quality 用于多证人不一致时加权，不是简单多数。
references:
  # 用户 2026-09-13 订正：这份**是四库光盘版**，不是维基文库抓取的文淵閣本。
  # 待改名 siku_guangpan.txt——改名会让语料指纹变、align_ref/context_decide
  # 全部产物过期，所以要跟一次重跑合并做（见 05 卡 §四）。
  - file: siku_daizhige.txt
    quality: best
    label: daizhige逐列本（P #195：光盘版同源更全版，含列格位、双行小注、抬头）
    line_is_column: true
  - file: zongmu_wenyuange_wikisource.txt
    quality: mid
    label: 四库光盘版
    # 它的一行 = 我们刻本的一列（行首两格版式留白不录，19 字）。实测 vol01
    # 列首命中行首 94.7%、命中者列长相等 87.2%，据此可做独立于字符对齐的丢格检测。
    line_is_column: true
codepoints:
  內: 内
  别: 別
  岀: 出
  巻: 卷
  即: 卽
  歷: 厯
  晩: 晚
  𡌨: 埤

# Step5-b 真刻例多原型档（R2/T11「开关转正」→「转正二」，2026-09-27）。四庫十册
# 共用同一份 output/glyph_store（十册同一工作区），`stores` 缺省即指它——开着就是
# 拿全部四庫已确认的真刻例互相垫底。北行日錄（另一工作区）不借这份库，保持关，
# 见 5b-生僻字候选/任务书-R-5b指纹按书与四庫开档.md。
font:
  real_proto:
    enabled: true
  # 2026-10-22 特殊符号进候选集（用户定直接开、不重算，等整体重算时生效；cv doc/design/特殊符号进字符候选集-设计.md）：
  # 5-b 字表收 ○◎●□■△▲⊙，配下面 seed_admit.symbol_review。回退：删掉这两段，Step5-b 起重跑。
  charset:
    symbols: true

# 己／已／巳 三方一致闸（2026-09-27，用户在 overview#11 问「为什么不能打开开关」后开启）：
# 整理本、库、上下文三方不一致的己已巳格改送人审。vol03 实测放错 9→5、多送审 31 格。
# 回退：删掉这段或改 false，重跑 seed_admit。
params:
  row_segment:
    layout_prior: corpus/daizhige/layout_slots.jsonl   # 2026-10-23 补齐 vol11–20 格位表后打开（Sheldon：layout_prior 一律开）
  seed_admit:
    context_guard_ref_prefer: true
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm, mz, yr, qg, sb, js, em, fc, mb, kan, jiw, qx, dx, zx, qy, xu, ce, jiao, qik, lih, jue, wei, shuo, yi_560, lv, zheng, zy, sy, sz, gm, xb, nei, bie, chu, juan, wan]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来；2026-10-22 v0.5.6 加 zy sy sz gm xb 与码位归一 nei bie chu juan wan   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
    # 2026-10-19 用户定（重跑 vol04-10 线程决策卡）：照 vol07 补齐四库标准开关批 v1 与 rare_ref。回退：删掉本段重落 seed_admit。
    rare_ref: true
    shadow_veto: true
    shadow_conf: 0.8
    lane_witness3: true
    lane_coord: true
    lane_seal: true
    context_guard_diff: true
    context_guard_ref_blank: true
    symbol_review: true          # 特殊符号送审（见上面 font.charset.symbols）
    seal_blank_page: true

# 铁证放行通道（四库标准开关批 v1；2026-10-19 用户定照 vol07 补）
iron_gate: true
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-10-24T00:06:58Z ★ 标为 main
