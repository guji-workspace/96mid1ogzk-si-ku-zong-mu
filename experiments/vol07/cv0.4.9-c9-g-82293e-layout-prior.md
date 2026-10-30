# cv0.4.9-c9-g-82293e-layout-prior

## 摘要

**目的**：Step3 逐列格位约束 `row_segment.layout_prior`（row_segment 1.22）在 vol07 上的正式结果，作为该册新 main 基线（用户 Sheldon 2026-10-20 定）。

**怎么跑**：代码 open-guji-cv 正式版 v0.4.9（99120bd4），语料库 v9，中心库册配置原样（已开 layout_prior）。从基线包 `cv0.4.7p9-c2-g-82293e-baseline` 起，`pipeline keben_body_v2 --to seed_admit`，不加 --force，按指纹只重算过期的步。Step2 交接闸到 Step4（column_gate～cell_shrink）是本会话早些时候用 dev@816739b 跑的（manifest 里 cv 记为「—」），这几步的代码与 v0.4.9 相同，指纹判新鲜没有重算；Step5–7 用 v0.4.9 跑。

**切分对照**（同一份切分代码，Step1–2 共用，只把 layout_prior 关／开各跑一遍 Step3–4；第 4 页起与 daizhige 逐列本比）：
- 逐格：96.21% → 99.05%  修好 33  改坏 0
- 字数：97.85% → 99.22%  修好 17  改坏 1
- 穿字格线：A 474  B 470；B 多的列 2，B 少的列 6
- 改坏列（看图）：正文页 p44（御製文页）：c8「年」劈成两格（多一个送审格）；c5、c9 抬头字「聖」格号由 -1 变 1（daizhige 漏记抬头），格框没变，两格改进送审。卷端 p2 c2 并格，13 格进送审。送审 166→170 主要来自这两页

**结果**（基线包 → 本包）：送审 166 → 170。这个送审数里混着代码 0.4.7/0.4.8 → 0.4.9、语料库升 c9、中心库新增人裁的变化，只看切分效果以上面的对照为准。

**结论**：layout_prior 在正文页几乎只修不坏，标为 main。卷端页（底纸斑驳、书名大字）仍会把相邻字并格，这些格都进送审。六册汇总见 M12 项目 `m12/vol05-10-layout_prior-对照.md`。

**结果**：送审 166 → 170（人审率 0.78% → 0.80%）；变了的列 cells 24、state 43、geom 10、text 11；放行字变 1、admit→review 20、review→admit 8

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 135 | 0.4.4+8、0.4.5+10 | 10-19 05:18 → 10-19 10:58 | 0.0 分 |
| border_detect | 135 | 0.4.5+10、0.4.5+9 | 10-19 09:06 → 10-19 10:58 | 6.1 分 |
| border_detect_gate | 135 | 0.4.5+10、0.4.5+7、0.4.5+9 | 10-19 07:35 → 10-19 10:58 | 0.9 分 |
| column_warp | 135 | 0.4.4+8、0.4.5+10、0.4.5+7 | 10-19 05:23 → 10-19 10:58 | 0.7 分 |
| column_gate | 135 | — | 10-20 15:04 → 10-20 15:05 | 0.6 分 |
| row_segment | 135 | — | 10-20 15:05 → 10-20 15:19 | 7.5 分 |
| row_segment_gate | 135 | 0.4.4+8 | 10-19 05:41 → 10-20 15:19 | 0.1 分 |
| cell_shrink | 135 | 0.4.4+8 | 10-19 05:41 → 10-20 15:19 | 1.7 分 |
| glyph_match | 135 | 0.4.9 | 10-20 16:27 → 10-20 16:31 | 16.5 分 |
| rare_candidates | 135 | 0.4.9 | 10-20 16:31 → 10-20 16:32 | 3.4 分 |
| align_ref | 135 | 0.4.9 | 10-20 16:32 → 10-20 16:32 | 0.2 分 |
| context_decide | 135 | 0.4.9 | 10-20 16:32 → 10-20 16:33 | 0.7 分 |
| seed_admit | 135 | 0.4.9 | 10-20 16:33 → 10-20 16:34 | 3.4 分 |

## 基本信息

- 册：vol07
- 存包：2026-10-20T23:35:53Z；说明：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol07/cv0.4.9-c9-g-82293e-layout-prior`（1769 个文件，6.6 MB）；取回 `guji products pack fetch vol07 --label cv0.4.9-c9-g-82293e-layout-prior --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.9 | 99120bd41692 | 9 | — | — | h1:3448:82293ec0aec56bf2 | siku-zongmu@main:12211（135 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部十二~十三·書類存目一~二·卷十二~卷十三（IA 06061306.cn），vol07
#
# 132 页，与 IA 元数据 imagecount 一致（未逐页核实，采信网页描述——
# 同批 vol04/vol05 已逐页核实卷次描述与实际内容一致，此册未单独核实）。
# **2026-09-28 起共 135 叶**：原 128 拆 4 张半叶（128–131），原 129–132 顺移为 132–135，见 notes。
id: vol07
title: 欽定四庫全書總目·經部十二~十三·書類存目一~二·卷十二~卷十三（vol07）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 9
edition: keben
raw_dir: data_full/zongmu/vol07
raw_pattern: "{page}.png"
# 2026-09-28（整理 Z25，overview#162）：`guji calibrate vol07 --pages all --with-bottom-gap`
# 实测（cv production 6ae3874，Step1-4 全书 135 页已新鲜）：
#   period_prior 113（131/132 正文页有数，99.2% 覆盖）
#   bottom_gap   325（135 页，读原图现算）
# 与同批 vol03/vol04（period_prior 115、bottom_gap 326-327）同量级，未见离群。
bottom_gap: 325.0
period_prior: 113.0
expected_cols: 9
chars_per_line: 21
dev_set: []

# Step0 预清理（默认不开，只对下面登记的页生效；坐标 = 原图像素）
preclean:
  46:
    - kind: inverted_rect
      x0: 545
      x1: 945
      y0: 309
      y1: 413
      gate_override: 0.30
      gate_reason: 矩形含抬头框的框线本身（上边框 0.825、内框线 0.676），那是真墨不是残留
      note: |
        抬头框**整格被翻**：第 7、8 列（竖排从右往左数）抬头那一格，
        「勅」「祇」两字连同外框、界行一起黑白反转，是个齐整的 1×2 矩形
        （x545-945, y309-413）。2026-09-12 用户指出位置后量准。

        **这条用 `inverted_rect` 不用 `inverted_band`**：坏区四边就是框线本身，
        不是「一级级抬高的梯形」。`inverted_band` 的逐列量法在这里会**把字啃坏** ——
        它靠「列间纸列在带内是一整段纯黑」定上下沿，而格内的字笔画把那段黑截断，
        量出来的沿就顺着笔画跑，实测「祇」被啃成几块黑斑（对照图看得很清楚）。
        矩形是已知的规则形状，直接给四个数，不要去"量"。

        反色前矩形内墨占比 0.710 → 反色后 0.290，高于全局闸 0.25，故 `gate_override: 0.30`。
        **超阈的来源已查清：矩形把抬头框的框线一起圈进来了**，那些线本来就是黑的——
        修后逐行看，y309（框上边）0.825、y325（内框线）0.676，其余行 0.16-0.43；
        同页「聖祖」那个没被翻的抬头框，同样口径量得 0.203，量级相当。
        所以这 0.290 是框线的墨，不是没修干净。
  78:
    - kind: inverted_band
      segments: [[361, 1964]]
      y_lo: 540        # 搜索窗
      y_hi: 700
      y_probe: 620     # 窗内一定落在带里的一行
      note: |
        正文中部一条粗反色带（带内黑白翻转，纸成黑、字成白），整行字全在带内。
        2026-09-12 加「界行救援」判据后才扫出来 —— 此前 vol07 是零候选册。
        反色前带内墨占比 0.766，反色后 0.234 过闸。反色后逐字核对
        「鄭書經書沮河吕傳寅」笔画完整，与上行、下行「元辨注傳水灘梁之之」风格一致。

notes: |
  2026-09-28（整理 Z18，overview#97，Step0 预检发现，同 #28/#13 vol03/vol04 处理方式）：
  原 p128 是两张未裁开的双联叶摞在一张（4124×5869，缺陷在最初扫描）。按证人
  corpus/zongmu_wenyuange_wikisource.txt 逐列核对（行 10884–10919，与 127/原129
  首尾相接，零缺零重），先横裁（y=2946，空白带 2784–3109 中点）、再各块版心
  竖裁（上块版心 x≈1966–2340，下块版心 x≈1955–2332，各留 280px 页边），
  顺序 右上→左上→右下→左下：
    128 = 原128 右上（证人 10884–10891，8列）   129 = 原128 左上（10892–10901，10列）
    130 = 原128 右下（10902–10909，8列）        131 = 原128 左下（10910–10919，10列）
    132 = 原129（仅改名）  133 = 原130（仅改名）  134 = 原131（仅改名）  135 = 原132（仅改名，末叶）
  块间那一侧留白用分界线卡死，未带入对块版框残条。原图存
  data_full/zongmu/vol07/_source_defects/128-original-4124x5869.png。
  人裁核查：vol07:126:*~vol07:131:* 在 feedback/events、verdicts、
  output/glyph_store/events、glyphs、exemplars 全为 0 条（Z18 实测，容器 grep 全仓复核），
  顺移不改 key。裁切与核对过程见 overview 项目进展/新书整理/书/四庫vol07/（Z18 done 单）。
  受影响页 128–135 的产物须从 Step1 重跑。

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
  # 2026-10-19 p90 卷十二末叶只有两列正文，页型规则判成 label 整页跳过丢 30 字；点名按正文切（cv border_detect_gate.body_pages，rc/v0.4.6 起）
  border_detect_gate:
    body_pages: [90]
  seed_admit:
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm, mz, yr, qg, sb, js, em, fc, mb, kan, jiw, qx, dx, zx, qy, xu, ce, jiao, qik, lih, jue, wei, shuo, yi_560]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
    # 2026-10-10 开 rare_ref（CV 经理 overview#493 定；道 A 云端 A/B：新放行看图 0 明确错，待审 vol07 −10%／vol03 −1／vol02 −5）。回退：删掉本行重落 seed_admit。
    rare_ref: true
    # 四库标准开关批 v1（2026-10-09，CV 经理 overview#493 定；道 A 整理）：R2 三通道、context 护栏两道、己已巳分类器（规则路）、盖章判空。回退：删掉本段重落 seed_admit。
    # vol07 须开 shadow_veto：不开时 11 格旧版被拦的 unsure 放行里 9／9 对整理看图标签是错的（道 A 重放，overview#493）；需装 shadow extra。
    shadow_veto: true
    shadow_conf: 0.8
    lane_witness3: true
    lane_coord: true
    lane_seal: true
    context_guard_diff: true
    context_guard_ref_blank: true
    seal_blank_page: true

# 铁证放行通道（四库标准开关批 v1）
iron_gate: true
```

## 前后对比


- A（前）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prev_vol07`
- B（后）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prod_vol07`
- 两边都有的页：135

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 21222 | 166 | 0.78% | 20990 | 66 | 0 |
| B | 21212 | 170 | 0.80% | 20932 | 110 | 0 |

**变了的列**：cells 24、text 11、state 43、geom 10（没变 1118）

**逐格**：admit→human 44、admit→review 20、review→admit 8、切没了 37、切没了·原是送审 20、放行字变 1、新切出 27、新切出·送审 12

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

- 2026-10-20T23:35:55Z ★ 标为 main：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
