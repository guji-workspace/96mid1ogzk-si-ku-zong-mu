# cv0.4.9-c9-g-82293e-layout-prior

## 摘要

**目的**：Step3 逐列格位约束 `row_segment.layout_prior`（row_segment 1.22）在 vol10 上的正式结果，作为该册新 main 基线（用户 Sheldon 2026-10-20 定）。

**怎么跑**：代码 open-guji-cv 正式版 v0.4.9（99120bd4），语料库 v9，中心库册配置原样（已开 layout_prior）。从基线包 `cv0.4.7p9-c2-g-82293e-baseline` 起，`pipeline keben_body_v2 --to seed_admit`，不加 --force，按指纹只重算过期的步。Step2 交接闸到 Step4（column_gate～cell_shrink）是本会话早些时候用 dev@816739b 跑的（manifest 里 cv 记为「—」），这几步的代码与 v0.4.9 相同，指纹判新鲜没有重算；Step5–7 用 v0.4.9 跑。

**切分对照**（同一份切分代码，Step1–2 共用，只把 layout_prior 关／开各跑一遍 Step3–4；第 4 页起与 daizhige 逐列本比）：
- 逐格：96.19% → 98.77%  修好 40  改坏 0
- 字数：96.96% → 98.77%  修好 28  改坏 0
- 穿字格线：A 660  B 631；B 多的列 4，B 少的列 28
- 改坏列（看图）：正文页 0 列。卷端 p2 c1–c2 并格（12 格进送审）、卷中卷端 p88 c2；p87、p175 列首版框残片开关两边一样。放行字变 5 格看过：43:9 姝→誅、99:9/124:5 十→子 是修好，88:2 是同字挪位，68:1 種→𧝎 是 Step5 以后的变化，与切分无关

**结果**（基线包 → 本包）：送审 292 → 251。这个送审数里混着代码 0.4.7/0.4.8 → 0.4.9、语料库升 c9、中心库新增人裁的变化，只看切分效果以上面的对照为准。

**结论**：layout_prior 在正文页几乎只修不坏，标为 main。卷端页（底纸斑驳、书名大字）仍会把相邻字并格，这些格都进送审。六册汇总见 M12 项目 `m12/vol05-10-layout_prior-对照.md`。

**结果**：送审 292 → 251（人审率 1.01% → 0.87%）；变了的列 cells 47、geom 22、state 35、text 17；放行字变 5、admit→review 11、review→admit 27

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 175 | 0.4.5+9 | 10-19 08:21 → 10-19 08:22 | 0.0 分 |
| border_detect | 175 | 0.4.5+9 | 10-19 08:22 → 10-19 08:27 | 5.8 分 |
| border_detect_gate | 175 | 0.4.5+9 | 10-19 08:27 → 10-19 08:28 | 0.8 分 |
| column_warp | 175 | 0.4.5+9 | 10-19 08:28 → 10-19 08:29 | 1.0 分 |
| column_gate | 175 | — | 10-20 15:33 → 10-20 15:34 | 0.7 分 |
| row_segment | 175 | — | 10-20 15:34 → 10-20 15:38 | 9.2 分 |
| row_segment_gate | 175 | 0.4.5+9 | 10-19 08:56 → 10-20 15:38 | 0.2 分 |
| cell_shrink | 175 | 0.4.5+9 | 10-19 08:56 → 10-20 15:38 | 2.7 分 |
| glyph_match | 175 | 0.4.9 | 10-20 16:58 → 10-20 17:03 | 20.2 分 |
| rare_candidates | 175 | 0.4.9 | 10-20 17:03 → 10-20 17:04 | 4.4 分 |
| align_ref | 175 | 0.4.9 | 10-20 17:04 → 10-20 17:05 | 0.2 分 |
| context_decide | 175 | 0.4.9 | 10-20 17:05 → 10-20 17:05 | 0.8 分 |
| seed_admit | 175 | 0.4.9 | 10-20 17:06 → 10-20 17:08 | 4.6 分 |

## 基本信息

- 册：vol10
- 存包：2026-10-21T00:09:08Z；说明：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol10/cv0.4.9-c9-g-82293e-layout-prior`（2289 个文件，8.8 MB）；取回 `guji products pack fetch vol10 --label cv0.4.9-c9-g-82293e-layout-prior --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.9 | 99120bd41692 | 9 | — | — | h1:3448:82293ec0aec56bf2 | siku-zongmu@main:12211（175 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部十九~二十·禮類一~二（周禮/儀禮）·卷十九~卷二十（IA 06061309.cn），vol10
#
# 175 页，与 IA 元数据 imagecount 一致（未逐页核实，采信网页描述——
# 同批 vol04/vol05 已逐页核实卷次描述与实际内容一致，此册未单独核实）。
id: vol10
title: 欽定四庫全書總目·經部十九~二十·禮類一~二·卷十九~卷二十（vol10）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 9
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
  # 2026-10-20 用户定殿本 vol04–10 全部打开 Step3 逐列格位约束（cv rc/v0.4.8 起 row_segment 1.21；
  # 格位表由 scripts/dzg_layout.py 从 daizhige 逐列本生成，进中心库 corpus/daizhige/）。vol04 受控重跑实测送审 238→209，
  # 实验记录 guji-workspace experiments/vol04/cv0.4.7p24-c6-g-82293e-layout-prior-v121.md。回退：删掉下面两行，Step3 起重跑。
  row_segment:
    layout_prior: corpus/daizhige/layout_slots.jsonl
  seed_admit:
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm, mz, yr, qg, sb, js, em, fc, mb, kan, jiw, qx, dx, zx, qy, xu, ce, jiao, qik, lih, jue, wei, shuo, yi_560]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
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


- A（前）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prev_vol10`
- B（后）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prod_vol10`
- 两边都有的页：175

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 29009 | 292 | 1.01% | 28684 | 33 | 0 |
| B | 28988 | 251 | 0.87% | 28662 | 75 | 0 |

**变了的列**：cells 47、text 17、state 35、geom 22（没变 1445）

**逐格**：admit→human 42、admit→review 11、review→admit 27、切没了 73、切没了·原是送审 34、放行字变 5、新切出 52、新切出·送审 9

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

- 2026-10-21T00:09:10Z ★ 标为 main：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
