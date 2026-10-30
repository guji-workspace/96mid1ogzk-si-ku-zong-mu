# cv0.4.7p9-c2-g-82293e-baseline

## 摘要

**目的**：第十册在新架构（cv rc/v0.4.8 + 中心库 + 语料 v2）上留一份基线，后面可以在它上面只重跑部分。与第四、五册 R1 同一配置，版面先验（layout_prior）关。

**怎么跑**：cv rc/v0.4.8（2ae8dbf，含 #258 缺图跳过；版本号 v0.4.7-8），`guji db pull` 得中心库 rev 11307（无缺图）。从 v0.4.6-cujiao 包取产物到沙箱，切分（Step1–4）不动，`guji pipeline keben_body_v2 vol10 --pages all --from glyph_match --to seed_admit --force --isolate-steps --jobs 4`（--force 让新字形库生效），语料钉 v2（`guji corpus verify --version 2` 干净）。

**结果**：175 页，送审 312 → 292（人审率 1.08% → 1.01%）；变了的列 111 列字变、37 列只状态变、切分与框都没动。放行字变 13 格（另有 7 格是人裁后字变）。多数是异体码位混用（刊/刋、呂/吕、叅/㕘、清/淸、顛/顚），只记录不改，等 Jira GUJI-626；需要看图的三格：126:8:13 補→袴、130:7:4 匹→四、160:9:18 面→而。

**结论**：作为第十册的新架构基线存下，不标 main。注意：本册在 c1 下曾遇语料漂移（freq.json、l2/jys.json 钉选后被改），已按用户定的出语料 v2 改钉后重跑；按 c1 + warn 跑出的产物从未存包。

**结果**：送审 312 → 292（人审率 1.08% → 1.01%）；变了的列 text 111、state 37；放行字变 13、admit→review 35、review→admit 50

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 175 | 0.4.5+9 | 10-19 08:21 → 10-19 08:22 | 0.0 分 |
| border_detect | 175 | 0.4.5+9 | 10-19 08:22 → 10-19 08:27 | 5.8 分 |
| border_detect_gate | 175 | 0.4.5+9 | 10-19 08:27 → 10-19 08:28 | 0.8 分 |
| column_warp | 175 | 0.4.5+9 | 10-19 08:28 → 10-19 08:29 | 1.0 分 |
| column_gate | 175 | 0.4.5+9 | 10-19 08:29 → 10-19 08:29 | 0.2 分 |
| row_segment | 175 | 0.4.5+9 | 10-19 08:29 → 10-19 08:56 | 26.6 分 |
| row_segment_gate | 175 | 0.4.5+9 | 10-19 08:56 → 10-19 08:56 | 0.1 分 |
| cell_shrink | 175 | 0.4.5+9 | 10-19 08:56 → 10-19 09:00 | 3.7 分 |
| glyph_match | 175 | 0.4.7+9 | 10-19 22:26 → 10-19 23:11 | 44.4 分 |
| rare_candidates | 175 | 0.4.7+9 | 10-19 23:11 → 10-19 23:16 | 5.3 分 |
| align_ref | 175 | 0.4.7+9 | 10-19 23:16 → 10-19 23:16 | 0.3 分 |
| context_decide | 175 | 0.4.7+9 | 10-19 23:16 → 10-19 23:17 | 0.9 分 |
| seed_admit | 175 | 0.4.7+9 | 10-19 23:17 → 10-19 23:28 | 10.2 分 |

## 基本信息

- 册：vol10
- 存包：2026-10-20T06:29:59Z；说明：vol10 新架构基线（sheldon 10-20，无 main）
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol10/cv0.4.7p9-c2-g-82293e-baseline`（2289 个文件，8.5 MB）；取回 `guji products pack fetch vol10 --label cv0.4.7p9-c2-g-82293e-baseline --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.7+9 | 6f32d00158dc | 2 | — | — | h1:3448:82293ec0aec56bf2 | siku-zongmu@main:11307（175 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部十九~二十·禮類一~二（周禮/儀禮）·卷十九~卷二十（IA 06061309.cn），vol10
#
# 175 页，与 IA 元数据 imagecount 一致（未逐页核实，采信网页描述——
# 同批 vol04/vol05 已逐页核实卷次描述与实际内容一致，此册未单独核实）。
id: vol10
title: 欽定四庫全書總目·經部十九~二十·禮類一~二·卷十九~卷二十（vol10）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 2
edition: keben
raw_dir: data_full/zongmu/vol10
raw_pattern: "{page}.png"
expected_cols: 9
chars_per_line: 21
dev_set: []

# 2026-09-28 Z23，cv c3e7ad6：`guji calibrate vol10 --pages all --with-bottom-gap`
# 实测 bottom_gap=327.5（整册中位，175 页原图现算）。period_prior 当时闸2产物
# 未跑，测不出；跑完 Step1-4 全书 column_gate 后补测 period_prior=114
# （正文页 period 中位，174/174 页有数，已排除 period_from_prior 页防循环论证）。
bottom_gap: 327.5
period_prior: 114

# Step0 预清理（默认不开，只对下面登记的页生效；坐标 = 原图像素）
preclean:
  135:
    - kind: inverted_band
      segments: [[320, 1268]]
      y_lo: 1133       # 搜索窗
      y_hi: 1193
      y_probe: 1163    # 窗内一定落在带里的一行
      note: |
        细反色带，覆盖左~中幅（x≈320-1268，右半幅无带）。2026-09-12 扫描器
        改判据后新发现，此前未登记。反色前带内墨占比 0.812，反色后 0.188 过闸
        （BODY_INK_GATE=0.25；vol10 本底中位 0.185 / p95 0.223 / p99 0.241，
        与 vol02 同量级，闸阈值可沿用）。反色后逐字核对「採江簡每禮生」与相邻
        「卷矣解家儀橫家世深」笔画完整。
notes: |
  2026-09-10 首次拉取转换，尚未跑过任何 Step，未逐页核实版式。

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
  seed_admit:
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
    # 2026-10-19 用户定（重跑 vol04-10 线程决策卡）：照 vol07 补齐四库标准开关批 v1 与 rare_ref。回退：删掉本段重落 seed_admit。
    rare_ref: true
    shadow_veto: true
    shadow_conf: 0.8
    lane_witness3: true
    lane_coord: true
    lane_seal: true
    context_guard_diff: true
    context_guard_ref_blank: true
    seal_blank_page: true

# 铁证放行通道（四库标准开关批 v1；2026-10-19 用户定照 vol07 补）
iron_gate: true
```

## 前后对比


- A（前）：`/home/user/rerun/base`
- B（后）：`/home/user/rerun/sbx`
- 两边都有的页：175

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 29009 | 312 | 1.08% | 28697 | 0 | 0 |
| B | 29009 | 292 | 1.01% | 28684 | 33 | 0 |

**变了的列**：cells 0、text 111、state 37、geom 0（没变 1418）

**逐格**：admit→human 28、admit→review 35、review→admit 50、review→human 5、放行字变 13

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

