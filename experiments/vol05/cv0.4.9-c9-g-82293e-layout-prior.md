# cv0.4.9-c9-g-82293e-layout-prior

## 摘要

**目的**：Step3 逐列格位约束 `row_segment.layout_prior`（row_segment 1.22）在 vol05 上的正式结果，作为该册新 main 基线（用户 Sheldon 2026-10-20 定）。

**怎么跑**：代码 open-guji-cv 正式版 v0.4.9（99120bd4），语料库 v9，中心库册配置原样（已开 layout_prior）。从基线包 `cvunknown-c1-g-82293e-new-glyphs` 起，`pipeline keben_body_v2 --to seed_admit`，不加 --force，按指纹只重算过期的步。Step2 交接闸到 Step4（column_gate～cell_shrink）是本会话早些时候用 dev@816739b 跑的（manifest 里 cv 记为「—」），这几步的代码与 v0.4.9 相同，指纹判新鲜没有重算；Step5–7 用 v0.4.9 跑。

**切分对照**（同一份切分代码，Step1–2 共用，只把 layout_prior 关／开各跑一遍 Step3–4；第 4 页起与 daizhige 逐列本比）：
- 逐格：94.44% → 99.34%  修好 81  改坏 0
- 字数：97.77% → 99.52%  修好 29  改坏 0
- 穿字格线：A 971  B 914；B 多的列 0，B 少的列 38
- 改坏列（看图）：正文页 0 列；卷端 p3 c1–c4 相邻字并格（全进送审，没放错字）

**结果**（基线包 → 本包）：送审 247 → 206。这个送审数里混着代码 0.4.7/0.4.8 → 0.4.9、语料库升 c9、中心库新增人裁的变化，只看切分效果以上面的对照为准。

**结论**：layout_prior 在正文页几乎只修不坏，标为 main。卷端页（底纸斑驳、书名大字）仍会把相邻字并格，这些格都进送审。六册汇总见 M12 项目 `m12/vol05-10-layout_prior-对照.md`。

**结果**：送审 247 → 206（人审率 0.85% → 0.71%）；变了的列 cells 37、text 35、state 134、geom 23；放行字变 4、admit→review 45、review→admit 49

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 188 | 0.4.4+8 | 10-19 03:32 → 10-19 03:32 | 0.0 分 |
| column_warp | 188 | 0.4.4+8、0.4.5+8 | 10-19 03:38 → 10-19 07:41 | 1.0 分 |
| border_detect | 188 | 0.4.5+9 | 10-19 08:01 → 10-19 08:07 | 11.6 分 |
| border_detect_gate | 188 | 0.4.5+8、0.4.5+9 | 10-19 07:41 → 10-19 08:08 | 1.0 分 |
| column_gate | 188 | — | 10-20 14:21 → 10-20 14:22 | 0.9 分 |
| row_segment | 188 | — | 10-20 14:22 → 10-20 14:24 | 8.6 分 |
| row_segment_gate | 188 | 0.4.4+8 | 10-19 03:57 → 10-20 14:24 | 0.1 分 |
| cell_shrink | 188 | 0.4.4+8 | 10-19 03:57 → 10-20 14:24 | 2.4 分 |
| glyph_match | 188 | 0.4.9 | 10-20 16:06 → 10-20 16:14 | 31.7 分 |
| rare_candidates | 188 | 0.4.9 | 10-20 16:14 → 10-20 16:15 | 4.6 分 |
| align_ref | 188 | 0.4.9 | 10-20 16:16 → 10-20 16:16 | 0.2 分 |
| context_decide | 188 | 0.4.9 | 10-20 16:16 → 10-20 16:16 | 0.2 分 |
| seed_admit | 188 | 0.4.9 | 10-20 16:16 → 10-20 16:18 | 4.9 分 |

## 基本信息

- 册：vol05
- 存包：2026-10-20T23:20:04Z；说明：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol05/cv0.4.9-c9-g-82293e-layout-prior`（2458 个文件，9.4 MB）；取回 `guji products pack fetch vol05 --label cv0.4.9-c9-g-82293e-layout-prior --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.9 | 99120bd41692 | 9 | — | — | h1:3448:82293ec0aec56bf2 | siku-zongmu@main:12211（188 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部八~九·易類存目·卷八~卷九（IA 06061304.cn），vol05
#
# 188 页，与 IA 元数据 imagecount 一致。首页核实为「卷八」（2026-09-10），
# 与网页描述「卷八~卷九」吻合，未逐页核实卷八→卷九的精确分界页。
id: vol05
title: 欽定四庫全書總目·經部八~九·易類存目·卷八~卷九（vol05）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 9
edition: keben
raw_dir: data_full/zongmu/vol05
raw_pattern: "{page}.png"
expected_cols: 9
chars_per_line: 21
# 下版框跨页先验的基准（整册「页高 − 下版框 y」中位数），启用 Step1 下版框救援。
# 2026-09-28 整理 Z20 在 production c3e7ad66 全书 188 页上用 measure_book_bottom_gap() 实测 328（与 vol03/04 的 326/327 同量级）。换书要重标。
bottom_gap: 328.0
# 页级字格高的书级先验：闸2 估不出页级周期时兜底（空栏页推不出纵向节律）。
# 2026-09-28 整理 Z20 跑完全书 Step1-4 后用 measure_book_period() 实测 115（185/185 正文页有数，与 vol03/04 现值 115.0 一致）。
period_prior: 115.0
dev_set: []

# Step0 预清理（默认不开，只对下面登记的页生效；坐标 = 原图像素）
preclean:
  22:
    - kind: inverted_band
      segments: [[308, 1832]]
      y_lo: 1573       # 搜索窗
      y_hi: 1733
      y_probe: 1653    # 窗内一定落在带里的一行
      note: |
        正文中部一条粗反色带（带内黑白翻转，纸成黑、字成白），整行字全在带内，
        与 vol02 p151 同量级。2026-09-12 扫描器改判据后新发现，此前未登记。
        反色前带内墨占比 0.777，反色后 0.223 过闸（BODY_INK_GATE=0.25；
        vol05 本底中位 0.170 / p95 0.218 / p99 0.239，与 vol02 同量级，
        闸阈值可沿用）。反色后逐字核对「曰曰下附意曰朱篇」笔画完整，
        与上行「象易以易曰說然書」、下行「圖玩另見辭爲子第」风格一致。
  178:
    - kind: inverted_band
      segments: [[311, 1843]]
      y_lo: 880        # 带在 y914-951，窗口要留出上沿余量
      y_hi: 975
      y_probe: 945     # 取带的下部——上沿逐列抬高（914→939），下沿平在 951
      gate_override: 0.28
      gate_reason: 带穿过字最粗的一段，残留 0.267 是字本身不是没修干净（见 note）
      note: |
        细反色带，横跨**全部 9 列**（竖排从右往左数：1-9 列都在带内）。
        上沿从右往左一级级降低（右端 1-2 列 939，中段 930，左端 914），下沿平在 951，
        所以右端 1-2 列的带**明显更窄**。2026-09-12 新发现。

        ⚠️ 初次登记时 segments 只写到 x=1657，**漏掉了右端 1-2 列**（流/哉两列）——
        原因是量横向范围时用「纸列黑占比 > 0.5」当命中判据，而 1-2 列的带只有 13px 高
        （939-951，中段是 914-951 的 38px），黑占比够不到 0.5 就被判为不在带内。
        **教训：带薄的一端会被固定阈值切掉；量横向范围要把阈值放到 0.35 以下
        再看端点收敛到哪（0.35/0.25 都收敛在 1843，0.15 才漂到 2071 那是书口的另一块污）。**

        反色前带内墨占比 0.733，反色后 **0.267，高于全局闸 BODY_INK_GATE=0.25**，
        所以单页 `gate_override: 0.28`。

        放宽前先证明了「超阈不是修复不彻底」，两条证据：
        1. 把**同形状 mask 平移**到上下无带的正常文本区量一遍，得 0.252（+400px 处）
           ——同量级，说明这点墨是字本身的密度，不是残留的带。
        2. 带内**逐行**拆开看，修后每行都在 0.19-0.35 之间均匀分布，
           边缘没有尖峰——若是 mask 多圈了带外的黑，残留会集中在头尾几行。
        另：vol05 本底自己标过（`--calibrate`：186 页 2038 窗，中位 0.169 /
        p95 0.219 / p99 0.241），与 vol02 同量级，所以**不是本册该整体调闸**，
        就是这一页的带压在字最粗的一段上。

        反色后逐字核对 9 列全部：「縣陵紀卷謂觀作說流哉」笔画完整，
        右端 1-2 列的「流」「哉」也已复原（补 segments 之前这两列还是黑的）。

        另：书口（版框以外，x≈1990-2070）还有一块**独立的**扫描污渍
        （y≈940-1080 的粗黑块，比带厚得多、形状也不同），不是这条带的延续，
        且在版框外不含正文，故不登记、不处理。
notes: |
  2026-09-28（整理 Z18，overview#97，Step0 预检）：p2（4198×2926，1.78×宽）看图核实为
  卷端牌记页——右半幅「欽定四庫全書總目 卷九 經部」牌记，左半幅空白，无正文无界行，
  同 vol03 p2、vol04 p2 一类。整页保留不拆。

  2026-09-10 首次拉取转换，尚未跑过任何 Step，未逐页核实版式。
  2026-09-28 Z20：`guji calibrate vol05 --pages all --with-bottom-gap`（cv production
  c3e7ad66f80dd9f6fa3a420a160dc3bbefd5f5fb）实测 bottom_gap=328（读原图现算，188 页，
  未跑 Step2 前测的，不依赖 column_gate）。Step1-4 全书跑完后再测 period_prior=115
  （185/185 正文页有数，与 vol03/04 一致）；全书 Step1-4 本轮 0 失败/0 阻塞，未出现
  vol04 那种 period_fallback 拦页，写这条先验主要为以后重跑兜底。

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
# 2026-10-06 T2 试跑（overview#438）：Step7 开关照 runbook S3 标准配置。
iron_gate: true
params:
  # 2026-10-20 用户定殿本 vol04–10 全部打开 Step3 逐列格位约束（cv rc/v0.4.8 起 row_segment 1.21；
  # 格位表由 scripts/dzg_layout.py 从 daizhige 逐列本生成，进中心库 corpus/daizhige/）。vol04 受控重跑实测送审 238→209，
  # 实验记录 guji-workspace experiments/vol04/cv0.4.7p24-c6-g-82293e-layout-prior-v121.md。回退：删掉下面两行，Step3 起重跑。
  row_segment:
    layout_prior: corpus/daizhige/layout_slots.jsonl
  # 2026-10-19 p55、p123 界行断续，自由模式漏一条界行，「明王宣撰…」「行故居足之左右…」整列没切出来；点名页走网格模式（cv border_detect.column_grid_pages，rc/v0.4.6 起）
  border_detect:
    column_grid_pages: [55, 123]
    grid_col_pitch: 185
  seed_admit:
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm, mz, yr, qg, sb, js, em, fc, mb, kan, jiw, qx, dx, zx, qy, xu, ce, jiao, qik, lih, jue, wei, shuo, yi_560]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
    # 四库标准开关批 v1（2026-10-09，CV 经理 overview#493 定；道 A 整理）：R2 三通道、context 护栏两道、己已巳分类器（规则路）、盖章判空。回退：删掉本段重落 seed_admit。
    seal_blank_page: true
    solo_ctx_veto: 0.5
    rare_ref: true
    context_guard_diff: true
    context_guard_ref_blank: true
    context_guard_ref_prefer: true
    shadow_veto: true
    shadow_conf: 0.8
    shadow_veto_variant_abstain: false   # 2026-10-07 CV 经理定（overview#457 E1）
    juan_rule: true   # 2026-10-07 CV 经理定（overview#471，预计待审 −25；cv main 55b93c9eb0）
    lane_witness3: true
    lane_coord: true
    lane_seal: true
```

## 前后对比


- A（前）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prev_vol05`
- B（后）：`/tmp/claude-0/-home-user/e5626083-9e68-593b-9e40-f6683503951f/scratchpad/prod_vol05`
- 两边都有的页：188

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 28998 | 247 | 0.85% | 28750 | 1 | 0 |
| B | 28958 | 206 | 0.71% | 28603 | 149 | 0 |

**变了的列**：cells 37、text 35、state 134、geom 23（没变 1436）

**逐格**：admit→human 132、admit→review 45、review→admit 49、review→human 16、切没了 65、切没了·原是送审 31、放行字变 4、新切出 25、新切出·送审 10

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

- 2026-10-20T23:20:05Z ★ 标为 main：M12 殿本 vol05–10 重跑线程 10-20：layout_prior 正式结果，用户定标 main（v0.4.9、c9）
