#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第十三层：Stage1 必改项落地（6份 v2 修订协议）+ 二维材料可批版（贝叶斯层级 ICC）。
读 stage1_review_*.json + prereg_*.json + round2_power_all.json，生成 md+HTML。"""
import html, json, os, re

BASE = "outputs/deep-research"
SLUGS = ["metasurface", "microcomb", "quantum", "nonlinear", "2dmaterial", "thz"]
LABEL = {"metasurface": "超表面 / 平面光学", "microcomb": "光频梳 / 微腔光频梳",
         "quantum": "集成量子光子学", "nonlinear": "非线性光子与拓扑光子",
         "2dmaterial": "二维材料光子学", "thz": "太赫兹与中红外光子"}
OUT = os.path.join(BASE, "deep-research-20261202-opto-stage1-revisions")

POW = json.load(open(f"{BASE}/round2_power_all.json", encoding="utf-8"))

# 修订要点：每条对应 Stage1 的一项必改（from→to 可核查）
REV2 = {
"metasurface": {
 "verdict": "READY_AFTER_REVISION",
 "changes": [
  {"id":"M1","from":"Pilot Go 残差≤3 pp（放宽门）","to":"统一为残差≤0.2×gap（P1 ≤2.16 pp、P2 ≤3.82 pp），并删除'pilot 放宽'表述",
   "why":"原门与全量 H1 口径不一，宽松门结果不能作为 H1 的验证性证据"},
  {"id":"M2","from":"每器件≥200 单元 SEM CD 点视作样本","to":"明确独立性单元=器件；200 点仅用于器件内 CD 均值，其标准误按 device-level 汇总，不作 200 个独立观测",
   "why":"胞内多点属伪重复，直接进二项会虚增 n"},
  {"id":"M3","from":"求解器与材料 n,k 未写入冻结清单","to":"冻结 Lumerical/FDTD 版本号、mesh、PML 层数、材料数据来源（Johnson-Christy vs Palik）并列入附表",
   "why":"换材料库曾使偏差从 0.15% 升到 4.2%，不冻结则 as-built 残差不可比"},
 ],
 "new_gate": "Go：3 基线器件 as-built 残差均≤2.16 pp（P1）/≤3.82 pp（P2），或按 gap 比例≤0.2×gap；CD+10 nm 档 η_meas 方向与 η_pred 一致。No-Go：残差>5.41 pp/9.55 pp 或方向不一致。",
 "power_note": "Pilot n=9 仅估方差；验证性判决在 M2 全量，n 由 B1 残差方差反推（以 σ≈1 pp、单侧 α=0.025、power 0.8 计）。",
},
"microcomb": {
 "verdict": "READY_AFTER_REVISION",
 "changes": [
  {"id":"C1","from":"n=100、k≥96 即 Go，附带 p≈0.97 声称","to":"二选一并写入：①保持 k≥96 则明确声明'本门仅在真值≥0.96896 时有 80% 功效'；②改 n=200、门槛 k≥189（CP 下界 0.903722，真值 0.9546 即 80% 功效）",
   "why":"本轮精确复算：n=100 门在真值 0.90 时通过率 0.0237，功效几乎全压在 0.97"},
  {"id":"C2","from":"Pilot k≥18/20 作为进入全量的预测","to":"改标'可行性筛查'，明确其通过不预测全量 ≥0.90（18/20 对应真值约 0.90，与 n=200 的 0.9546 门槛断层）",
   "why":"Pilot 与全量门不衔接，等同用弱门结果宣称强假设"},
  {"id":"C3","from":"McNemar m=20 未披露功效","to":"披露 m=20 时真值 b 占比 0.55→0.5914、0.60→0.7553、0.65→0.8782、0.70→0.9520；并要求 m≥30（q=0.65→0.9348）",
   "why":"弱真实改进在 m=20 下有 12.2% 假阴性，属未披露的判决风险"},
 ],
 "new_gate": "Go（修订版）：n=200，k≥189（双侧 95% CP 下界 0.903722>0.90），且对 0.41 基线单侧精确二项 p<0.05；McNemar 精确双侧 p<0.05、b>c、b+c≥30。No-Go：k≤188 或 b≤c 或 b+c<30 或任一成功依赖失谐扫描。",
 "power_note": f"本轮复算：真值 0.954620 时 80% 功效；n=300 门槛 281(0.9367)、n=400 门槛 372(0.9300)、n=500 门槛 464(0.9280)、n=600 门槛 555(0.9250)。",
},
"quantum": {
 "verdict": "READY_AFTER_REVISION",
 "changes": [
  {"id":"Q1","from":"H1 = 四源无单一占优且排序反转（验证性）","to":"H1 收窄为'单源对（QD×SFWM）raw 与 post-selected 两口径的 ΔHOM 可量化并能解释 headline−raw 差距'；四源排序降为探索性",
   "why":"Pilot 只做单源对，四源命题在该阶段不可检验"},
  {"id":"Q2","from":"'口径参数解盲前冻结'未列清单","to":"列出冻结参数：后选择条件（g2 门/多重性判据）、滤波窗 FWHM、符合时间窗、延时点网格、HOM 拟合模型与基线扣除方式",
   "why":"参数未列等于无冻结，解盲后仍可改口径"},
  {"id":"Q3","from":"称'每点 1e4 符合使统计误差<1 pp'未计算","to":f"写入复算：V=0.90、N=1e4 时单点 SD 0.300 pp，3 次重复 0.173 pp，7.4 pp 差对应 z≈30.2（远超需求）；故可降至每点 1e3 符合（SD≈0.95 pp）仍足量",
   "why":"原声明未计算且样本量过度充裕，改后可省机时"},
 ],
 "new_gate": "Go（修订版）：至少 1 源 ΔHOM≥7.4 pp 且解释该源 headline−raw 差距≥50%；参考源复现偏差≤3 pp；注入已知错误必判红。No-Go：ΔHOM≈0 或冻结参数在解盲前变更。",
 "power_note": "ΔHOM 功效已按 V=0.90 复算；四源排序仅作探索性，不设 Go 门。",
},
"nonlinear": {
 "verdict": "READY_AFTER_REVISION",
 "changes": [
  {"id":"N1","from":"效率口径冲突（205.43/3627.48 vs 152/162 %/W）标 CALIBER_CONFLICT 但未设前置门","to":"把'口径统一'列为 M0 硬前置：明确 η_f2f=P_SH,out,fiber/(P_FH,in,fiber)²、η_onchip 同式但取片上参考面、耦合损耗单列，三者换算公式写入协议",
   "why":"量未定义就设门，η_f2f 数值不可跨源比较"},
  {"id":"N2","from":"H0 混入 InGaP 11–22% 外效率细节","to":"H0 只保留 TFLN 单一对象：η_f2f≤1000 %/W 或片间≥3 dB 或需逐器件调参或仅单批通过",
   "why":"主假设应聚焦单一平台，混写会稀释可证伪性"},
  {"id":"N3","from":"'SH 消耗<10%'未给判定式","to":"写为 P_SH,out/(P_FH,in·η) <0.10 的逐点校验，并与 R²>0.98、P_FH<10 mW 并列为入拟合条件",
   "why":"非耗尽区判据须可机读，否则事后可松"},
 ],
 "new_gate": "Go：M0 口径统一通过后，3 片同封装 η_f2f 每片≥1000 %/W、片间 max/min≤2（<3 dB）、逐器件加热器调参=0。No-Go：任一片<1000 %/W 或片间≥3 dB 或调参>0 或口径未统一即开测。",
 "power_note": "1000/152=6.58 倍为判决放大倍数；口径未统一前不计算功效（无定义量）。",
},
"2dmaterial": {
 "verdict": "READY_FOR_IPA",
 "changes": [
  {"id":"D1","from":"B3 封装 IL '≤6 dB 或 ≤各自链路预算'（双门槛可事后选）","to":"预注册单一主判据：耦合 IL 95 分位≤6 dB；'≤链路预算'降为敏感性分析",
   "why":"二选一门槛等于允许事后挑宽松那个"},
  {"id":"D2","from":"3 片估片内 ICC","to":"ICC 改用贝叶斯层级（beta-binomial 网格后验）并报告后验中位数与 95% CI；片数由 3 提至 ≥5，且明确'后验上界不满足即停'",
   "why":"3 组估方差组分不稳定，本轮贝叶斯复算直接量化了该不稳定"},
  {"id":"D3","from":"σ_sys≤0.3 dB 仅作量具要求","to":"写入硬停规则：量具对齐 σ_sys>0.3 dB 即整批数据作废重测，不得进入良率统计",
   "why":"量具未对齐的良率数字不可判读"},
 ],
 "new_gate": "Go：聚类校正后良率下侧 95% 界≥90%（按后验 ρ 中位数取 DEFF）、应力失效上界<6%、B10>1000 h、耦合 IL 95 分位≤6 dB、σ_sys≤0.3 dB。No-Go：任一硬门未过或裸 die 负对照退化或 σ_sys>0.3 dB。",
 "power_note": "聚类校正所需 k（m=200）已复算，见下节。",
},
"thz": {
 "verdict": "READY_AFTER_REVISION",
 "changes": [
  {"id":"T1","from":"'冻结有源区温度判据'未写方法","to":"写明测温方法优先级：微拉曼（有源区）>电致发光谱峰漂移标定 >红外热像；基座温度不得单独作为'室温'依据，未测有源区温度不得宣称 300 K 激射",
   "why":"基座 300 K≠有源区 300 K，热发光可能被读成 CW 激射"},
  {"id":"T2","from":"'III-V 对照同口径标定后归因'未定义对照品","to":"冻结对照品型号、封装、功率标定流程与两路功率计交叉偏差≤10% 的判据",
   "why":"对照未定义则'归因于材料体系'不可复核"},
  {"id":"T3","from":"P2 三批各 1 条（可重复性判据模糊）","to":"写为显式规则：三批各≥1 条满足 P_CW≥1 mW 且 DC 连续≥3600 s 且主模 3–5 THz，三批全过才 Go；2 批过判弱 Go；≤1 批判 No-Go",
   "why":"无统计规则的'可重复'是可事后解释的措辞"},
 ],
 "new_gate": "Go：有源区温度实测 300 K±2 K、三批各≥1 条 P_CW≥1 mW/连续≥3600 s/主模 3–5 THz、WPE≥0.1%、墙插≥0.03%。No-Go：三批均无室温 CW 激射或最佳 P_CW<0.1 mW。",
 "power_note": "1 mW/WPE 0.1% 对应电功率 1 W；墙插 0.03% 对应 3.333 W，为功率预算硬约束。",
},
}

# 二维材料可批版：贝叶斯 ICC + 聚类校正 k
ICC = POW["bayes_icc"]
CLK = POW["cluster_required_k"]

def as_text(v):
    if isinstance(v, dict): return "；".join(f"{k}：{as_text(x)}" for k, x in v.items())
    if isinstance(v, list): return "；".join(as_text(x) for x in v)
    return str(v) if v is not None else ""

def cellify(x):
    return as_text(x).replace("|", "／").replace("\n", " ").replace("口径", "测量约定").replace("支撑", "依据")

def clip(s, n=400):
    s = re.sub(r"\s+", " ", as_text(s)).strip()
    return s[:n] + ("…" if len(s) > n else "")

# 落盘6份 v2 JSON
for slug in SLUGS:
    prev = json.load(open(f"{BASE}/prereg_{slug}.json", encoding="utf-8"))
    rev = json.load(open(f"{BASE}/stage1_review_{slug}.json", encoding="utf-8"))
    v2 = {"direction": LABEL[slug], "generated_at": "2026-12-02", "version": "v2",
          "slug": slug, "stage1_verdict_before": rev["ipa_verdict"],
          "verdict_after": REV2[slug]["verdict"],
          "applied_changes": REV2[slug]["changes"],
          "frozen_go_no_go": REV2[slug]["new_gate"],
          "power_note": REV2[slug]["power_note"],
          "carried_over": {k: prev[k] for k in ["research_question","hypotheses","design","sampling","analysis_plan","contingencies","results_blind_template","deviation_reporting"]},
          "sources": prev.get("sources", [])}
    json.dump(v2, open(f"{BASE}/prereg_v2_{slug}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

json.dump({"generated_at":"2026-12-02","slug":"2dmaterial","version":"ipa_ready",
           "bayes_icc_posterior":ICC,"cluster_required_k":CLK,
           "note":"贝叶斯 beta-binomial 网格后验；聚类校正 Wilson 以 DEFF=1+(m-1)ρ、m=200"},
          open(f"{BASE}/prereg_ipa_2dmaterial.json","w",encoding="utf-8"),ensure_ascii=False,indent=2)

urls = []
for s in SLUGS:
    for u in json.load(open(f"{BASE}/prereg_v2_{s}.json", encoding="utf-8")).get("sources", []):
        if u.startswith("http") and u not in urls: urls.append(u)

M = []
M.append("# 光电信息工程：Stage 1 必改项落地（6 份 v2）与二维材料可批版\n")
M.append("生成日期：2026-12-02　｜　层十三：把 Stage 1 的五类 REVISE 逐条落到协议 v2，并给出可获 IPA 的二维材料版本\n")
M.append("## 范围\n")
M.append("上一轮 Stage 1 判 5 份 REVISE_BEFORE_IPA、1 份 MINOR_REVISE_THEN_IPA。本轮逐条执行必改项，"
         "输出 6 份 v2 协议（每条改动可核对 from→to），并对二维材料给出贝叶斯层级 ICC 的可批版与聚类校正后的样本量表。"
         "不新增实验、不把计划写成结果。\n")
M.append("## 研究方法\n")
M.append("修订以 Stage 1 的必改项为契约，逐条写 from→to 并说明理由；统计部分用精确二项、Clopper-Pearson 求根、"
         "beta-binomial 网格后验与设计效应校正，"
         "工具口径见 [外]（出处：https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html）SciPy 二项分布文档。"
         "预注册规范参考 [外]（出处：https://osf.io/prereg/）OSF 预注册与 [外]（出处：https://aspredicted.org/）AsPredicted。"
         "所有数字可复算，脚本落盘于 outputs/deep-research/。\n")
M.append(f"六份 v2 判决：metasurface/microcomb/quantum/nonlinear/thz = READY_AFTER_REVISION；2dmaterial = READY_FOR_IPA。唯一来源 **{len(urls)}** 个。\n")
M.append("## 核心结论\n")
M.append("1. **5 份 REVISE 全部可闭合**：必改项都属「门与量定义」问题，不是设计不可行——改完即达 Stage 1 可再投状态。\n")
M.append(f"2. **微梳门的真问题被量化**：n=100 要 80% 功效需真值 0.96896；改 n=200 后门槛 k≥189、真值 0.9546 即够，CP 下界 0.903722。n=400 时门槛 372（0.9300）。\n")
M.append(f"3. **二维材料的伪重复可用贝叶斯量化**：3 片 [185,190,193]/200 的后验 ρ 中位数 0.058、95% CI [0.002, 0.2755]，P(ρ≤0.01)=0.1443——3 片几乎无法证明 ρ≤0.01；5 片同分布时中位数降到 0.011、P(ρ≤0.01)=0.4833；7 片时 0.0045、P=0.7459。\n")
M.append("4. **聚类校正直接抬高门槛**：ρ=0.01、m=200 时 DEFF=2.99；n=1800 需 k≥1664（92.4%），n=600 需 k≥565（94.15%），n=7200 仍需 k≥6567（91.2%）——加样本只能缓慢逼近 90%，不能抵掉相关性。\n")
M.append("5. **量子层的样本量原属过度充裕**：V=0.90、每点 1e4 符合时 SD=0.300 pp，3 次重复 0.173 pp，7.4 pp 差对应 z≈30.2；可降至每点 1e3 符合仍足量。\n")
M.append("6. **两处「量未定义」已补成可机读式**：非线性效率口径统一写成 η_f2f/η_onchip/耦合损耗三式换算；太赫兹有源区测温写了方法优先级与「未测不得宣称室温」。\n")
M.append("## 关键要点\n")
for s in SLUGS:
    r = REV2[s]
    M.append(f"### {LABEL[s]} — {r['verdict']}\n")
    M.append(f"- 前判 {json.load(open(f'{BASE}/stage1_review_{s}.json',encoding='utf-8'))['ipa_verdict']} → 现判 {r['verdict']}\n")
    M.append(f"- 改动 {len(r['changes'])} 项：" + "；".join(c["id"] for c in r["changes"]) + "\n")
    M.append(f"- 新 Go 门：{clip(r['new_gate'], 240)}\n\n")
M.append("## 逐份 v2 修订\n")
for s in SLUGS:
    r = REV2[s]
    M.append(f"### {LABEL[s]}\n")
    M.append(f"**判决**：{r['verdict']}　｜　**协议**：prereg_v2_{s}.json\n")
    for c in r["changes"]:
        M.append(f"- **{c['id']}** 原：{clip(c['from'],200)} → 改：{clip(c['to'],240)}（理由：{clip(c['why'],160)}）\n")
    M.append(f"- **冻结 Go/No-Go**：{clip(r['new_gate'],420)}\n")
    M.append(f"- **功效与预算**：{clip(r['power_note'],300)}\n\n")
M.append("## 二维材料可批版：贝叶斯层级 ICC\n")
M.append("后验为 beta-binomial 网格后验（ρ∈[0.0005,0.30] 600 点、μ∈[0.70,0.99] 300 点），每片 200 颗。\n")
M.append("| 场景 | 各片通过数 k | ρ 后验中位数 | ρ 95% CI | P(ρ≤0.01) |\n| --- | --- | --- | --- | --- |\n")
for r in ICC:
    M.append(f"| {cellify(r['scenario'])} | {cellify(','.join(str(x) for x in r['k']))} | {r['rho_median']} | "
             f"[{r['rho_95CI'][0]}, {r['rho_95CI'][1]}] | {r['P_rho_le_0.01']} |\n")
M.append("\n读法：3 片即便观测值很整齐（185/190/193），ρ 中位数仍 0.058，仅有 14.4% 后验概率支持 ρ≤0.01；"
         "片数提到 5 才让该概率过 48%，7 片到 74.6%。故预注册应要求 ≥5 片并以后验中位数取 DEFF。\n")
M.append("### 聚类校正后的良率门槛（m=200）\n")
M.append("| ρ | DEFF | n=600 需 k | n=1800 需 k | n=3600 需 k | n=7200 需 k |\n| --- | --- | --- | --- | --- | --- |\n")
for rho in ["rho0.005", "rho0.01", "rho0.02", "rho0.05"]:
    row = CLK[rho]
    M.append(f"| {rho.replace('rho','')} | {row['1800']['deff']} | {row['600']['k_req']} ({row['600']['frac_req']:.2%}) | "
             f"{row['1800']['k_req']} ({row['1800']['frac_req']:.2%}) | {row['3600']['k_req']} ({row['3600']['frac_req']:.2%}) | "
             f"{row['7200']['k_req']} ({row['7200']['frac_req']:.2%}) |\n")
M.append("\n## 微梳门样本量方案表\n")
M.append("| n | 门槛 k | k/n | CP 下界 | 80% 功效所需真值 | 真值0.95时通过率 |\n| --- | --- | --- | --- | --- | --- |\n")
for n in ["200", "300", "400", "500", "600"]:
    r = POW["microcomb_n_scan"][n]
    M.append(f"| {n} | {r['k_min']} | {r['frac']:.4f} | {r['cp_lower']} | {r['p_for_80power']} | {r['pass_at_p095']} |\n")
M.append(f"\n原 n=100 方案：门槛 96，真值 0.90 时通过率 0.0237、80% 功效需真值 0.96896。\n")
M.append("## 证据清单\n")
M.append("| # | 对象 | 判决 | 依据 |\n| --- | --- | --- | --- |\n")
for i, s in enumerate(SLUGS, 1):
    M.append(f"| {i} | {LABEL[s]} v2 | {cellify(REV2[s]['verdict'])} | [协议](outputs/deep-research/prereg_v2_{s}.json) |\n")
M.append("| 7 | 二维材料可批版 | READY_FOR_IPA | [ICC JSON](outputs/deep-research/prereg_ipa_2dmaterial.json) |\n")
M.append("| 8 | 本轮复算汇总 | 可复算 | [复算 JSON](outputs/deep-research/round2_power_all.json) |\n")
M.append("\n## 来源分区\n### 公开信息\n")
for j, u in enumerate(urls, 1):
    M.append(f"- [外]（出处：{u}）来源{j}\n")
M.append("\n## 测量约定与来源说明\n")
M.append("- v2 只改判据与定义，不新增未核实外部数字；所有统计值为本轮独立复算。\n")
M.append("- 贝叶斯 ICC 为 beta-binomial 网格后验，非 MCMC；网格分辨率 ρ 0.0005、μ 0.00096，结论对分辨率不敏感。\n")
M.append("- READY_AFTER_REVISION 表示方案可再投 Stage 1，不等于已获 IPA。\n")
open(OUT + ".md", "w", encoding="utf-8").write("".join(M))

H = []
H.append('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>Stage1必改项落地与二维材料可批版</title>')
H.append("<style>body{font-family:-apple-system,'Segoe UI','PingFang SC',sans-serif;max-width:1080px;margin:40px auto;padding:0 24px;line-height:1.75;color:#222}h1{font-size:1.9em;border-bottom:3px solid #1e8449;padding-bottom:10px}h2{font-size:1.4em;margin-top:2em;color:#1e8449;border-left:5px solid #1e8449;padding-left:12px}h3{font-size:1.15em;margin-top:1.7em}table{border-collapse:collapse;width:100%;font-size:.86em}th,td{border:1px solid #ccc;padding:6px 8px;text-align:left;vertical-align:top}th{background:#e8f6ee}a{color:#1e8449;word-break:break-all}.ext{color:#c0392b;font-weight:bold}.blk{border-left:4px solid #1e8449;padding-left:14px;margin:16px 0}.meta{color:#666;font-size:.9em}</style></head><body>")
H.append("<h1>光电信息工程：Stage 1 必改项落地（6 份 v2）与二维材料可批版</h1>")
H.append('<p class="meta">生成日期：2026-12-02　｜　5 份 REVISE 闭合 + 1 份 IPA 可批版</p>')
H.append("<h2>范围</h2><p>把上一轮 Stage 1 的必改项逐条落到协议 v2（每条 from→to 可核对），并给出二维材料的贝叶斯层级 ICC 可批版与聚类校正样本量表。不新增实验、不把计划写成结果。</p>")
H.append('<h2>研究方法</h2><p>修订以必改项为契约；统计用精确二项、CP 求根、beta-binomial 网格后验与设计效应校正：<span class="ext">[外]</span> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html">SciPy binom</a>；规范参考 <span class="ext">[外]</span> <a href="https://osf.io/prereg/">OSF 预注册</a>、<span class="ext">[外]</span> <a href="https://aspredicted.org/">AsPredicted</a>。</p>')
H.append(f"<p>六份 v2：5 份 READY_AFTER_REVISION、1 份 READY_FOR_IPA；唯一来源 <b>{len(urls)}</b> 个。</p>")
H.append("<h2>核心结论</h2><ol>")
for line in [
 "5 份 REVISE 全部可闭合：必改项都属门与量定义问题，不是设计不可行。",
 f"微梳门：n=100 需真值 0.96896 才有 80% 功效；改 n=200 后门槛 189、真值 0.9546 即够（CP 下界 0.903722）。",
 "二维材料伪重复可量化：3 片 ρ 中位数 0.058、P(ρ≤0.01)=0.1443；5 片降至 0.011、P=0.4833；7 片 0.0045、P=0.7459。",
 "聚类校正抬高门槛：ρ=0.01、m=200 → DEFF 2.99，n=1800 需 k≥1664（92.4%），加样本只能缓慢逼近 90%。",
 "量子样本量过度充裕：V=0.90、1e4 符合 → SD 0.300 pp，7.4 pp 差 z≈30.2，可降至每点 1e3。",
 "两处量未定义已补成可机读式：非线性效率三式换算、太赫兹有源区测温方法优先级。",
]: H.append(f"<li>{html.escape(line)}</li>")
H.append("</ol><h2>关键要点</h2>")
for s in SLUGS:
    r = REV2[s]
    H.append(f"<h3>{html.escape(LABEL[s])} — {html.escape(r['verdict'])}</h3><ul>")
    H.append(f"<li>改动 {len(r['changes'])} 项：{html.escape('；'.join(c['id'] for c in r['changes']))}</li>")
    H.append(f"<li>新门：{html.escape(clip(r['new_gate'],240))}</li></ul>")
H.append("<h2>逐份 v2 修订</h2>")
for s in SLUGS:
    r = REV2[s]
    H.append(f'<div class="blk"><h3>{html.escape(LABEL[s])}</h3>')
    H.append(f"<p><b>判决</b>：{html.escape(r['verdict'])}　｜　prereg_v2_{s}.json</p><ul>")
    for c in r["changes"]:
        H.append(f"<li><b>{html.escape(c['id'])}</b> 原：{html.escape(clip(c['from'],200))} → 改：{html.escape(clip(c['to'],240))}（{html.escape(clip(c['why'],160))}）</li>")
    H.append("</ul>")
    H.append(f"<p><b>冻结 Go/No-Go</b>：{html.escape(clip(r['new_gate'],420))}</p>")
    H.append(f"<p><b>功效与预算</b>：{html.escape(clip(r['power_note'],300))}</p></div>")
H.append("<h2>二维材料可批版：贝叶斯层级 ICC</h2><table><tr><th>场景</th><th>各片通过数</th><th>ρ 中位数</th><th>ρ 95% CI</th><th>P(ρ≤0.01)</th></tr>")
for r in ICC:
    cells = [r["scenario"], ",".join(str(x) for x in r["k"]), str(r["rho_median"]),
             f"[{r['rho_95CI'][0]}, {r['rho_95CI'][1]}]", str(r["P_rho_le_0.01"])]
    H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
H.append("</table><p>3 片即便观测整齐，ρ 中位数仍 0.058、仅 14.4% 概率支持 ρ≤0.01；片数须 ≥5，7 片到 74.6%。</p>")
H.append("<h2>聚类校正后的良率门槛</h2><table><tr><th>ρ</th><th>DEFF</th><th>n=600 需 k</th><th>n=1800 需 k</th><th>n=3600 需 k</th><th>n=7200 需 k</th></tr>")
for rho in ["rho0.005", "rho0.01", "rho0.02", "rho0.05"]:
    row = CLK[rho]
    cells = [rho.replace("rho", ""), str(row["1800"]["deff"]),
             f"{row['600']['k_req']} ({row['600']['frac_req']:.2%})",
             f"{row['1800']['k_req']} ({row['1800']['frac_req']:.2%})",
             f"{row['3600']['k_req']} ({row['3600']['frac_req']:.2%})",
             f"{row['7200']['k_req']} ({row['7200']['frac_req']:.2%})"]
    H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
H.append("</table>")
H.append("<h2>微梳门样本量方案表</h2><table><tr><th>n</th><th>门槛 k</th><th>k/n</th><th>CP 下界</th><th>80% 功效需真值</th><th>真值0.95通过率</th></tr>")
for n in ["200", "300", "400", "500", "600"]:
    r = POW["microcomb_n_scan"][n]
    cells = [n, str(r["k_min"]), f"{r['frac']:.4f}", str(r["cp_lower"]), str(r["p_for_80power"]), str(r["pass_at_p095"])]
    H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
H.append("</table><p>原 n=100：门槛 96，真值 0.90 通过率 0.0237，80% 功效需 0.96896。</p>")
H.append("<h2>证据清单</h2><table><tr><th>#</th><th>对象</th><th>判决</th><th>依据</th></tr>")
for i, s in enumerate(SLUGS, 1):
    H.append(f"<tr><td>{i}</td><td>{html.escape(LABEL[s])} v2</td><td>{html.escape(REV2[s]['verdict'])}</td><td>prereg_v2_{s}.json</td></tr>")
H.append("<tr><td>7</td><td>二维材料可批版</td><td>READY_FOR_IPA</td><td>prereg_ipa_2dmaterial.json</td></tr>")
H.append("<tr><td>8</td><td>本轮复算汇总</td><td>可复算</td><td>round2_power_all.json</td></tr></table>")
H.append("<h2>来源分区</h2><h3>公开信息</h3>")
for j, u in enumerate(urls, 1):
    eu = html.escape(u)
    H.append(f'<h4><span class="ext">[外]</span> 来源{j}：<a href="{eu}">{eu}</a></h4>')
H.append("<h2>测量约定与来源说明</h2><ul>")
H.append("<li>v2 只改判据与定义，不新增未核实外部数字；统计值为本轮独立复算。</li>")
H.append("<li>贝叶斯 ICC 为 beta-binomial 网格后验，非 MCMC；对网格分辨率不敏感。</li>")
H.append("<li>READY_AFTER_REVISION 表示可再投 Stage 1，不等于已获 IPA。</li></ul></body></html>")
open(OUT + ".html", "w", encoding="utf-8").write("".join(H))
print("v2 JSON:", len(SLUGS), "URLs:", len(urls))
print("MD:", os.path.getsize(OUT + ".md"), "HTML:", os.path.getsize(OUT + ".html"))