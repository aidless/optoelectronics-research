# 光电信息工程：Stage 1 必改项落地（6 份 v2）与二维材料可批版
生成日期：2026-12-02　｜　层十三：把 Stage 1 的五类 REVISE 逐条落到协议 v2，并给出可获 IPA 的二维材料版本
## 范围
上一轮 Stage 1 判 5 份 REVISE_BEFORE_IPA、1 份 MINOR_REVISE_THEN_IPA。本轮逐条执行必改项，输出 6 份 v2 协议（每条改动可核对 from→to），并对二维材料给出贝叶斯层级 ICC 的可批版与聚类校正后的样本量表。不新增实验、不把计划写成结果。
## 研究方法
修订以 Stage 1 的必改项为契约，逐条写 from→to 并说明理由；统计部分用精确二项、Clopper-Pearson 求根、beta-binomial 网格后验与设计效应校正，工具口径见 [外]（出处：https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html）SciPy 二项分布文档。预注册规范参考 [外]（出处：https://osf.io/prereg/）OSF 预注册与 [外]（出处：https://aspredicted.org/）AsPredicted。所有数字可复算，脚本落盘于 outputs/deep-research/。
六份 v2 判决：metasurface/microcomb/quantum/nonlinear/thz = READY_AFTER_REVISION；2dmaterial = READY_FOR_IPA。唯一来源 **93** 个。
## 核心结论
1. **5 份 REVISE 全部可闭合**：必改项都属「门与量定义」问题，不是设计不可行——改完即达 Stage 1 可再投状态。
2. **微梳门的真问题被量化**：n=100 要 80% 功效需真值 0.96896；改 n=200 后门槛 k≥189、真值 0.9546 即够，CP 下界 0.903722。n=400 时门槛 372（0.9300）。
3. **二维材料的伪重复可用贝叶斯量化**：3 片 [185,190,193]/200 的后验 ρ 中位数 0.058、95% CI [0.002, 0.2755]，P(ρ≤0.01)=0.1443——3 片几乎无法证明 ρ≤0.01；5 片同分布时中位数降到 0.011、P(ρ≤0.01)=0.4833；7 片时 0.0045、P=0.7459。
4. **聚类校正直接抬高门槛**：ρ=0.01、m=200 时 DEFF=2.99；n=1800 需 k≥1664（92.4%），n=600 需 k≥565（94.15%），n=7200 仍需 k≥6567（91.2%）——加样本只能缓慢逼近 90%，不能抵掉相关性。
5. **量子层的样本量原属过度充裕**：V=0.90、每点 1e4 符合时 SD=0.300 pp，3 次重复 0.173 pp，7.4 pp 差对应 z≈30.2；可降至每点 1e3 符合仍足量。
6. **两处「量未定义」已补成可机读式**：非线性效率口径统一写成 η_f2f/η_onchip/耦合损耗三式换算；太赫兹有源区测温写了方法优先级与「未测不得宣称室温」。
## 关键要点
### 超表面 / 平面光学 — READY_AFTER_REVISION
- 前判 REVISE_BEFORE_IPA → 现判 READY_AFTER_REVISION
- 改动 3 项：M1；M2；M3
- 新 Go 门：Go：3 基线器件 as-built 残差均≤2.16 pp（P1）/≤3.82 pp（P2），或按 gap 比例≤0.2×gap；CD+10 nm 档 η_meas 方向与 η_pred 一致。No-Go：残差>5.41 pp/9.55 pp 或方向不一致。

### 光频梳 / 微腔光频梳 — READY_AFTER_REVISION
- 前判 REVISE_BEFORE_IPA → 现判 READY_AFTER_REVISION
- 改动 3 项：C1；C2；C3
- 新 Go 门：Go（修订版）：n=200，k≥189（双侧 95% CP 下界 0.903722>0.90），且对 0.41 基线单侧精确二项 p<0.05；McNemar 精确双侧 p<0.05、b>c、b+c≥30。No-Go：k≤188 或 b≤c 或 b+c<30 或任一成功依赖失谐扫描。

### 集成量子光子学 — READY_AFTER_REVISION
- 前判 REVISE_BEFORE_IPA → 现判 READY_AFTER_REVISION
- 改动 3 项：Q1；Q2；Q3
- 新 Go 门：Go（修订版）：至少 1 源 ΔHOM≥7.4 pp 且解释该源 headline−raw 差距≥50%；参考源复现偏差≤3 pp；注入已知错误必判红。No-Go：ΔHOM≈0 或冻结参数在解盲前变更。

### 非线性光子与拓扑光子 — READY_AFTER_REVISION
- 前判 REVISE_BEFORE_IPA → 现判 READY_AFTER_REVISION
- 改动 3 项：N1；N2；N3
- 新 Go 门：Go：M0 口径统一通过后，3 片同封装 η_f2f 每片≥1000 %/W、片间 max/min≤2（<3 dB）、逐器件加热器调参=0。No-Go：任一片<1000 %/W 或片间≥3 dB 或调参>0 或口径未统一即开测。

### 二维材料光子学 — READY_FOR_IPA
- 前判 MINOR_REVISE_Then_IPA → 现判 READY_FOR_IPA
- 改动 3 项：D1；D2；D3
- 新 Go 门：Go：聚类校正后良率下侧 95% 界≥90%（按后验 ρ 中位数取 DEFF）、应力失效上界<6%、B10>1000 h、耦合 IL 95 分位≤6 dB、σ_sys≤0.3 dB。No-Go：任一硬门未过或裸 die 负对照退化或 σ_sys>0.3 dB。

### 太赫兹与中红外光子 — READY_AFTER_REVISION
- 前判 REVISE_BEFORE_IPA → 现判 READY_AFTER_REVISION
- 改动 3 项：T1；T2；T3
- 新 Go 门：Go：有源区温度实测 300 K±2 K、三批各≥1 条 P_CW≥1 mW/连续≥3600 s/主模 3–5 THz、WPE≥0.1%、墙插≥0.03%。No-Go：三批均无室温 CW 激射或最佳 P_CW<0.1 mW。

## 逐份 v2 修订
### 超表面 / 平面光学
**判决**：READY_AFTER_REVISION　｜　**协议**：prereg_v2_metasurface.json
- **M1** 原：Pilot Go 残差≤3 pp（放宽门） → 改：统一为残差≤0.2×gap（P1 ≤2.16 pp、P2 ≤3.82 pp），并删除'pilot 放宽'表述（理由：原门与全量 H1 口径不一，宽松门结果不能作为 H1 的验证性证据）
- **M2** 原：每器件≥200 单元 SEM CD 点视作样本 → 改：明确独立性单元=器件；200 点仅用于器件内 CD 均值，其标准误按 device-level 汇总，不作 200 个独立观测（理由：胞内多点属伪重复，直接进二项会虚增 n）
- **M3** 原：求解器与材料 n,k 未写入冻结清单 → 改：冻结 Lumerical/FDTD 版本号、mesh、PML 层数、材料数据来源（Johnson-Christy vs Palik）并列入附表（理由：换材料库曾使偏差从 0.15% 升到 4.2%，不冻结则 as-built 残差不可比）
- **冻结 Go/No-Go**：Go：3 基线器件 as-built 残差均≤2.16 pp（P1）/≤3.82 pp（P2），或按 gap 比例≤0.2×gap；CD+10 nm 档 η_meas 方向与 η_pred 一致。No-Go：残差>5.41 pp/9.55 pp 或方向不一致。
- **功效与预算**：Pilot n=9 仅估方差；验证性判决在 M2 全量，n 由 B1 残差方差反推（以 σ≈1 pp、单侧 α=0.025、power 0.8 计）。

### 光频梳 / 微腔光频梳
**判决**：READY_AFTER_REVISION　｜　**协议**：prereg_v2_microcomb.json
- **C1** 原：n=100、k≥96 即 Go，附带 p≈0.97 声称 → 改：二选一并写入：①保持 k≥96 则明确声明'本门仅在真值≥0.96896 时有 80% 功效'；②改 n=200、门槛 k≥189（CP 下界 0.903722，真值 0.9546 即 80% 功效）（理由：本轮精确复算：n=100 门在真值 0.90 时通过率 0.0237，功效几乎全压在 0.97）
- **C2** 原：Pilot k≥18/20 作为进入全量的预测 → 改：改标'可行性筛查'，明确其通过不预测全量 ≥0.90（18/20 对应真值约 0.90，与 n=200 的 0.9546 门槛断层）（理由：Pilot 与全量门不衔接，等同用弱门结果宣称强假设）
- **C3** 原：McNemar m=20 未披露功效 → 改：披露 m=20 时真值 b 占比 0.55→0.5914、0.60→0.7553、0.65→0.8782、0.70→0.9520；并要求 m≥30（q=0.65→0.9348）（理由：弱真实改进在 m=20 下有 12.2% 假阴性，属未披露的判决风险）
- **冻结 Go/No-Go**：Go（修订版）：n=200，k≥189（双侧 95% CP 下界 0.903722>0.90），且对 0.41 基线单侧精确二项 p<0.05；McNemar 精确双侧 p<0.05、b>c、b+c≥30。No-Go：k≤188 或 b≤c 或 b+c<30 或任一成功依赖失谐扫描。
- **功效与预算**：本轮复算：真值 0.954620 时 80% 功效；n=300 门槛 281(0.9367)、n=400 门槛 372(0.9300)、n=500 门槛 464(0.9280)、n=600 门槛 555(0.9250)。

### 集成量子光子学
**判决**：READY_AFTER_REVISION　｜　**协议**：prereg_v2_quantum.json
- **Q1** 原：H1 = 四源无单一占优且排序反转（验证性） → 改：H1 收窄为'单源对（QD×SFWM）raw 与 post-selected 两口径的 ΔHOM 可量化并能解释 headline−raw 差距'；四源排序降为探索性（理由：Pilot 只做单源对，四源命题在该阶段不可检验）
- **Q2** 原：'口径参数解盲前冻结'未列清单 → 改：列出冻结参数：后选择条件（g2 门/多重性判据）、滤波窗 FWHM、符合时间窗、延时点网格、HOM 拟合模型与基线扣除方式（理由：参数未列等于无冻结，解盲后仍可改口径）
- **Q3** 原：称'每点 1e4 符合使统计误差<1 pp'未计算 → 改：写入复算：V=0.90、N=1e4 时单点 SD 0.300 pp，3 次重复 0.173 pp，7.4 pp 差对应 z≈30.2（远超需求）；故可降至每点 1e3 符合（SD≈0.95 pp）仍足量（理由：原声明未计算且样本量过度充裕，改后可省机时）
- **冻结 Go/No-Go**：Go（修订版）：至少 1 源 ΔHOM≥7.4 pp 且解释该源 headline−raw 差距≥50%；参考源复现偏差≤3 pp；注入已知错误必判红。No-Go：ΔHOM≈0 或冻结参数在解盲前变更。
- **功效与预算**：ΔHOM 功效已按 V=0.90 复算；四源排序仅作探索性，不设 Go 门。

### 非线性光子与拓扑光子
**判决**：READY_AFTER_REVISION　｜　**协议**：prereg_v2_nonlinear.json
- **N1** 原：效率口径冲突（205.43/3627.48 vs 152/162 %/W）标 CALIBER_CONFLICT 但未设前置门 → 改：把'口径统一'列为 M0 硬前置：明确 η_f2f=P_SH,out,fiber/(P_FH,in,fiber)²、η_onchip 同式但取片上参考面、耦合损耗单列，三者换算公式写入协议（理由：量未定义就设门，η_f2f 数值不可跨源比较）
- **N2** 原：H0 混入 InGaP 11–22% 外效率细节 → 改：H0 只保留 TFLN 单一对象：η_f2f≤1000 %/W 或片间≥3 dB 或需逐器件调参或仅单批通过（理由：主假设应聚焦单一平台，混写会稀释可证伪性）
- **N3** 原：'SH 消耗<10%'未给判定式 → 改：写为 P_SH,out/(P_FH,in·η) <0.10 的逐点校验，并与 R²>0.98、P_FH<10 mW 并列为入拟合条件（理由：非耗尽区判据须可机读，否则事后可松）
- **冻结 Go/No-Go**：Go：M0 口径统一通过后，3 片同封装 η_f2f 每片≥1000 %/W、片间 max/min≤2（<3 dB）、逐器件加热器调参=0。No-Go：任一片<1000 %/W 或片间≥3 dB 或调参>0 或口径未统一即开测。
- **功效与预算**：1000/152=6.58 倍为判决放大倍数；口径未统一前不计算功效（无定义量）。

### 二维材料光子学
**判决**：READY_FOR_IPA　｜　**协议**：prereg_v2_2dmaterial.json
- **D1** 原：B3 封装 IL '≤6 dB 或 ≤各自链路预算'（双门槛可事后选） → 改：预注册单一主判据：耦合 IL 95 分位≤6 dB；'≤链路预算'降为敏感性分析（理由：二选一门槛等于允许事后挑宽松那个）
- **D2** 原：3 片估片内 ICC → 改：ICC 改用贝叶斯层级（beta-binomial 网格后验）并报告后验中位数与 95% CI；片数由 3 提至 ≥5，且明确'后验上界不满足即停'（理由：3 组估方差组分不稳定，本轮贝叶斯复算直接量化了该不稳定）
- **D3** 原：σ_sys≤0.3 dB 仅作量具要求 → 改：写入硬停规则：量具对齐 σ_sys>0.3 dB 即整批数据作废重测，不得进入良率统计（理由：量具未对齐的良率数字不可判读）
- **冻结 Go/No-Go**：Go：聚类校正后良率下侧 95% 界≥90%（按后验 ρ 中位数取 DEFF）、应力失效上界<6%、B10>1000 h、耦合 IL 95 分位≤6 dB、σ_sys≤0.3 dB。No-Go：任一硬门未过或裸 die 负对照退化或 σ_sys>0.3 dB。
- **功效与预算**：聚类校正所需 k（m=200）已复算，见下节。

### 太赫兹与中红外光子
**判决**：READY_AFTER_REVISION　｜　**协议**：prereg_v2_thz.json
- **T1** 原：'冻结有源区温度判据'未写方法 → 改：写明测温方法优先级：微拉曼（有源区）>电致发光谱峰漂移标定 >红外热像；基座温度不得单独作为'室温'依据，未测有源区温度不得宣称 300 K 激射（理由：基座 300 K≠有源区 300 K，热发光可能被读成 CW 激射）
- **T2** 原：'III-V 对照同口径标定后归因'未定义对照品 → 改：冻结对照品型号、封装、功率标定流程与两路功率计交叉偏差≤10% 的判据（理由：对照未定义则'归因于材料体系'不可复核）
- **T3** 原：P2 三批各 1 条（可重复性判据模糊） → 改：写为显式规则：三批各≥1 条满足 P_CW≥1 mW 且 DC 连续≥3600 s 且主模 3–5 THz，三批全过才 Go；2 批过判弱 Go；≤1 批判 No-Go（理由：无统计规则的'可重复'是可事后解释的措辞）
- **冻结 Go/No-Go**：Go：有源区温度实测 300 K±2 K、三批各≥1 条 P_CW≥1 mW/连续≥3600 s/主模 3–5 THz、WPE≥0.1%、墙插≥0.03%。No-Go：三批均无室温 CW 激射或最佳 P_CW<0.1 mW。
- **功效与预算**：1 mW/WPE 0.1% 对应电功率 1 W；墙插 0.03% 对应 3.333 W，为功率预算硬约束。

## 二维材料可批版：贝叶斯层级 ICC
后验为 beta-binomial 网格后验（ρ∈[0.0005,0.30] 600 点、μ∈[0.70,0.99] 300 点），每片 200 颗。
| 场景 | 各片通过数 k | ρ 后验中位数 | ρ 95% CI | P(ρ≤0.01) |
| --- | --- | --- | --- | --- |
| 3片/200颗 p̂≈0.947 | 185,190,193 | 0.058 | [0.002, 0.2755] | 0.1443 |
| 3片/200颗 更离散 | 180,190,200 | 0.1805 | [0.0385, 0.2945] | 0.0004 |
| 5片/200颗 同分布 | 185,190,193,188,190 | 0.011 | [0.0005, 0.1705] | 0.4833 |
| 7片/200颗 | 185,190,193,188,190,187,191 | 0.0045 | [0.0005, 0.051] | 0.7459 |

读法：3 片即便观测值很整齐（185/190/193），ρ 中位数仍 0.058，仅有 14.4% 后验概率支持 ρ≤0.01；片数提到 5 才让该概率过 48%，7 片到 74.6%。故预注册应要求 ≥5 片并以后验中位数取 DEFF。
### 聚类校正后的良率门槛（m=200）
| ρ | DEFF | n=600 需 k | n=1800 需 k | n=3600 需 k | n=7200 需 k |
| --- | --- | --- | --- | --- | --- |
| 0.005 | 1.995 | 561 (93.39%) | 1656 (91.96%) | 3290 (91.38%) | 6551 (90.98%) |
| 0.01 | 2.99 | 565 (94.15%) | 1664 (92.40%) | 3302 (91.69%) | 6567 (91.20%) |
| 0.02 | 4.98 | 573 (95.36%) | 1676 (93.09%) | 3319 (92.19%) | 6592 (91.55%) |
| 0.05 | 10.95 | 588 (97.94%) | 1703 (94.59%) | 3357 (93.24%) | 6646 (92.29%) |

## 微梳门样本量方案表
| n | 门槛 k | k/n | CP 下界 | 80% 功效所需真值 | 真值0.95时通过率 |
| --- | --- | --- | --- | --- | --- |
| 200 | 189 | 0.9450 | 0.903722 | 0.95462 | 0.6998 |
| 300 | 281 | 0.9367 | 0.902862 | 0.94583 | 0.881 |
| 400 | 372 | 0.9300 | 0.900417 | 0.93872 | 0.9693 |
| 500 | 464 | 0.9280 | 0.901713 | 0.93611 | 0.9876 |
| 600 | 555 | 0.9250 | 0.900929 | 0.9327 | 0.9969 |

原 n=100 方案：门槛 96，真值 0.90 时通过率 0.0237、80% 功效需真值 0.96896。
## 证据清单
| # | 对象 | 判决 | 依据 |
| --- | --- | --- | --- |
| 1 | 超表面 / 平面光学 v2 | READY_AFTER_REVISION | [协议](outputs/deep-research/prereg_v2_metasurface.json) |
| 2 | 光频梳 / 微腔光频梳 v2 | READY_AFTER_REVISION | [协议](outputs/deep-research/prereg_v2_microcomb.json) |
| 3 | 集成量子光子学 v2 | READY_AFTER_REVISION | [协议](outputs/deep-research/prereg_v2_quantum.json) |
| 4 | 非线性光子与拓扑光子 v2 | READY_AFTER_REVISION | [协议](outputs/deep-research/prereg_v2_nonlinear.json) |
| 5 | 二维材料光子学 v2 | READY_FOR_IPA | [协议](outputs/deep-research/prereg_v2_2dmaterial.json) |
| 6 | 太赫兹与中红外光子 v2 | READY_AFTER_REVISION | [协议](outputs/deep-research/prereg_v2_thz.json) |
| 7 | 二维材料可批版 | READY_FOR_IPA | [ICC JSON](outputs/deep-research/prereg_ipa_2dmaterial.json) |
| 8 | 本轮复算汇总 | 可复算 | [复算 JSON](outputs/deep-research/round2_power_all.json) |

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
- v2 只改判据与定义，不新增未核实外部数字；所有统计值为本轮独立复算。
- 贝叶斯 ICC 为 beta-binomial 网格后验，非 MCMC；网格分辨率 ρ 0.0005、μ 0.00096，结论对分辨率不敏感。
- READY_AFTER_REVISION 表示方案可再投 Stage 1，不等于已获 IPA。
