# cv0.4.9-c9-g-82293e-layout-prior

## 摘要

**目的**：Step3 逐列格位约束 `row_segment.layout_prior`（row_segment 1.22）在 vol09 上的正式结果，作为该册新 main 基线（用户 Sheldon 2026-10-20 定）。

**怎么跑**：代码 open-guji-cv 正式版 v0.4.9（99120bd4），语料库 v9，中心库册配置原样（已开 layout_prior）。从基线包 `cv0.4.7p9-c2-g-82293e-baseline` 起，`pipeline keben_body_v2 --to seed_admit`，不加 --force，按指纹只重算过期的步。Step2 交接闸到 Step4（column_gate～cell_shrink）是本会话早些时候用 dev@816739b 跑的（manifest 里 cv 记为「—」），这几步的代码与 v0.4.9 相同，指纹判新鲜没有重算；Step5–7 用 v0.4.9 跑。

**切分对照**（同一份切分代码，Step1–2 共用，只把 layout_prior 关／开各跑一遍 Step3–4；第 4 页起与 daizhige 逐列本比）：
- 逐格：95.09% → 98.41%  修好 77  改坏 0
- 字数：96.25% → 98.41%  修好 50  改坏 0
- 穿字格线：A 1401  B 1347；B 多的列 2，B 少的列 34
- 改坏列（看图）：正文页 1 列：p4 c1「…則尊漢學…」則格伸进尊、尊被劈（两格进送审）；卷中卷端 p164 c2–c3「經部十七」「詩類存目一」并格（进送审）。版框上沿残墨页 p68、p70、p164、p265 列首多出残墨格，开关两边一样，layout_prior 管不到

**结果**（基线包 → 本包）：送审 399 → 327。这个送审数里混着代码 0.4.7/0.4.8 → 0.4.9、语料库升 c9、中心库新增人裁的变化，只看切分效果以上面的对照为准。

**结论**：layout_prior 在正文页几乎只修不坏，标为 main。卷端页（底纸斑驳、书名大字）仍会把相邻字并格，这些格都进送审。六册汇总见 M12 项目 `m12/vol05-10-layout_prior-对照.md`。

**结果**：送审 399 → 327（人审率 0.95% → 0.78%）；变了的列 state 105、cells 64、geom 18、text 31；放行字变 3、admit→review 30、review→admit 60

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 265 | 0.4.5+10、0.4.5+4 | 10-19 07:09 → 10-19 10:58 | 0.1 分 |
| border_detect_gate | 265 | 0.4.5+10、0.4.5+4 | 10-19 07:21 → 10-19 10:58 | 1.9 分 |
| column_warp | 265 | 0.4.5+10、0.4.5+4 | 10-19 07:23 → 10-19 10:58 | 1.8 分 |
| border_detect | 265 | 0.4.5+10、0.4.5+12 | 10-19 10:58 → 10-19 12:21 | 15.2 分 |
| column_gate | 265 | — | 10-20 15:24 → 10-20 15:25 | 1.1 分 |
| row_segment | 265 | — | 10-20 15:25 → 10-20 15:27 | 10.6 分 |
| row_segment_gate | 265 | 0.4.5+4 | 10-19 08:09 → 10-20 15:28 | 0.2 分 |
| cell_shrink | 265 | 0.4.5+4 | 10-19 08:09 → 10-20 15:28 | 3.3 分 |
| glyph_match | 265 | 0.4.9 | 10-20 16:42 → 10-20 16:50 | 29.8 分 |
| rare_candidates | 265 | 0.4.9 | 10-20 16:50 → 10-20 16:51 | 6.4 分 |
| align_ref | 265 | 0.4.9 | 10-20 16:51 → 10-20 16:52 | 0.2 分 |
| context_decide | 265 | 0.4.9 | 10-20 16:52 → 10-20 16:52 | 0.9 分 |
| seed_admit | 265 | 0.4.9 | 10-20 16:53 → 10-20 16:56 | 7.2 分 |

## 基本信息

- 册：vol09
- 存包：2026-10-20T23:58:06Z；说明：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol09/cv0.4.9-c9-g-82293e-layout-prior`（3459 个文件，13.0 MB）；取回 `guji products pack fetch vol09 --label cv0.4.9-c9-g-82293e-layout-prior --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.9 | 99120bd41692 | 9 | — | — | h1:3448:82293ec0aec56bf2 | siku-zongmu@main:12211（265 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部十五~十八·詩類一~存目二·卷十五~卷十八（IA 06061308.cn），vol09
#
# 262 页，与 IA 元数据 imagecount 一致（未逐页核实，采信网页描述——
# 同批 vol04/vol05 已逐页核实卷次描述与实际内容一致，此册未单独核实）。
# **2026-09-28 起共 265 叶**：原 258 拆 4 张半叶（258–261），原 259–262 顺移为 262–265，见 notes。
id: vol09
title: 欽定四庫全書總目·經部十五~十八·詩類一~存目二·卷十五~卷十八（vol09）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 9
edition: keben
raw_dir: data_full/zongmu/vol09
raw_pattern: "{page}.png"
expected_cols: 9
chars_per_line: 21
dev_set: []

# 标定（Z26 2026-09-28，cv production 6ae3874，`guji calibrate vol09 --pages all
# --with-bottom-gap`）：bottom_gap 读原图现算 265 页全覆盖，实测 327（与 vol03/vol04
# 现值 326.0/327.0 同量级）。period_prior 跑完 Step1-4 全书（column_gate 265/265 新鲜）
# 后补测，263/263 正文页全覆盖，实测 114（与 vol06/vol10 现值 114 一致）。
bottom_gap: 327
period_prior: 114

# Step0 预清理（默认不开，只对下面登记的页生效；坐标 = 原图像素）
preclean:
  174:
    - kind: inverted_band
      segments: [[358, 1983]]
      y_lo: 2032       # 搜索窗
      y_hi: 2173
      y_probe: 2102    # 窗内一定落在带里的一行
      note: |
        正文下部一条粗反色带（带内黑白翻转，纸成黑、字成白）。2026-09-12 扫描器
        改判据后新发现，此前未登记。与 p175 是**同一处扫描故障的延续**
        （两页正文相接，同 vol02 151/152/153 的模式）。反色前带内墨占比 0.799，
        反色后 0.201 过闸（BODY_INK_GATE=0.25；vol09 本底中位 0.183 /
        p95 0.225 / p99 0.241，与 vol02 同量级，闸阈值可沿用）。反色后逐字核对
        「也商題之太進以者以」笔画完整，与上行「刪爲解定色而分增分」、
        下行「後頌裁失襄退前毛後」风格一致。
  175:
    - kind: inverted_band
      segments: [[1032, 1950]]
      y_lo: 2047       # 搜索窗
      y_hi: 2177
      y_probe: 2112    # 窗内一定落在带里的一行
      note: |
        与 p174 同一处扫描故障的延续。横向只覆盖右半幅（x≈1032-1950），
        左半幅无带。反色前带内墨占比 0.842，反色后 0.158 过闸。
        反色后逐字核对「霙」「與」「距」与相邻「雜釋次序目頒於今李序見相」
        笔画完整。
notes: |
  2026-09-28（整理 Z18，overview#97，Step0 预检发现，同 #28/#13 vol03/vol04 处理方式）：
  原 p258 是两张未裁开的双联叶摞在一张（4134×5870，缺陷在最初扫描）。按证人
  corpus/zongmu_wenyuange_wikisource.txt 逐列核对（行 13813–13848，与 257/原259
  首尾相接，零缺零重），先横裁（y=2961，空白带 2799–3124 中点）、再各块版心
  竖裁（上块版心 x≈1968–2178，下块版心 x≈1960–2162，各留 280px 页边），
  顺序 右上→左上→右下→左下，每块整齐 9 列：
    258 = 原258 右上（证人 13813–13821）   259 = 原258 左上（13822–13830）
    260 = 原258 右下（13831–13839）        261 = 原258 左下（13840–13848）
    262 = 原259（仅改名）  263 = 原260（仅改名）  264 = 原261（仅改名）  265 = 原262（仅改名，末叶）
  块间那一侧留白用分界线卡死，未带入对块版框残条。原图存
  data_full/zongmu/vol09/_source_defects/258-original-4134x5870.png。
  人裁核查：vol09:255:*~vol09:261:* 在 feedback/events、verdicts、
  output/glyph_store/events、glyphs、exemplars 全为 0 条（Z18 实测，容器 grep 全仓复核），
  顺移不改 key。裁切与核对过程见 overview 项目进展/新书整理/书/四庫vol09/（Z18 done 单）。
  受影响页 258–265 的产物须从 Step1 重跑。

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


- A（前）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prev_vol09`
- B（后）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prod_vol09`
- 两边都有的页：265

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 42099 | 399 | 0.95% | 41590 | 110 | 0 |
| B | 42070 | 327 | 0.78% | 41513 | 230 | 0 |

**变了的列**：cells 64、text 31、state 105、geom 18（没变 2158）

**逐格**：admit→human 120、admit→review 30、review→admit 60、切没了 103、切没了·原是送审 56、放行字变 3、新切出 74、新切出·送审 14

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

- 2026-10-20T23:58:08Z ★ 标为 main：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
