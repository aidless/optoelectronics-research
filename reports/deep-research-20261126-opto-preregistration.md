# 光电信息工程：六个最小 Pilot 的预注册协议
生成日期：2026-12-01　｜　层级：把已通过压力测试的最小 Pilot 固化为可提交的 OSF/AsPredicted 预注册包
## 范围
本报告不产生新实验结果，也不把计划写成结论。它把第十层压力测试后保留的六个最小 Pilot，按预注册标准（研究问题与 H1/H0、研究设计、抽样计划与功效、分析计划含完整模型公式、排除标准前置定义、应急预案、冻结的 Go/No-Go、结果盲写模板、偏离报告）固化为可在收集数据前登记的方案。六主题：超表面、微腔光频梳、集成量子光子、非线性光子、二维材料、太赫兹/中红外。
## 研究方法
以 registered-report 预注册规范为骨架，逐项检查上一层的假设是否可证伪、分析计划是否可独立复执行、排除标准是否在见数据前定义、统计门是否披露功效。来源例：[外]（出处：https://osf.io/prereg/）OSF 预注册平台；[外]（出处：https://aspredicted.org/）AsPredicted 九问模板。所有阈值沿用已核验的前序报告，不新增未核实数字。
六份协议均含研究问题、H1/H0、设计、抽样与分析计划；唯一来源 **93** 个。
## 核心结论
1. **六个 Pilot 全部可预注册**：假设均可证伪，Go/No-Go 均为数值门，排除标准在见数据前冻结。
2. **功效必须写进门本身**：微梳真值 90% 时 k≥96 门通过概率仅 0.0237，实为要求 p≈97%；2D 需 k≥1645/1800 才使 Wilson 下界≥90%。两者已写入抽样计划，避免事后挽救。
3. **统计门用 intersection-union 而非多重校正**：六项的必要端点全过即 Go，任何一端点失败即 No-Go，因此无需再对并列必要条件做 α 折半。
4. **负对照与注入错误是必选项**：量子注入已知相干数据验证两分支门可失败；2D 裸 die 负对照、THz 弱信号注入用于排除伪影，若不通过整门作废。
5. **探索性与验证性严格分离**：机制归因、失败分类、NICE 级端点一律标 exploratory，不得反向污染 Go 判据；讨论先写、结果后插（results-blind）。
## 关键要点
### 超表面 / 平面光学
- **研究问题**：名义仿真-实测效率差（P1 10.81 pp、高NA 12.4–19.1 pp）中，≥80% 是否由可测制造偏差（CD/侧壁角/高度/粗糙度/材料n,k）造成，而非求解器或效率口径不足？
- **H1**：把实测几何与实测材料参数代回同一求解器后，as-built 仿真向实测收敛，P1 残差≤2.16 pp、P2≤3.82 pp；受控工艺梯度下 η_meas 对 η_pred 回归斜率 b∈[0.8,1.2]。
- **预注册 Go**：3基线器件 as-built 残差均≤3 pp（≈0.28×gap，pilot 放宽）且 CD+10nm 档 η_meas 下降方向与 η_pred 一致
- **预注册 No-Go**：基线残差均>5.41 pp（0.5×gap）或 CD 档方向不一致→停，转查求解器/口径，不进入 M2 全量流片

### 光频梳 / 微腔光频梳
- **研究问题**：收紧膜厚/波导工艺窗口 + 固定泵功率 turnkey 启动后，室温随机裸片 single 亮 DKS 起梳真值良率能否支持 n=100 时双侧95% CP 下界>0.90？
- **H1**：turnkey 起梳真值 p≈0.97，n=100 观测 k≥96 使 CP 下界 0.90074>0.90；Qi 模态>5×10^6、片内 |ΔFSR|<100 MHz。
- **预注册 Go**：k≥18/20 且 b>c 且失效率≤20% 且 turnkey 污染数=0；仅授权进入正式100片设计，不宣称已达>90%
- **预注册 No-Go**：k≤17/20 或 b≤c 或失效率>20% 或任一成功依赖失谐扫描→立即停正式试验

### 集成量子光子学
- **研究问题**：四种单光子源（QD/LN/SFWM/SPDC）在统一探测/滤波/线路口径下，raw 与 post-selected HOM 可见度差 ΔHOM 能否解释 headline 与同尺 raw 的差距？
- **H1**：按 raw 与 post-selected 两套口径重算同一批原始数据，≥1 源 ΔHOM≥7.4 pp 且解释该源 headline−raw 差距≥50%；四源在四维上无单一占优者。
- **预注册 Go**：≥1源 ΔHOM≥7.4 pp 且解释 headline−raw≥50%；参考源复现偏差≤3 pp；注入错误必红
- **预注册 No-Go**：ΔHOM≈0 或口径无法预冻结或跨源 raw HOM 不可比→停四源矩阵

### 非线性光子与拓扑光子
- **研究问题**：TFLN 能否在同一封装内≥3片、零逐器件调参条件下把光纤-光纤 χ² 效率稳定做到>1000 %/W（较152 %/W基线6.58倍）并跨批可复现？
- **H1**：同一封装≥3片 η_f2f 每片≥1000 %/W、片间极差<3 dB、零加热器调参、跨2晶圆批可复现。
- **预注册 Go**：3片全部 η_f2f≥1000 %/W 且片间 max/min≤2（<3 dB）且逐器件加热器调参次数=0
- **预注册 No-Go**：任一片<1000 %/W 或片间极差≥3 dB 或需逐器件调参或仅单批→停2批扩展

### 二维材料光子学
- **研究问题**：200mm 二维材料光子平台的片内聚类相关 ρ 是否使 n=1800 的有效样本跌破良率下界≥90% 的门，且加速应力门是否可被裸 die 负对照证伪？
- **H1**：量具 σ_sys≤0.3 dB、ρ̂≤0.01、600颗聚类样本重采样良率下侧95%≥90%；应力后失效上界<6%、B10>1000 h；裸 die 负对照不退化。
- **预注册 Go**：良率汇总 Wilson 下侧95%≥90% 且最差片点估计≥85%；应力各≤2/125失效且上界<6%、B10>1000 h；封装 IL 95分位≤6 dB、σ≤0.5 dB
- **预注册 No-Go**：任一硬门槛未过或负对照退化或 σ_sys>.3 dB→停全量，维持实验室投入

### 太赫兹与中红外光子
- **研究问题**：group-IV THz QCL 的室温连续激射是材料能力还是测量伪影？先证测量链可判（P0），再在冻结口径下筛查三批器件。
- **H1**：应变补偿 n-Ge/SiGe 在 300 K±2 K 以 DC 连续≥3600 s 激射，主模3–5 THz、P_CW≥1 mW、器件WPE≥0.1%、墙插≥0.03%；III-V 对照同口径标定后归因于材料体系。
- **预注册 Go**：P0测量链通过；B1三批各有≥1条 300K±2K DC 连续≥3600s、P_CW≥1mW、WPE≥0.1%、墙插≥0.03%
- **预注册 No-Go**：若 B2 通过而 B1 三批均无室温CW激射或最佳 P_CW<0.1mW/WPE<0.01%→group-IV 室温原型 No-Go；仅功率不足判弱Go转低功率本振

## 逐份预注册协议
### 超表面 / 平面光学
**平台**：OSF Preregistration（验证性；AsPredicted 9问精简版可派生）　｜　**来源JSON**：prereg_metasurface.json
**研究问题**：名义仿真-实测效率差（P1 10.81 pp、高NA 12.4–19.1 pp）中，≥80% 是否由可测制造偏差（CD/侧壁角/高度/粗糙度/材料n,k）造成，而非求解器或效率口径不足？
**假设**：
- H1：把实测几何与实测材料参数代回同一求解器后，as-built 仿真向实测收敛，P1 残差≤2.16 pp、P2≤3.82 pp；受控工艺梯度下 η_meas 对 η_pred 回归斜率 b∈[0.8,1.2]。（方向：制造偏差为主因（残差小、斜率近1）；依据：前沿层已证名义差10.81 pp；若 as-built 几何能解释≥80%，则补偿工艺窗口即可闭合。）
- H0：代入实测几何/材料后仍残留≥50%名义差（P1≥5.41 pp 或 P2≥9.55 pp）；或 b<0.4、R²<0.3；或仅升级物理模型即可闭合≥70%差距。（方向：模型不足或度量学假象主导；依据：三选一即推翻制造偏差主因，预算应转物理模型/口径统一。）
**研究设计**：type：配对+受控剂量梯度（同一求解器、同一效率口径）；iv：工艺档（名义 / CD+10nm）与平台（P1 低NA / P2 高NA）；dv：器件效率 η_meas、as-built 残差 r=η_meas−η_asbuilt、回归斜率 b；controls：同求解器版本、同材料 n,k 数据、同效率定义、仿真者对实测盲化；blinding：仿真者对实测结果盲化；判定者只读冻结的残差阈值；randomization：器件编号由预冻 RNG seed 分配工艺档
**抽样计划**：target_n：Pilot 9器件（3基线配对+3 CD+10nm+3重复片），仅可行性不判决；全量 n 由 B1 残差方差定功效；power_analysis：主检验为残差上界检验；以 P1 残差σ≈1 pp 计，n=3 估方差、全量按单侧 α=0.025、power 0.8 反推；stopping_rule：按 M0→M1→M2→M3 阶段门；任一 MUST 块失败即停，不追加样本；exclusion_criteria：预定义：几何 SEM 未测全、功率计未日校准、效率口径不符者剔除；剔除前不得看残差；missing_data：缺任一几何参数的器件整片剔除，不作插补；报告剔除率
**分析计划**：primary_model：r_i = η_meas,i − η_asbuilt,i；F_fab = 1 − mean(|r_i|)/gap；二档回归 η_meas = α + b·η_pred + ε，报告 b 与 95% CI；assumption_checks：Shapiro-Wilk 检残差正态；Levene 检两平台方差齐；违例改稳健回归（Huber）与 bootstrap CI；multiplicity：P1/P2 两平台分别检验，Bonferroni α=0.025；F_fab 与 b 为 intersection-union 必要端点，无需再校正；effect_size：F_fab、b、Cohen's d（as-built 前后配对）；confirmatory：B1 残差、B2 斜率、B3 模型增量三项为验证性；exploratory：B4 实验室漂移为探索性，不得反向污染 Go 判据
**应急预案**：若残差非正态→稳健回归+bootstrap，不改变 Go 阈值方向；若两平台方差不齐→分别估计，不做合并 F_fab；若功率计漂移>0.5 pp→当日数据作废重测
**冻结 Go / No-Go**：Go=3基线器件 as-built 残差均≤3 pp（≈0.28×gap，pilot 放宽）且 CD+10nm 档 η_meas 下降方向与 η_pred 一致；No-Go=基线残差均>5.41 pp（0.5×gap）或 CD 档方向不一致→停，转查求解器/口径，不进入 M2 全量流片；判决量=ΔGAP_A、ΔGAP_B、F_fab、CD 档方向一致性
**结果盲写模板**：[RESULTS TO BE INSERTED: 各器件残差 r 与 F_fab]；[RESULTS TO BE INSERTED: 回归斜率 b 及 95% CI]；[RESULTS TO BE INSERTED: Go/No-Go 判决]
**偏离报告**：任何偏离（含换求解器版本、补测几何、改效率口径）须在 Discussion 记录原因、发生时刻与对 Go 判决的影响；偏离后结论标 exploratory。

### 光频梳 / 微腔光频梳
**平台**：OSF Preregistration（验证性；二项门 + McNemar 配对）　｜　**来源JSON**：prereg_microcomb.json
**研究问题**：收紧膜厚/波导工艺窗口 + 固定泵功率 turnkey 启动后，室温随机裸片 single 亮 DKS 起梳真值良率能否支持 n=100 时双侧95% CP 下界>0.90？
**假设**：
- H1：turnkey 起梳真值 p≈0.97，n=100 观测 k≥96 使 CP 下界 0.90074>0.90；Qi 模态>5×10^6、片内 |ΔFSR|<100 MHz。（方向：p 显著优于0.41基线且达标；依据：公开基线 die 级仅26/64=40.6%；工艺收紧若有效应把良率推至90%以上。）
- H0：p≤0.41 或 p≤0.90（主端点）；配对失败→成功 b 与成功→失败 c 同分布（McNemar b≈c）。（方向：工艺调整无净收益；依据：b≤c 直接否证工艺改进的配对证据。）
**研究设计**：type：同 reticle field 旧/新 die 配对 + 盲态交替上机；iv：工艺配方（旧/新）、上机顺序（交替）；dv：turnkey 起梳成功/失败（五类互斥失败编码）、Qi、|ΔFSR|；controls：独立校准片冻结泵功率 mW；禁人工/扫描失谐；一次上电或方波触发；blinding：判定者盲于旧/新标签；坐标与测试顺序冻结；randomization：预冻 RNG seed 与坐标清单，交替顺序
**抽样计划**：target_n：Pilot 20对=40片；正式 n=100；power_analysis：真值0.90时 k≥96 通过门概率仅0.0237，真值0.95为0.4360、0.97为0.8179——门实际要求 p≈97%，已在预注册披露；stopping_rule：k≤95 或 McNemar 失败即停正式试验回 M0；不追加样本救门；exclusion_criteria：预定义：任何失谐扫描/人工调谐=turnkey污染，记失败不剔除；入组片一律保留主分析；missing_data：原始谱缺失按 No-Go（证据不足），不插补
**分析计划**：primary_model：精确二项双侧95% CP 下界(k,n)；对0.41基线单侧精确二项；配对 McNemar 精确双侧(b,c)；assumption_checks：独立性由坐标清单与交替顺序保证；失效率用二项区间；multiplicity：C1∧C2 为 intersection-union 必要端点，全过即 Go，无需 α 校正；McNemar 与二项为并列必要条件；effect_size：k/n、b−c、失效率、Qi 模态 CI 下界；confirmatory：k 门、McNemar、Qi 模态、|ΔFSR| 四项为验证性；exploratory：五类失败机制（D_int 符号/暗脉冲负对照/LLE）为探索性，与良率门分离
**应急预案**：若失效率>20%→查耦合/封装，不改良率门；若 b+c<20→配对功效不足，延至补足20对再判；若某片谱质量不足→记失败而非剔除
**冻结 Go / No-Go**：Go=k≥18/20 且 b>c 且失效率≤20% 且 turnkey 污染数=0；仅授权进入正式100片设计，不宣称已达>90%；No-Go=k≤17/20 或 b≤c 或失效率>20% 或任一成功依赖失谐扫描→立即停正式试验；判决量=k/20、b/c、失效率、turnkey 污染数
**结果盲写模板**：[RESULTS TO BE INSERTED: k/20 与 CP 下界]；[RESULTS TO BE INSERTED: McNemar b,c 与精确 p]；[RESULTS TO BE INSERTED: 失效率与污染数]
**偏离报告**：任何事后剔除（含 20% 剔除规则）、泵功率调整、判定者解盲须记录；事后剔除结果只作敏感性分析，主分析保留全部入组片。

### 集成量子光子学
**平台**：OSF Preregistration（验证性；结果盲写 + 口径预冻结）　｜　**来源JSON**：prereg_quantum.json
**研究问题**：四种单光子源（QD/LN/SFWM/SPDC）在统一探测/滤波/线路口径下，raw 与 post-selected HOM 可见度差 ΔHOM 能否解释 headline 与同尺 raw 的差距？
**假设**：
- H1：按 raw 与 post-selected 两套口径重算同一批原始数据，≥1 源 ΔHOM≥7.4 pp 且解释该源 headline−raw 差距≥50%；四源在四维上无单一占优者。（方向：口径差异显著且排序会变；依据：审计发现51%/(92%×93%)是残差循环；需定量拆出口径贡献。）
- H0：ΔHOM≈0（两口径一致）、口径参数解盲前无法冻结、或跨源 raw HOM 相对单源自干涉上界比例异常低。（方向：口径不影响结论；依据：若两口径一致则 headline 可直接比较，C1 被拒绝。）
**研究设计**：type：单源对双口径 raw/post + M0 夹具对表 + 阴/阳性对照；iv：源类型（QD×SFWM）、口径（raw/post-selected）、延时；dv：HOM 可见度、ΔHOM、符合计数率、g2(0)；controls：固定探测/滤波/线路/温控/重频归一化；同 SNSPD 与同通带；blinding：口径参数在解盲前冻结；注入已知相干数据验证两分支门可失败；randomization：延时点顺序预冻；装拆重复3次
**抽样计划**：target_n：2源×1功率点×5延时×≥10^4 符合×3次；每段滤波/光纤透射≥10^6计数；power_analysis：ΔHOM 主端点以配对比例检验；7.4 pp 为审计推算的最小可分辨差，n 由每点1e4符合保证统计误差<1 pp；stopping_rule：口径未冻结不得解盲；ΔHOM≈0 或无法冻结即停全矩阵；exclusion_criteria：预定义：g2(0)参考源复现偏差>3 pp、注入错误未判红→整轮作废；后选择条件须解盲前写死；missing_data：缺失延时点不插补，整源重测
**分析计划**：primary_model：HOM(t)=A·exp(−|t|/τ)+c 拟合；ΔHOM = V_post − V_raw（百分点）；解释比例 = ΔHOM/(headline−raw)；assumption_checks：符合计数泊松，用泊松 bootstrap CI；残差用 Q-Q 检；multiplicity：2源×2口径 Bonferroni α=0.025；ΔHOM 与参考源复现为并列必要端点；effect_size：ΔHOM、解释比例、跨源 raw/自干涉上界比；confirmatory：ΔHOM、参考源复现、注入错误检测为验证性；exploratory：跨源四维排序与 headline 排序对比为探索性
**应急预案**：若 QD O 波段与 SPDC 780nm 无法共用1550nm夹具→缩减为单源对，不做四源同夹具；若 ΔHOM 解释比例<50%→停，不宣称口径可解释 headline；若注入错误未判红→夹具失准，重做 M0
**冻结 Go / No-Go**：Go=≥1源 ΔHOM≥7.4 pp 且解释 headline−raw≥50%；参考源复现偏差≤3 pp；注入错误必红；No-Go=ΔHOM≈0 或口径无法预冻结或跨源 raw HOM 不可比→停四源矩阵；判决量=ΔHOM、解释比例、参考源复现偏差、注入检测结果
**结果盲写模板**：[RESULTS TO BE INSERTED: raw/post HOM 与 ΔHOM]；[RESULTS TO BE INSERTED: 解释比例]；[RESULTS TO BE INSERTED: Go/No-Go 与排序变动]
**偏离报告**：解盲后任何口径参数改动均视为偏离，须报告并把结果标 exploratory；讨论先写、结果后插（results-blind）。

### 非线性光子与拓扑光子
**平台**：OSF Preregistration（验证性；筛选用 P0）　｜　**来源JSON**：prereg_nonlinear.json
**研究问题**：TFLN 能否在同一封装内≥3片、零逐器件调参条件下把光纤-光纤 χ² 效率稳定做到>1000 %/W（较152 %/W基线6.58倍）并跨批可复现？
**假设**：
- H1：同一封装≥3片 η_f2f 每片≥1000 %/W、片间极差<3 dB、零加热器调参、跨2晶圆批可复现。（方向：系统级效率达标且可复现；依据：审计复算1000/152=6.58倍；效率乘积205.4/3627.5不闭合，须先实测闭合。）
- H0：η_f2f≤1000 %/W 或仅片内达标/片间极差≥3 dB/需逐器件调参/仅单晶圆批通过。（方向：高效率不可复现或不可系统集成；依据：逐器件调参或单批通过不构成平台结论。）
**研究设计**：type：单批随机12片筛选→同封装3片主测（非耗尽区二次拟合）；iv：晶圆批、片、温度（25/40/60°C）；dv：η_f2f=P_SH,out,fiber/(P_FH,in,fiber)²；controls：同封装、同校准功率计/OSA、锁定后零加热器调参；P_FH<10 mW；blinding：筛选者盲于片在晶圆上的位置；randomization：12片随机抽取，预冻清单
**抽样计划**：target_n：1批随机12片筛选→3片同封装主测；每片≥20功率点×3温度×3次重复；power_analysis：二次拟合 R²>0.98、SH消耗<10% 为功效代理；3片为审计定的最小可判样本；stopping_rule：任一片<1000 %/W 或片间≥3 dB 或调参>0→No-Go，不进2批扩展；exclusion_criteria：预定义：非耗尽区外点、R²≤0.98、SH消耗≥10% 的点剔除；剔除在拟合前完成；missing_data：缺温度点不插补，整片重测
**分析计划**：primary_model：P_SH = η·P_FH²（非耗尽区最小二乘）；η_f2f 为光纤连接器处比值；报告 η_onchip 为诊断；assumption_checks：残差检异方差；功率计交叉校准；R² 与 SH 消耗比阈；multiplicity：3片 max/min 极差为单一判据；批间为第二必要端点，intersection-union；effect_size：η_f2f、片间 dB 极差、热循环保持率；confirmatory：3片效率、片间极差、零调参为验证性；exploratory：η_onchip 诊断、热漂移为探索性
**应急预案**：若二次拟合 R²<0.98→缩窄功率窗重测，不改 η 门；若热循环后保持率<90%→附加稳定性门，仍以主效率为 Go 必要；若效率乘积仍不闭合→保留 CALIBER_CONFLICT 标注，不宣称机制
**冻结 Go / No-Go**：Go=3片全部 η_f2f≥1000 %/W 且片间 max/min≤2（<3 dB）且逐器件加热器调参次数=0；No-Go=任一片<1000 %/W 或片间极差≥3 dB 或需逐器件调参或仅单批→停2批扩展；判决量=η_f2f、片间极差、调参次数、通过率
**结果盲写模板**：[RESULTS TO BE INSERTED: 各片 η_f2f 与 R²]；[RESULTS TO BE INSERTED: 片间极差与调参次数]；[RESULTS TO BE INSERTED: Go/No-Go]
**偏离报告**：任何功率窗调整、片替换、温度点增删须记录；改 η 定义（f2f↔onchip）视为口径变更，结果标 exploratory。

### 二维材料光子学
**平台**：OSF Preregistration（验证性；层级 bootstrap + 负对照）　｜　**来源JSON**：prereg_2dmaterial.json
**研究问题**：200mm 二维材料光子平台的片内聚类相关 ρ 是否使 n=1800 的有效样本跌破良率下界≥90% 的门，且加速应力门是否可被裸 die 负对照证伪？
**假设**：
- H1：量具 σ_sys≤0.3 dB、ρ̂≤0.01、600颗聚类样本重采样良率下侧95%≥90%；应力后失效上界<6%、B10>1000 h；裸 die 负对照不退化。（方向：工艺窗口与应力门均有效；依据：审计复算 ρ=.01→DEFF2.99、n_eff≈602；需先验估 ρ 才能定全量。）
- H0：ρ 使 n_eff 跌破使汇总 Wilson 下界≥90% 的门槛（需 k≥1645/1800），或裸 die 负对照也退化（应力门无效），或量具 σ_sys>0.3 dB。（方向：判据在本平台不可执行；依据：伪重复或负对照失效会制造假阳性良率/可靠性。）
**研究设计**：type：量具对齐+层级聚类抽样+应力/负对照三组；iv：批/片层级、应力类型（85/85、−40↔85）、裸 die 负对照；dv：器件良率、ICC ρ̂、失效率、插损 IL；controls：同探针台/耦合台、die ID 为唯一独立单元、批/片为随机效应；blinding：判定者盲于应力组别；randomization：位点与 die 由预冻 RNG 分配
**抽样计划**：target_n：量具2片×5日；B1-pilot 600颗（1批×3片×200颗）+CD子样本60；B2-pilot 应力40+未应力20+裸die20=80；power_analysis：n=1800 p=.90 Wilson 下界0.8853<0.90；要≥0.90 需 k≥1645；聚类 m=200 ρ=.01→DEFF2.99、n_eff≈602，故先估ρ；stopping_rule：ρ̂>.01 或负对照退化或 σ_sys>.3 dB→停全量1800/250；exclusion_criteria：预定义：量具未对齐日的数据、无 die ID 的测点剔除；负对照退化则整应力门作废；missing_data：缺位点不插补，按整片重测
**分析计划**：primary_model：良率 p̂ 以 die 为独立单元；层级 ICC ρ̂；聚类 bootstrap 下侧95%界；DEFF=1+(m−1)ρ；assumption_checks：Q-Q 检正态；Levene 检方差；ICC 用 ANOVA 估计；multiplicity：B1/B2/B3 三项 intersection-union 硬门，无需 α 校正；effect_size：良率下界、ρ̂、失效上界、B10、ΔIL；confirmatory：B1 良率、B2 应力、B3 封装 IL 为验证性；B4/B5 为 NICE 不得反向污染；exploratory：CD 子样本、退化中位数为探索性
**应急预案**：若 ρ̂>.01→改分层抽样/增独立片数，不硬套 n=1800；若负对照退化→应力门无效，重设应力条件；若 σ_sys>.3 dB→量具整改后重测，数据作废
**冻结 Go / No-Go**：Go=良率汇总 Wilson 下侧95%≥90% 且最差片点估计≥85%；应力各≤2/125失效且上界<6%、B10>1000 h；封装 IL 95分位≤6 dB、σ≤0.5 dB；No-Go=任一硬门槛未过或负对照退化或 σ_sys>.3 dB→停全量，维持实验室投入；判决量=良率下界、ρ̂、失效上界、IL 分位、σ_sys
**结果盲写模板**：[RESULTS TO BE INSERTED: ρ̂ 与 n_eff]；[RESULTS TO BE INSERTED: 良率下界与失效上界]；[RESULTS TO BE INSERTED: Go/No-Go]
**偏离报告**：任何抽样层级改动、应力时间点提前、CD 子样本纳入主分析均视为偏离，须记录并标 exploratory；B4/B5 结果不得回写硬门。

### 太赫兹与中红外光子
**平台**：OSF Preregistration（验证性；测量链前置门 + 结果盲写）　｜　**来源JSON**：prereg_thz.json
**研究问题**：group-IV THz QCL 的室温连续激射是材料能力还是测量伪影？先证测量链可判（P0），再在冻结口径下筛查三批器件。
**假设**：
- H1：应变补偿 n-Ge/SiGe 在 300 K±2 K 以 DC 连续≥3600 s 激射，主模3–5 THz、P_CW≥1 mW、器件WPE≥0.1%、墙插≥0.03%；III-V 对照同口径标定后归因于材料体系。（方向：室温 CW 达标且非伪影；依据：Grange NEGF 预测为理论，须实测；基座300K≠有源区，需温度判据冻结。）
- H0：三批无可重复阈值/无相干谱/低于功率效率门槛；观测为热发光、电致发光、脉冲伪影或III-V残留。（方向：室温 CW 不成立；依据：弱信号校准不足会把伪影读成激射。）
**研究设计**：type：三阶段门 P0 测量链→P1 首批筛查→P2 跨批确认；B4 独立参考臂；iv：材料体系（group-IV / III-V对照）、温度、偏置方式（DC/CW）；dv：P_CW、中心频率、WPE、墙插效率、连续时长；controls：两路功率计交叉标定、弱信号注入、有源区温度判据、335GHz 与2.4THz 配置分离；blinding：功率计读数由双人独立记录；randomization：标定点顺序预冻结
**抽样计划**：target_n：P0：1条III-V QCL，3温度×3次CW LIV、≥5功率标定点、0.01/0.1/1 mW弱信号注入；P1：1批6条最多1条做3600s；P2：3独立外延批各1条；power_analysis：功率计偏差≤10%、阴性背景<1mW门槛1/10 为测量链可判代理；三批各1条为跨批可重复最小集；stopping_rule：P0 任一基线/弱信号校准失败→停 B1 并修测量链（不得解释为材料失败）；exclusion_criteria：预定义：基座温度代理未冻结、脉冲占空比数据、335GHz 与2.4THz 混用→剔除；B4 同天线跨频段不可执行；missing_data：缺失标定点不插补，重做标定
**分析计划**：primary_model：P_CW=f(I) 连续判定；WPE=P_CW/P_elec；墙插=P_CW/P_wall；≥3600s 连续性按无中断时长计；assumption_checks：功率计交叉偏差≤10%；弱信号段线性与零点漂移检；阴性背景阈值；multiplicity：三批各1条为 intersection-union 必要端点；B4 为独立 NICE 门；effect_size：P_CW、WPE、墙插、连续时长、中心频率；confirmatory：P0 测量链、P1 首条、P2 三批为验证性；B3 α(λ) 表为探索性；exploratory：2–8 μm 吸收谱全表为探索性
**应急预案**：若基座温度无法代理有源区→加红外测温或放弃室温判据；若弱信号段非线性→修探测链，不改功率门；若 B4 跨频段不可执行→拆为335GHz参考臂单独判
**冻结 Go / No-Go**：Go=P0测量链通过；B1三批各有≥1条 300K±2K DC 连续≥3600s、P_CW≥1mW、WPE≥0.1%、墙插≥0.03%；No-Go=若 B2 通过而 B1 三批均无室温CW激射或最佳 P_CW<0.1mW/WPE<0.01%→group-IV 室温原型 No-Go；仅功率不足判弱Go转低功率本振；判决量=P_CW、WPE、墙插、连续时长、跨批可重复性
**结果盲写模板**：[RESULTS TO BE INSERTED: P0 功率计交叉与弱信号线性]；[RESULTS TO BE INSERTED: 三批 P_CW/WPE/连续时长]；[RESULTS TO BE INSERTED: Go/弱Go/No-Go]
**偏离报告**：P0 未过而继续解释材料=严重偏离，禁止；B4 拆分、温度判据变更须预注册更新后再执行；讨论先写、结果后插。

## 证据清单
| # | 预注册协议 | 判决摘要 | 依据 |
| --- | --- | --- | --- |
| 1 | 超表面 / 平面光学 | 3基线器件 as-built 残差均≤3 pp（≈0.28×gap，pilot 放宽）且 CD+10nm 档 η_meas 下降方向与 η_pred 一致 | [证据JSON](outputs/deep-research/prereg_metasurface.json) |
| 2 | 光频梳 / 微腔光频梳 | k≥18/20 且 b>c 且失效率≤20% 且 turnkey 污染数=0；仅授权进入正式100片设计，不宣称已达>90% | [证据JSON](outputs/deep-research/prereg_microcomb.json) |
| 3 | 集成量子光子学 | ≥1源 ΔHOM≥7.4 pp 且解释 headline−raw≥50%；参考源复现偏差≤3 pp；注入错误必红 | [证据JSON](outputs/deep-research/prereg_quantum.json) |
| 4 | 非线性光子与拓扑光子 | 3片全部 η_f2f≥1000 %/W 且片间 max/min≤2（<3 dB）且逐器件加热器调参次数=0 | [证据JSON](outputs/deep-research/prereg_nonlinear.json) |
| 5 | 二维材料光子学 | 良率汇总 Wilson 下侧95%≥90% 且最差片点估计≥85%；应力各≤2/125失效且上界<6%、B10>1000 h；封装 IL 95分位≤6 dB、σ≤0.5 dB | [证据JSON](outputs/deep-research/prereg_2dmaterial.json) |
| 6 | 太赫兹与中红外光子 | P0测量链通过；B1三批各有≥1条 300K±2K DC 连续≥3600s、P_CW≥1mW、WPE≥0.1%、墙插≥0.03% | [证据JSON](outputs/deep-research/prereg_thz.json) |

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
- 所有阈值沿用前序已核验报告，本轮只做预注册结构化，不新增未核实数字。
- 预注册不等于注册报告：本包可在 OSF 登记，若需原则上接受须投支持 RR 的期刊走 Stage 1 评审。
- 结果盲写要求讨论先写、结果后插；任何偏离须在 Discussion 记录并标 exploratory。
