# cv0.4.9-c9-g-82293e-layout-prior

## 摘要

**目的**：Step3 逐列格位约束 `row_segment.layout_prior`（row_segment 1.22）在 vol06 上的正式结果，作为该册新 main 基线（用户 Sheldon 2026-10-20 定）。

**怎么跑**：代码 open-guji-cv 正式版 v0.4.9（99120bd4），语料库 v9，中心库册配置原样（已开 layout_prior）。从基线包 `cv0.4.7p9-c2-g-82293e-baseline` 起，`pipeline keben_body_v2 --to seed_admit`，不加 --force，按指纹只重算过期的步。Step2 交接闸到 Step4（column_gate～cell_shrink）是本会话早些时候用 dev@816739b 跑的（manifest 里 cv 记为「—」），这几步的代码与 v0.4.9 相同，指纹判新鲜没有重算；Step5–7 用 v0.4.9 跑。

**切分对照**（同一份切分代码，Step1–2 共用，只把 layout_prior 关／开各跑一遍 Step3–4；第 4 页起与 daizhige 逐列本比）：
- 逐格：95.17% → 98.77%  修好 47  改坏 0
- 字数：96.86% → 99.08%  修好 30  改坏 1
- 穿字格线：A 550  B 525；B 多的列 0，B 少的列 15
- 改坏列（看图）：正文页 1 列：p94 c6「二劉非因…」列首「二」上横被当列端框线残渣记空、下横并进「劉」格，「二」丢失且不进送审（劉照常放行），已交切分规则线修；卷端 p3 c1「四庫全書」并格（进送审）

**结果**（基线包 → 本包）：送审 218 → 174。这个送审数里混着代码 0.4.7/0.4.8 → 0.4.9、语料库升 c9、中心库新增人裁的变化，只看切分效果以上面的对照为准。

**结论**：layout_prior 在正文页几乎只修不坏，标为 main。卷端页（底纸斑驳、书名大字）仍会把相邻字并格，这些格都进送审。六册汇总见 M12 项目 `m12/vol05-10-layout_prior-对照.md`。

**结果**：送审 218 → 174（人审率 0.93% → 0.74%）；变了的列 cells 36、geom 10、state 37、text 13；放行字变 1、admit→review 5、review→admit 23

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 150 | 0.4.4+8 | 10-19 04:01 → 10-19 04:01 | 0.0 分 |
| column_warp | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:07 → 10-19 06:49 | 0.8 分 |
| border_detect_gate | 150 | 0.4.4+9+dirty | 10-19 06:49 → 10-19 06:50 | 0.6 分 |
| column_gate | 150 | — | 10-20 14:50 → 10-20 14:51 | 0.7 分 |
| row_segment | 150 | — | 10-20 14:51 → 10-20 14:53 | 7.8 分 |
| row_segment_gate | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:25 → 10-20 14:53 | 0.1 分 |
| cell_shrink | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:25 → 10-20 14:54 | 2.5 分 |
| border_detect | 150 | — | 10-20 15:06 → 10-20 15:07 | 3.5 分 |
| glyph_match | 150 | 0.4.9 | 10-20 16:20 → 10-20 16:24 | 13.8 分 |
| align_ref | 150 | 0.4.9 | 10-20 16:24 → 10-20 16:24 | 0.2 分 |
| context_decide | 150 | 0.4.9 | 10-20 16:24 → 10-20 16:24 | 0.1 分 |
| seed_admit | 150 | 0.4.9 | 10-20 16:24 → 10-20 16:25 | 1.9 分 |

## 基本信息

- 册：vol06
- 存包：2026-10-20T23:26:22Z；说明：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol06/cv0.4.9-c9-g-82293e-layout-prior`（1813 个文件，5.8 MB）；取回 `guji products pack fetch vol06 --label cv0.4.9-c9-g-82293e-layout-prior --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.9 | 99120bd41692 | 9 | — | — | h1:3448:82293ec0aec56bf2 | siku-zongmu@main:12211（150 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部十~十一·書類一~二·卷十~卷十一（IA 06061305.cn），vol06
#
# 150 页，与 IA 元数据 imagecount 一致（未逐页核实，采信网页描述——
# 同批 vol04/vol05 已逐页核实卷次描述与实际内容一致，此册未单独核实）。
id: vol06
title: 欽定四庫全書總目·經部十~十一·書類一~二·卷十~卷十一（vol06）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 9
edition: keben
raw_dir: data_full/zongmu/vol06
raw_pattern: "{page}.png"
expected_cols: 9
chars_per_line: 21
# 下版框跨页先验的基准（整册「页高 − 下版框 y」中位数），启用 Step1 下版框救援。
# 2026-09-28 整理 Z21 在 open-guji-cv main c3e7ad6 上用 guji calibrate --with-bottom-gap
# 整册 150 页现算实测 327（与 vol03/vol04 的 326/327 同量级，符合同批武英殿刻本预期）。
bottom_gap: 327.0
# 页级字格高的书级先验：闸2 估不出页级周期时兜底。
# 2026-09-28 整理 Z21 在 Step1-4 首跑出 column_gate 产物后用 guji calibrate 实测
# 114（147/147 正文页有数，覆盖全；与 vol10 同批同值）。
period_prior: 114.0
dev_set: []
notes: |
  2026-09-28（整理 Z18，overview#97，Step0 预检）：p2（4180×2804，1.78×宽）看图核实为
  卷端牌记页——右半幅「欽定四庫全書總目 卷十一 經部」牌记，左半幅空白，无正文无界行，
  同 vol03 p2、vol04 p2 一类。整页保留不拆。

  2026-09-10 首次拉取转换，尚未跑过任何 Step，未逐页核实版式。
  2026-09-28 整理 Z21（#139）复核 Step0：page_survey.py 全册 150 页中位 2353×3083，
  异常页仅 p1／p2，与上面 Z18（#97）的结论一致，未见其他异常页，可以进 Step1。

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
  # 朋友「杳冥」自己整理，只覆盖卷首一~四 + 卷一~二十七（够 vol01~vol10）。
  - file: zongmu_wuyingdian_reference.txt
    quality: mid
    label: 杳冥整理本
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

# 己／已／巳 三方一致闸（2026-09-27，用户在 overview#11 问「为什么不能打开开关」后开启）：
# 整理本、库、上下文三方不一致的己已巳格改送人审。vol03 实测放错 9→5、多送审 31 格。
# 回退：删掉这段或改 false，重跑 seed_admit。
params:
  # 2026-10-20 用户定殿本 vol04–10 全部打开 Step3 逐列格位约束（cv rc/v0.4.8 起 row_segment 1.21；
  # 格位表由 scripts/dzg_layout.py 从 daizhige 逐列本生成，进中心库 corpus/daizhige/）。vol04 受控重跑实测送审 238→209，
  # 实验记录 guji-workspace experiments/vol04/cv0.4.7p24-c6-g-82293e-layout-prior-v121.md。回退：删掉下面两行，Step3 起重跑。
  row_segment:
    layout_prior: corpus/daizhige/layout_slots.jsonl
  # 2026-10-19 p88 卷十末叶只有一列小注，页型规则判成 cover 整页跳过丢 7 字；点名按正文切（cv border_detect_gate.body_pages，rc/v0.4.6 起）
  border_detect_gate:
    body_pages: [88]
  seed_admit:
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm, mz, yr, qg, sb, js, em, fc, mb, kan, jiw, qx, dx, zx, qy, xu, ce, jiao, qik, lih, jue, wei, shuo, yi_560]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
    # 四库标准开关批 v1（2026-10-09，CV 经理 overview#493 定；道 A 整理）：R2 三通道、context 护栏两道、己已巳分类器（规则路）。回退：删掉本段重落 seed_admit。
    lane_witness3: true
    lane_coord: true
    lane_seal: true
    context_guard_diff: true
    context_guard_ref_blank: true

# 铁证放行通道（四库标准开关批 v1）
iron_gate: true
```

## 前后对比


- A（前）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prev_vol06`
- B（后）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prod_vol06`
- 两边都有的页：150

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 23517 | 218 | 0.93% | 23249 | 50 | 0 |
| B | 23510 | 174 | 0.74% | 23241 | 95 | 0 |

**变了的列**：cells 36、text 13、state 37、geom 10（没变 1236）

**逐格**：admit→human 45、admit→review 5、review→admit 23、切没了 54、切没了·原是送审 32、放行字变 1、新切出 47、新切出·送审 6

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

- 2026-10-20T23:26:24Z ★ 标为 main：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
