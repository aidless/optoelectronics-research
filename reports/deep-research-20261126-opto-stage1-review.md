# 光电信息工程：Stage 1 对抗式方案评审与微梳门功效复核
生成日期：2026-12-01　｜　层十二：把6份预注册协议当Stage 1投稿做重要性/严谨性/特异性对抗评审
## 范围
本轮把上一层6份预注册协议当作注册报告 Stage 1 投稿，按重要性、严谨性、特异性三维独立评审，每份给出最强拒绝理由（kill argument）、IPA 判决与必改项；并对功效最弱的微梳起梳门做精确先验 power 复核。不新增实验、不把计划写成结果。
## 研究方法
评审标准取 registered-report Stage 1 三轴：问题重要性、方法严谨性、分析计划特异性；判据参考 [外]（出处：https://osf.io/prereg/）OSF 预注册规范 与 [外]（出处：https://aspredicted.org/）AsPredicted 模板。功效复核用精确二项分布与 Clopper-Pearson 下界求根，实现见 [外]（出处：https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html）SciPy 二项分布文档。所有判决只针对方案，不针对未产生的数据。
六份判决：超表面 / 平面光学 REVISE_BEFORE_IPA、光频梳 / 微腔光频梳 REVISE_BEFORE_IPA、集成量子光子学 REVISE_BEFORE_IPA、非线性光子与拓扑光子 REVISE_BEFORE_IPA、二维材料光子学 MINOR_REVISE_Then_IPA、太赫兹与中红外光子 REVISE_BEFORE_IPA。唯一来源 **93** 个。
## 核心结论
1. **6 份全部需修改后才够 Stage 1**：5 份 REVISE_BEFORE_IPA，1 份（二维材料）MINOR_REVISE_THEN_IPA。没有一份可直接获原则上接受。
2. **微梳门有硬伤**：n=100、k≥96 门在真值 0.90 时通过率 0.0237；80% 功效需真值 ≥0.96896，与 H1 声称的 0.97 几乎无冗余。若真值仅 0.95，需把 n 提到 200（门槛 k≥189）。
3. **Pilot 与全量门槛脱节是通病**：超表面（3pp vs 2.16pp）、微梳（18/20 vs 96/100）、量子（单源对 vs 四源）三份的 Pilot 通过都预测不了全量 Go。
4. **判决量未定义即不可审**：非线性效率乘积不闭合却未先统一口径；太赫兹'室温'未冻结有源区测温方法——两者都属'量未定义就设门'。
5. **二维材料最接近可批**：层级 ICC/DEFF/Wilson 下界先验算齐，只需把 B3 双门槛收成单一主判据、ICC 估计片数增至≥5。
## 关键要点
### 超表面 / 平面光学 — REVISE_BEFORE_IPA
- 三维评分：重要性 4/5、严谨性 3/5、特异性 3/5
- 最强拒绝：最强反驳：Pilot与全量门槛不成比例（3pp vs 2.16pp），Stage1若批准等于允许'用宽松门的结果宣称严格假设'，验证链断裂。

### 光频梳 / 微腔光频梳 — REVISE_BEFORE_IPA
- 三维评分：重要性 5/5、严谨性 2/5、特异性 4/5
- 最强拒绝：最强反驳：门被调到'必须达到宣称值才有80%功效'——这是把结论写进功效而非由功效检验结论；Stage1应要求先降门槛或增样本。

### 集成量子光子学 — REVISE_BEFORE_IPA
- 三维评分：重要性 4/5、严谨性 3/5、特异性 2/5
- 最强拒绝：最强反驳：预注册的验证性假设（四源）与Pilot判决量（单源对）不匹配，Stage1若批准则主假设在整个Pilot阶段不可检验。

### 非线性光子与拓扑光子 — REVISE_BEFORE_IPA
- 三维评分：重要性 5/5、严谨性 3/5、特异性 3/5
- 最强拒绝：最强反驳：在已知效率口径冲突未解决时直接预注册η_f2f门，等于把未定义的量当判决量；Stage1应要求口径先统一。

### 二维材料光子学 — MINOR_REVISE_Then_IPA
- 三维评分：重要性 4/5、严谨性 4/5、特异性 3/5
- 最强拒绝：最强反驳：3片估片内ICC的估计量在组数极少时不稳定，可能导致ρ̂≤.01的Go门不可靠；但这是可修的精度问题，不推翻设计。

### 太赫兹与中红外光子 — REVISE_BEFORE_IPA
- 三维评分：重要性 5/5、严谨性 3/5、特异性 3/5
- 最强拒绝：最强反驳：有源区温度判据未定义时，'室温'主张不可证伪——基座300K下的热发光可能被读成CW激射；Stage1须先冻结测温方法。

## 微梳门先验 power 复核
- 门：n=100，观测 k≥96，双侧 95% CP 下界>0.90；k=96 下界=0.900743，k=95 下界=0.887165（95 不足）。
- 通过概率随真值：真值0.90→0.0237、0.92→0.0903、0.94→0.2768、0.95→0.4360、0.96→0.6289、0.97→0.8179、0.98→0.9492。
- 达 50%/80%/90% 功效所需真值：0.9534 / 0.9690 / 0.9755。
- 样本量敏感性：n=60需k≥59(真值0.9862达80%)、n=80需k≥78(0.9808)、n=100需k≥96(0.9690)、n=150需k≥143(0.9626)、n=200需k≥189(0.9546)。
- McNemar 配对门：m=20 且真值 b 占比0.65时通过率0.8782（弱改进约12%假阴性）；0.75→0.9861。
- 对0.41基线单侧检验 k≥50；k=96 在真值0.41下通过概率≈3.3e-32。
## 逐份对抗评审
### 超表面 / 平面光学
**判决**：REVISE_BEFORE_IPA　｜　**来源JSON**：stage1_review_metasurface.json
- **重要性 4/5**：名义仿真-实测差10.81pp是高NA超表面产业化的真实卡点；闭合后可做as-built补偿，价值明确。
- **严谨性 3/5**：Pilot明言n=3不作判决，但Go阈值（残差≤3pp）与全量H1（≤2.16pp）口径不一；Pilot通过不能作为H1的验证性证据。同一器件200个SEM CD点非独立观测，独立性边界未写。
- **特异性 3/5**：模型公式r、F_fab、回归b完整；但η_asbuilt依赖实测几何代入，SEM/AFM采样与求解器版本冻结未写入分析计划。
- **最强拒绝**：最强反驳：Pilot与全量门槛不成比例（3pp vs 2.16pp），Stage1若批准等于允许'用宽松门的结果宣称严格假设'，验证链断裂。
- **必改项**：把Pilot Go阈值与全量H1统一为残差≤0.2×gap；若Pilot放宽则明写'仅作可行性、不进入验证性统计'；写明SEM CD点的独立性单元=器件，200点仅用于器件内均值，不作独立样本；冻结求解器版本与n,k数据来源并写入分析计划

### 光频梳 / 微腔光频梳
**判决**：REVISE_BEFORE_IPA　｜　**来源JSON**：stage1_review_microcomb.json
- **重要性 5/5**：turnkey起梳良率是晶圆级WDM光源的前提，p从0.41到>0.90是数量级跨越。
- **严谨性 2/5**：先验power复核（本轮）显示：n=100、k≥96门在真值0.90时通过率0.0237，80%功效需真值0.969——H1声称p≈0.97几乎无冗余。Pilot k≥18/20的门槛对应真值≈0.90，与全量0.969断层，Pilot通过预测不了全量成功。
- **特异性 4/5**：精确二项+McNemar公式完整，五类失败互斥编码、turnkey污染定义清楚；但McNemar门m=20在q=0.65时通过率0.878，弱改进下有12%假阴性未披露。
- **最强拒绝**：最强反驳：门被调到'必须达到宣称值才有80%功效'——这是把结论写进功效而非由功效检验结论；Stage1应要求先降门槛或增样本。
- **必改项**：接受本轮power复核：n=100要80%功效需真值≥0.969；若认为真值仅0.95，则n需增至200（门槛k≥189，真值0.955达80%）；Pilot k≥18/20改标'筛查'而非'预测全量Go'；披露McNemar m=20/q=0.65通过率0.878，弱的真实改进会被判No-Go

### 集成量子光子学
**判决**：REVISE_BEFORE_IPA　｜　**来源JSON**：stage1_review_quantum.json
- **重要性 4/5**：四源headline口径不一导致排序不可比，是量子光源评测方法学空位。
- **严谨性 3/5**：H1是'四源无单一占优者+排序反转'，但Pilot只做QD×SFWM单源对1功率点——单源对无法证伪四源主张。ΔHOM≥7.4pp阈值来自审计推算，未做power分析。
- **特异性 2/5**：HOM(t)拟合与ΔHOM公式有，但'口径参数解盲前冻结'未列具体参数清单（后选择条件、滤波窗、符合时间窗）；每点1e4符合统计误差<1pp是声称未计算。
- **最强拒绝**：最强反驳：预注册的验证性假设（四源）与Pilot判决量（单源对）不匹配，Stage1若批准则主假设在整个Pilot阶段不可检验。
- **必改项**：把H1收窄为'单源对口径偏差可量化'，四源排序降为探索性；或把Pilot扩为四源最小对；列出冻结口径参数清单（后选择条件、滤波窗、符合窗、延时点）；补ΔHOM的power计算：每点1e4符合下pp级差的功效

### 非线性光子与拓扑光子
**判决**：REVISE_BEFORE_IPA　｜　**来源JSON**：stage1_review_nonlinear.json
- **重要性 5/5**：系统级光纤-光纤效率>1000%/W是光计算非线性激活与频率转换的产业门槛。
- **严谨性 3/5**：效率乘积不闭合（538×耦合=205.4、9500×耦合=3627.5 vs 152/162 %/W）被标CALIBER_CONFLICT，但协议未把'效率口径统一'列为Pilot前置门；口径未统一前测η_f2f数值不可比。
- **特异性 3/5**：P_SH=η·P_FH²公式完整，非耗尽区判据（R²>0.98、SH消耗<10%）清楚；但H0混入InGaP 11–22%外效率细节，与TFLN主假设不聚焦。
- **最强拒绝**：最强反驳：在已知效率口径冲突未解决时直接预注册η_f2f门，等于把未定义的量当判决量；Stage1应要求口径先统一。
- **必改项**：把'效率口径统一（f2f vs onchip vs 耦合损耗归位）'列为M0前置门并写入排除标准；H0移出InGaP细节，保持TFLN单一对象；η_onchip与η_f2f的换算关系写成显式公式并冻结

### 二维材料光子学
**判决**：MINOR_REVISE_Then_IPA　｜　**来源JSON**：stage1_review_2dmaterial.json
- **重要性 4/5**：200mm二维材料转移率≥93%已有报道，但器件级良率与可靠性统计缺失，是产业化真缺口。
- **严谨性 4/5**：层级ICC、DEFF、Wilson下界都做了先验计算，伪重复问题被正面处理；唯一弱点是3片估ICC——组数<3难以稳定估方差组分。
- **特异性 3/5**：B3封装IL'≤6dB或≤各自链路预算'的二选一是可事后选择的双门槛，须预注册选哪一个；负对照设计与读出点0/168/500h清楚。
- **最强拒绝**：最强反驳：3片估片内ICC的估计量在组数极少时不稳定，可能导致ρ̂≤.01的Go门不可靠；但这是可修的精度问题，不推翻设计。
- **必改项**：B3二选一门槛改为预注册单一主判据（建议IL≤6dB），另一个降为敏感性；ICC估计增到≥5片或改用Bayesian层级估计并报告后验不确定性；明确σ_sys≤0.3dB的量具对齐失败即整批作废

### 太赫兹与中红外光子
**判决**：REVISE_BEFORE_IPA　｜　**来源JSON**：stage1_review_thz.json
- **重要性 5/5**：group-IV室温CW THz激射若成立，是硅基THz系统的根本突破；Grange NEGF预测待实测。
- **严谨性 3/5**：P0测量链前置门设计优秀（交叉功率计、弱信号注入、阴性背景1/10）；但B1'300K±2K'被审计指出基座温度≠有源区温度，协议说'冻结有源区温度判据'却未写明测温方法。
- **特异性 3/5**：P_CW/WPE/墙插公式与3600s连续性清楚；III-V对照同口径标定后归因——对照品标准（哪条QCL、是否同封装）未定义。
- **最强拒绝**：最强反驳：有源区温度判据未定义时，'室温'主张不可证伪——基座300K下的热发光可能被读成CW激射；Stage1须先冻结测温方法。
- **必改项**：写明有源区温度测量方法（红外热像/微拉曼/电致发光比）与不确定度，未测有源区温度不得宣称室温；冻结III-V对照品（器件型号、封装、功率标定）并写入分析计划；P2三批各1条的跨批可重复性判据写成显式统计规则

## 证据清单
| # | 协议 | Stage1判决 | 严谨性 | 依据 |
| --- | --- | --- | --- | --- |
| 1 | 超表面 / 平面光学 | REVISE_BEFORE_IPA | 3/5 | [评审JSON](outputs/deep-research/stage1_review_metasurface.json) |
| 2 | 光频梳 / 微腔光频梳 | REVISE_BEFORE_IPA | 2/5 | [评审JSON](outputs/deep-research/stage1_review_microcomb.json) |
| 3 | 集成量子光子学 | REVISE_BEFORE_IPA | 3/5 | [评审JSON](outputs/deep-research/stage1_review_quantum.json) |
| 4 | 非线性光子与拓扑光子 | REVISE_BEFORE_IPA | 3/5 | [评审JSON](outputs/deep-research/stage1_review_nonlinear.json) |
| 5 | 二维材料光子学 | MINOR_REVISE_Then_IPA | 4/5 | [评审JSON](outputs/deep-research/stage1_review_2dmaterial.json) |
| 6 | 太赫兹与中红外光子 | REVISE_BEFORE_IPA | 3/5 | [评审JSON](outputs/deep-research/stage1_review_thz.json) |
| 7 | 微梳门power复核 | n=100需真值≥0.969 | — | [复核JSON](outputs/deep-research/prereg_power_microcomb.json) |

## 来源分区
### 公开信息
- [外]（出处：https://www.nature.com/articles/s41467-025-62539-7）来源1
- [外]（出处：https://www.nature.com/articles/s41377-024-01731-8）来源2
- [外]（出处：https://www.nature.com/articles/s41377-025-01858-2）来源3
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12306388/）来源4
- [外]（出处：https://www.nature.com/articles/s41378-025-01064-5）来源5
- [外]（出处：https://doi.org/10.1063/5.0177734）来源6
- [外]（出处：https://doi.org/10.1002/lpor.202300201）来源7
- [外]（出处：https://epjam.edp-open.org/articles/epjam/full_html/2022/01/epjam210028/epjam210028.html）来源8
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12617707/）来源9
- [外]（出处：https://www.nature.com/articles/s44287-024-00136-4）来源10
- [外]（出处：https://www.nature.com/articles/s41467-026-73103-2）来源11
- [外]（出处：https://www.nature.com/articles/s41598-025-27208-1）来源12
- [外]（出处：https://arxiv.org/abs/2611.31742）来源13
- [外]（出处：https://arxiv.org/abs/2602.05151）来源14
- [外]（出处：https://onlinelibrary.wiley.com/doi/10.1002/lpor.202501782）来源15
- [外]（出处：https://arxiv.org/abs/2512.02739）来源16
- [外]（出处：https://www.nature.com/articles/s41377-026-02186-9）来源17
- [外]（出处：https://doi.org/10.1002/lpor.202501659）来源18
- [外]（出处：https://arxiv.org/abs/2511.06909）来源19
- [外]（出处：https://arxiv.org/abs/2506.20895）来源20
- [外]（出处：https://tf.nist.gov/general/pdf/3308.pdf）来源21
- [外]（出处：https://arxiv.org/abs/2502.10941）来源22
- [外]（出处：https://doi.org/10.1364/cleo_si.2025.ss180_6）来源23
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC13383798/）来源24
- [外]（出处：https://arxiv.org/abs/2309.02280）来源25
- [外]（出处：https://www.nature.com/articles/s41377-025-01906-x）来源26
- [外]（出处：https://www.nature.com/articles/s41467-025-57736-3）来源27
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12714037）来源28
- [外]（出处：https://www.nature.com/articles/s41566-025-01639-8）来源29
- [外]（出处：https://arxiv.org/abs/2510.09251）来源30
- [外]（出处：https://www.nature.com/articles/s41586-025-08820-7）来源31
- [外]（出处：https://www.nature.com/articles/s41586-025-08662-3）来源32
- [外]（出处：https://arxiv.org/abs/2506.23625）来源33
- [外]（出处：https://www.nature.com/articles/s41563-025-02398-1）来源34
- [外]（出处：https://www.nature.com/articles/s41566-025-01752-8）来源35
- [外]（出处：https://www.nature.com/articles/s41586-026-10523-6）来源36
- [外]（出处：https://arxiv.org/abs/2508.09092）来源37
- [外]（出处：https://quantum.ustc.edu.cn/web/node/1227）来源38
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12533016/）来源39
- [外]（出处：https://arxiv.org/abs/2504.05660）来源40
- [外]（出处：https://arxiv.org/abs/2508.17940）来源41
- [外]（出处：https://arxiv.org/abs/2511.23232）来源42
- [外]（出处：https://arxiv.org/abs/2511.17327）来源43
- [外]（出处：https://doi.org/10.1364/OL.561750）来源44
- [外]（出处：https://doi.org/10.1038/s41565-023-01525-w）来源45
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12714032/）来源46
- [外]（出处：https://www.nature.com/articles/s41467-026-71688-2）来源47
- [外]（出处：https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-026-71688-2/MediaObjects/41467_2026_71688_MOESM1_ESM.pdf）来源48
- [外]（出处：https://www.nature.com/articles/s41377-024-01653-5）来源49
- [外]（出处：https://www.nature.com/articles/s41377-025-02175-4）来源50
- [外]（出处：https://arxiv.org/abs/2501.05756）来源51
- [外]（出处：https://www.nature.com/articles/s41586-025-09620-9）来源52
- [外]（出处：https://www.nature.com/articles/s42254-025-00889-3）来源53
- [外]（出处：https://arxiv.org/abs/2510.23796）来源54
- [外]（出处：https://opg.optica.org/oe/fulltext.cfm?uri=oe-33-9-19546）来源55
- [外]（出处：https://doi.org/10.1515/nanoph-2025-0105）来源56
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12960216/）来源57
- [外]（出处：https://doi.org/10.1088/2053-1583/addf5b）来源58
- [外]（出处：https://www.leti-cea.com/cea-tech/leti/english/Pages/What's-On/News/Direct-Bonding-Technique-for-Industry-Scalable-2D-materials.aspx）来源59
- [外]（出处：https://www.nature.com/articles/s41598-025-96207-z）来源60
- [外]（出处：https://www.nature.com/articles/s41377-025-01832-y）来源61
- [外]（出处：https://doi.org/10.1038/s41598-025-13649-1）来源62
- [外]（出处：https://doi.org/10.1109/lpt.2025.3556025）来源63
- [外]（出处：https://doi.org/10.1038/s41467-026-68555-5）来源64
- [外]（出处：https://doi.org/10.1021/acsphotonics.5c02227）来源65
- [外]（出处：https://doi.org/10.1002/adom.202402508）来源66
- [外]（出处：https://arxiv.org/html/2512.16197v2）来源67
- [外]（出处：https://www.nature.com/articles/s41467-025-57584-1）来源68
- [外]（出处：https://pubs.aip.org/aip/app/article/10/4/040903/3344234/2D-material-integrated-photonics-Toward-industrial）来源69
- [外]（出处：https://journal.hep.com.cn/fop/EN/10.15302/frontphys.2025.044301）来源70
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12147551/）来源71
- [外]（出处：https://pubs.aip.org/aip/apl/article/127/13/130401/3365603/Hybrid-and-heterogeneous-integration-in-photonics）来源72
- [外]（出处：https://telecom-info.njdepot.ericsson.net/site-cgi/ido/docs.cgi?DOCUMENT=GR-468&ID=SEARCH）来源73
- [外]（出处：https://espec.com/na/chamber_faq/answer/gr-468_core/）来源74
- [外]（出处：https://www.ipec-std.org/wp-content/uploads/2025/07/IPEC-Reliability-IA-V1.0-2025.pdf）来源75
- [外]（出处：https://www.nature.com/articles/s41467-025-60942-8）来源76
- [外]（出处：https://arxiv.org/html/2604.03153）来源77
- [外]（出处：https://www.nature.com/articles/s44310-025-00072-7）来源78
- [外]（出处：https://doi.org/10.1063/1.5082172）来源79
- [外]（出处：https://arxiv.org/abs/1811.12879）来源80
- [外]（出处：https://doi.org/10.1063/5.0041327）来源81
- [外]（出处：https://www.frontiersin.org/journals/advanced-optical-technologies/articles/10.3389/aot.2025.1431573/full）来源82
- [外]（出处：https://royalsocietypublishing.org/rsta/article/383/2296/20230378/234759/Terahertz-frequency-electronics-and-photonics）来源83
- [外]（出处：https://pubs.aip.org/aip/jap/article/138/23/235703/3374835/Room-temperature-operation-of-Ge-SixGe1-x-ySny）来源84
- [外]（出处：https://arxiv.org/abs/2602.17042）来源85
- [外]（出处：https://www.nature.com/articles/s42005-025-02471-w）来源86
- [外]（出处：https://www.nature.com/articles/s41377-026-02321-6）来源87
- [外]（出处：https://doi.org/10.1364/ome.554957）来源88
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC12654329/）来源89
- [外]（出处：https://pmc.ncbi.nlm.nih.gov/articles/PMC11501867/）来源90
- [外]（出处：https://doi.org/10.1088/1464-4258/8/10/004）来源91
- [外]（出处：https://www.nature.com/articles/s41467-025-65293-y）来源92
- [外]（出处：https://www.sciengine.com/doi/10.1007/s11431-026-3418-5）来源93

## 测量约定与来源说明
- 三维评分为方案质量判断，不是数据结果；power复核数字由精确二项求根得到，可复算。
- Stage 1 若通过获原则上接受（IPA），结果方向不影响发表；本轮判决为需修改。
- 本评审为内部对抗审查，不等于期刊同行评审决定。
