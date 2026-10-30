# cv0.4.7p9-c2-g-82293e-baseline

## 摘要

**目的**：给第六册在新架构下立一个基线版本（与第四、五册 R1 同配置，七册可横比），后面的受控重跑可以从它起、只跑部分。

**怎么跑**：cv rc/v0.4.8@6f32d001（#259，带 tag），语料库 2（中心库 M7 出的 v2；v1 清单与 freq.json、l2/jys.json 对不上，按用户决定升号，没有用 warn 绕过），字形库未钉，中心库 siku-zongmu@main:11307；在 `v0.4.6-cujiao` 上 `--from glyph_match --to seed_admit --force --isolate-steps --jobs 4`，layout_prior 关，切分（Step1–4）没动。db pull 遇到过一次 R2 缺图 404，重试后顺利拉全，没有跳图。

**结果**：送审 231 → 218（人审率 0.98% → 0.93%，23517 格／150 页）；人裁 2 → 50（新进库的人裁）；admit→human 40、admit→review 26、review→admit 31、review→human 8；放行字变 8 格（页.列.格序）：8.3.18 厯→歴、22.2.8 徤→健、25.2.8 隷→𨽾、50.3.4 𩕃→顯、72.5.6 𧰼→象、96.8.3 𪚦→龜、142.5.10 𣽋→澔、149.7.0 丨→卜。多为异体码位类，待 GUJI-626；149.7.0 的 丨→卜 与 25.2.8 的 隷→𨽾 较可疑，未逐格看图。

**结论**：作为第六册新架构基线存档，不标 main，等异体码位（GUJI-626）定了统一标。

**结果**：送审 231 → 218（人审率 0.98% → 0.93%）；变了的列 text 80、state 39；放行字变 8、admit→review 26、review→admit 31

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 150 | 0.4.4+8 | 10-19 04:01 → 10-19 04:01 | 0.0 分 |
| border_detect | 150 | 0.4.4+8 | 10-19 04:01 → 10-19 04:06 | 5.1 分 |
| column_warp | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:07 → 10-19 06:49 | 0.8 分 |
| column_gate | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:08 → 10-19 06:49 | 0.2 分 |
| row_segment | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:08 → 10-19 06:49 | 17.5 分 |
| row_segment_gate | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:25 → 10-19 06:49 | 0.1 分 |
| cell_shrink | 150 | 0.4.4+8、0.4.4+9+dirty | 10-19 04:25 → 10-19 06:50 | 2.6 分 |
| border_detect_gate | 150 | 0.4.4+9+dirty | 10-19 06:49 → 10-19 06:50 | 0.6 分 |
| glyph_match | 150 | 0.4.7+9 | 10-19 21:53 → 10-19 22:05 | 12.4 分 |
| align_ref | 150 | 0.4.7+9 | 10-19 22:05 → 10-19 22:06 | 0.3 分 |
| context_decide | 150 | 0.4.7+9 | 10-19 22:06 → 10-19 22:06 | 0.7 分 |
| seed_admit | 150 | 0.4.7+9 | 10-19 22:06 → 10-19 22:14 | 7.4 分 |

## 基本信息

- 册：vol06
- 存包：2026-10-20T05:16:18Z；说明：vol06线程 10-20 新架构基线 glyph_match起 --force，cv rc/v0.4.8@6f32d001，c2，db rev 11307，对比 送审231→218
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol06/cv0.4.7p9-c2-g-82293e-baseline`（1813 个文件，5.5 MB）；取回 `guji products pack fetch vol06 --label cv0.4.7p9-c2-g-82293e-baseline --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.7+9 | 6f32d00158dc | 2 | — | — | h1:3448:82293ec0aec56bf2 | siku-zongmu@main:11307（150 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部十~十一·書類一~二·卷十~卷十一（IA 06061305.cn），vol06
#
# 150 页，与 IA 元数据 imagecount 一致（未逐页核实，采信网页描述——
# 同批 vol04/vol05 已逐页核实卷次描述与实际内容一致，此册未单独核实）。
id: vol06
title: 欽定四庫全書總目·經部十~十一·書類一~二·卷十~卷十一（vol06）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 2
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
  # 2026-10-19 p88 卷十末叶只有一列小注，页型规则判成 cover 整页跳过丢 7 字；点名按正文切（cv border_detect_gate.body_pages，rc/v0.4.6 起）
  border_detect_gate:
    body_pages: [88]
  seed_admit:
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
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


- A（前）：`/home/user/rerun/base`
- B（后）：`/home/user/rerun/new`
- 两边都有的页：150

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 23517 | 231 | 0.98% | 23284 | 2 | 0 |
| B | 23517 | 218 | 0.93% | 23249 | 50 | 0 |

**变了的列**：cells 0、text 80、state 39、geom 0（没变 1213）

**逐格**：admit→human 40、admit→review 26、review→admit 31、review→human 8、放行字变 8

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

