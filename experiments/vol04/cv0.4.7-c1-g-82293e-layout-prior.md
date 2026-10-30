# cv0.4.7-c1-g-82293e-layout-prior

## 摘要

**目的**：试 Step3 逐列格位先验（`row_segment.layout_prior`，daizhige 逐列本生成的格位表 `layout_slots.jsonl`）能否降送审、修列头列尾多切。

**怎么跑**：同对照组，只多 `--params {"row_segment": {"layout_prior": "layout_slots.jsonl"}}`，从 `column_warp` 起到 `seed_admit`。下面的结果是对照组 → 本包。

**结论**：送审 273→256。切分变了 51 列，约 32 列变好（多为去掉列头列尾多切的一格），约 10 列变坏（一半在卷首非正文页）。正文变坏 4 列：抬头字（御、欽）在版框上方、列图没截到，先验在剩下的字里劈出一格（84:5 放行错字「一」、65:8）；低起的列格网偏半格（127:1–2）。已交 B CV 查，不标 main。

**结果**：送审 273 → 256（人审率 0.79% → 0.74%）；变了的列 cells 51、text 4、state 1、geom 20；放行字变 2、admit→review 44、review→admit 40

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 221 | 0.4.5+9 | 10-19 01:16 → 10-19 10:54 | 0.2 分 |
| border_detect | 221 | 0.4.5+9 | 10-19 08:08 → 10-19 10:54 | 14.9 分 |
| border_detect_gate | 221 | 0.4.5+8、0.4.5+9 | 10-19 07:46 → 10-19 10:54 | 1.3 分 |
| column_warp | 221 | 0.4.5+8、0.4.5+9 | 10-19 01:20 → 10-19 10:54 | 1.2 分 |
| column_gate | 221 | 0.4.7 | 10-19 19:43 → 10-19 19:43 | 0.3 分 |
| row_segment | 221 | 0.4.7 | 10-19 19:46 → 10-19 19:55 | 9.6 分 |
| row_segment_gate | 221 | 0.4.5+9、0.4.7 | 10-19 01:53 → 10-19 19:55 | 0.2 分 |
| cell_shrink | 221 | 0.4.5+9、0.4.7 | 10-19 01:54 → 10-19 19:59 | 4.2 分 |
| glyph_match | 221 | 0.4.7 | 10-19 18:10 → 10-19 20:00 | 7.7 分 |
| rare_candidates | 221 | 0.4.7 | 10-19 18:45 → 10-19 20:01 | 0.4 分 |
| align_ref | 221 | 0.4.7 | 10-19 18:45 → 10-19 20:01 | 0.6 分 |
| context_decide | 221 | 0.4.7 | 10-19 18:46 → 10-19 20:01 | 0.5 分 |
| seed_admit | 221 | 0.4.7 | 10-19 18:46 → 10-19 20:14 | 11.4 分 |

## 基本信息

- 册：vol04
- 存包：2026-10-20T03:58:07Z
- 基线（存包时该册的 main）：`v0.4.6-cujiao`
- 包：`products/siku-zongmu/vol04/cv0.4.7-c1-g-82293e-layout-prior`（2888 个文件，10.9 MB）；取回 `guji products pack fetch vol04 --label cv0.4.7-c1-g-82293e-layout-prior --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.4.7 | 23df9921abd0 | 1 | — | — | h1:3448:82293ec0aec56bf2 | 未记（221 页） |

## 册配置（存包时）

```yaml
# 《欽定四庫全書總目》武英殿刻本 經部六~七·易類六~易類存目一·卷六~卷七（IA 06061303.cn），vol04
#
# 218 页，与 IA 元数据 imagecount 一致（vol03 那条「188页」标错，这条没问题）。
# 首页核实为「卷六」，末页页眉「易類存目」对应卷七收尾，与网页描述吻合
# （2026-09-10，未逐页核实卷六→卷七的精确分界页）。
# **2026-09-27 起共 221 叶**：原 216 拆 4 张半叶（216–219），原 217/218 顺移为 220/221，见 notes。
id: vol04
title: 欽定四庫全書總目·經部六~七·易類六~易類存目一·卷六~卷七（vol04）
# 语料库版本（指纹只认版本号；升语料库默认不影响本册，要用新版把这个号改了。见 open-guji-cv doc/design/语料库版本化方案.md）
corpus: 1
edition: keben
raw_dir: data_full/zongmu/vol04
raw_pattern: "{page}.png"
expected_cols: 9
chars_per_line: 21
# 下版框跨页先验的基准（整册「页高 − 下版框 y」中位数），启用 Step1 下版框救援。
# 2026-09-27 整理 Z2 在 production 84bc54e 全书 218 页上用 measure_book_bottom_gap() 实测 327（vol03 为 326）。换书要重标。
bottom_gap: 327.0
# 页级字格高的书级先验：闸2 估不出页级周期时兜底（空栏页推不出纵向节律；vol04 的 p128/p218（今 p221）就因为缺这个被闸2/闸3 拦下）。
# 2026-09-27 整理 Z2 用 measure_book_period() 实测 115（与 vol03 相同）。只在估不出来时用。
period_prior: 115.0
# Step7 铁证放行通道（2026-10-06，用户在 overview#414 定：vol04 开，以后各册都迁过去，
# 这一册拿来看效果）。只放行文本，不进字形库；回退改回 false 重跑 seed_admit。
# 开前开后的放行数与看图抽检见 overview#414。
iron_gate: true
dev_set: []

# Step0 预清理（默认不开，只对下面登记的页生效；坐标 = 原图像素）
preclean:
  17:
    - kind: inverted_band
      segments: [[483, 1979]]
      y_lo: 1020       # 搜索窗要框住整条带：右半幅上沿高到 1038，窗口收窄会切掉
      y_hi: 1170
      y_probe: 1145    # 窗内一定落在带里的一行（取带的最下部，各列都还在带内）
      note: |
        正文中部一条反色带（带内黑白翻转，纸成黑、字成白）。2026-09-12 扫描器
        改判据后新发现，此前未登记。边界是阶梯形：左半幅薄（y1139-1151），
        右半幅厚（上沿抬到 1038），所以 y_lo 要给到 1020，y_probe 取 1145
        （最下部，逐列都还在带内）。反色前带内墨占比 0.800，反色后 0.200 过闸
        （BODY_INK_GATE=0.25；vol04 本底中位 0.185 / p95 0.236 / p99 0.255，
        与 vol02 同量级，闸阈值可沿用）。反色后逐字核对「何天說文繫訟必切」
        「亦佩卦理」笔画完整，与上下行风格一致。
        同册 p3/p5/p218（今 p221）是抬头框下的**墨污**（非极性翻转）——Step0 只管反色带，
        墨污不处理，不登记。
notes: |
  2026-09-27（整理总管，用户 GitHub open-guji-core/overview#13／#28 裁定）：原 p216 是两张未裁开的双联叶摞在一张
  （IA 06061303.cn scandata leaf216 即 4181×5866，缺陷在最初扫描）。按证人 corpus/zongmu_wenyuange_wikisource.txt
  逐列核对（行 6759–6794 共 36 列，前接 p215 末行 6758、后接原 p217 首行 6795，零缺零重；Z16 核），
  先横裁（y≈2935，块间空白带中线，对块残条已截掉）、再各块版心正中竖裁，顺序 右上→左上→右下→左下：
    216–219 = 原216 四块；220 = 原217（证人 6795–6797，仅改名）；221 = 原218（卷七末/卷八页头，仅改名）。
  原图存 data_full/zongmu/vol04/_source_defects/216-original-4181x5866.png。人裁核查 vol04:216–218:* 全为 0 条，顺移不改 key。
  p129（4225×2861，Step0 预检「双叶横拼」）核为卷六末／卷七端之间的书名签扉页（仅牌记，无正文、无界行），
  与各册 p2 同类，**整页保留、不拆、非正文**（整理总管 09-27 定）。
  裁切与核对材料：overview 项目进展/新书整理/书/四庫vol04/p216拆分成果/。受影响页 216–221 的产物须从 Step1 重跑。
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
  # 2026-10-19 p63 右框只下三分之一有墨、首列被裁半（外框按列距外推，cv#219）；p80 界行断续，自由模式挑了假竖线，「今說易諸書無所偏主…」整列没切出来；点名页走网格模式（cv border_detect.column_grid_pages，rc/v0.4.6 起）
  border_detect:
    column_grid_pages: [63, 80]
    grid_col_pitch: 185
  seed_admit:
    # 2026-10-18 开字组统一流程 group_flow（新 variant-tie，sheldon 定「每一册都开」；vol04 A/B 见 cv doc/exp/group_flow-vol04-报告.md）。
    # 字频表 config/groups/freq.json、文意 L2 表 config/groups/l2/<组>.json 自动取用。回退：删掉这行重落 seed_admit。
    group_flow: [mn, dian, can, chen, li, shen, zhi, jys, ry, rr, ts, wm, wxs, ji, qing, bian, hui, ly, dt, wj, zh, yh, xz, wyu, yt, rm]   # 2026-10-19 sheldon 定字组全默认开：第三批 ly dt wj zh yh（cv#160）、第四批 xz wyu yt 与日目 rm（cv#184、#192）；新字组上线同步加进来   # 旧己已巳开关（ji_yi_si_*）已并入，cv#142
    # 四库标准开关批 v1（2026-10-09，CV 经理 overview#493 定；道 A 整理）：R2 三通道、context 护栏两道、己已巳分类器（规则路）、盖章判空。回退：删掉本段重落 seed_admit。
    seal_blank_page: true
    nonchar_gate: true
    # 2026-10-06 开 #360 三个 Step7 开关（用户 10-02 在 overview#360 定，整理总管 #414 指派 vol04 先开）：
    # rare_ref；context 三道护栏（shadow_veto 已于 10-07 撤，见下）。回退：删掉下面几行重落 seed_admit。
    rare_ref: true
    context_guard_diff: true
    context_guard_ref_blank: true
    context_guard_ref_prefer: true
    # shadow_veto：2026-10-07 CV 经理定（overview#457 E1）vol04 不开，删。
    # 2026-10-06 开 #433 三条放行通道（整理总管 #414 指派，量效果；交付时开不开由用户定）。回退：删掉这三行重落 seed_admit。
    lane_witness3: true
    lane_coord: true
    lane_seal: true
    # 2026-10-07 码位口径选 A（忠实原刻，用户在 overview#414 定）：异体照原刻码位放行，不并通行字。
    # 异体护栏 lane_variant_guard 在 vol04 上 21/21 拦的都是看图判对的刻本异体（㫖/讖/叅 等），与 A 冲突，关掉；
    # 回退：删这一行（缺省开）重落 seed_admit。
    lane_variant_guard: false
```

## 前后对比


- A（前）：`/home/user/rerun/r2c`
- B（后）：`/home/user/rerun/r2l`
- 两边都有的页：221

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 34595 | 273 | 0.79% | 34318 | 4 | 0 |
| B | 34561 | 256 | 0.74% | 34301 | 4 | 0 |

**变了的列**：cells 51、text 4、state 1、geom 20（没变 1886）

**逐格**：admit→review 44、review→admit 40、切没了 93、切没了·原是送审 41、放行字变 2、新切出 59、新切出·送审 20

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
看图：`index.html`。

## 记事

