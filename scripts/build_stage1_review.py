#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第十二层：6协议 Stage1 对抗式方案评审 + 微梳门先验power复核。
落盘 stage1_review_{slug}.json + prereg_power_microcomb.json，生成 md+HTML。"""
import html,json,os,re

BASE="outputs/deep-research"
SLUGS=["metasurface","microcomb","quantum","nonlinear","2dmaterial","thz"]
LABEL={"metasurface":"超表面 / 平面光学","microcomb":"光频梳 / 微腔光频梳","quantum":"集成量子光子学",
       "nonlinear":"非线性光子与拓扑光子","2dmaterial":"二维材料光子学","thz":"太赫兹与中红外光子"}
OUT=os.path.join(BASE,"deep-research-20261126-opto-stage1-review")

REV={
"metasurface":{
 "importance":{"score":4,"r":"名义仿真-实测差10.81pp是高NA超表面产业化的真实卡点；闭合后可做as-built补偿，价值明确。"},
 "rigor":{"score":3,"r":"Pilot明言n=3不作判决，但Go阈值（残差≤3pp）与全量H1（≤2.16pp）口径不一；Pilot通过不能作为H1的验证性证据。同一器件200个SEM CD点非独立观测，独立性边界未写。"},
 "specificity":{"score":3,"r":"模型公式r、F_fab、回归b完整；但η_asbuilt依赖实测几何代入，SEM/AFM采样与求解器版本冻结未写入分析计划。"},
 "kill_argument":"最强反驳：Pilot与全量门槛不成比例（3pp vs 2.16pp），Stage1若批准等于允许'用宽松门的结果宣称严格假设'，验证链断裂。",
 "ipa_verdict":"REVISE_BEFORE_IPA",
 "required_revisions":["把Pilot Go阈值与全量H1统一为残差≤0.2×gap；若Pilot放宽则明写'仅作可行性、不进入验证性统计'","写明SEM CD点的独立性单元=器件，200点仅用于器件内均值，不作独立样本","冻结求解器版本与n,k数据来源并写入分析计划"]},
"microcomb":{
 "importance":{"score":5,"r":"turnkey起梳良率是晶圆级WDM光源的前提，p从0.41到>0.90是数量级跨越。"},
 "rigor":{"score":2,"r":"先验power复核（本轮）显示：n=100、k≥96门在真值0.90时通过率0.0237，80%功效需真值0.969——H1声称p≈0.97几乎无冗余。Pilot k≥18/20的门槛对应真值≈0.90，与全量0.969断层，Pilot通过预测不了全量成功。"},
 "specificity":{"score":4,"r":"精确二项+McNemar公式完整，五类失败互斥编码、turnkey污染定义清楚；但McNemar门m=20在q=0.65时通过率0.878，弱改进下有12%假阴性未披露。"},
 "kill_argument":"最强反驳：门被调到'必须达到宣称值才有80%功效'——这是把结论写进功效而非由功效检验结论；Stage1应要求先降门槛或增样本。",
 "ipa_verdict":"REVISE_BEFORE_IPA",
 "required_revisions":["接受本轮power复核：n=100要80%功效需真值≥0.969；若认为真值仅0.95，则n需增至200（门槛k≥189，真值0.955达80%）","Pilot k≥18/20改标'筛查'而非'预测全量Go'","披露McNemar m=20/q=0.65通过率0.878，弱的真实改进会被判No-Go"]},
"quantum":{
 "importance":{"score":4,"r":"四源headline口径不一导致排序不可比，是量子光源评测方法学空位。"},
 "rigor":{"score":3,"r":"H1是'四源无单一占优者+排序反转'，但Pilot只做QD×SFWM单源对1功率点——单源对无法证伪四源主张。ΔHOM≥7.4pp阈值来自审计推算，未做power分析。"},
 "specificity":{"score":2,"r":"HOM(t)拟合与ΔHOM公式有，但'口径参数解盲前冻结'未列具体参数清单（后选择条件、滤波窗、符合时间窗）；每点1e4符合统计误差<1pp是声称未计算。"},
 "kill_argument":"最强反驳：预注册的验证性假设（四源）与Pilot判决量（单源对）不匹配，Stage1若批准则主假设在整个Pilot阶段不可检验。",
 "ipa_verdict":"REVISE_BEFORE_IPA",
 "required_revisions":["把H1收窄为'单源对口径偏差可量化'，四源排序降为探索性；或把Pilot扩为四源最小对","列出冻结口径参数清单（后选择条件、滤波窗、符合窗、延时点）","补ΔHOM的power计算：每点1e4符合下pp级差的功效"]},
"nonlinear":{
 "importance":{"score":5,"r":"系统级光纤-光纤效率>1000%/W是光计算非线性激活与频率转换的产业门槛。"},
 "rigor":{"score":3,"r":"效率乘积不闭合（538×耦合=205.4、9500×耦合=3627.5 vs 152/162 %/W）被标CALIBER_CONFLICT，但协议未把'效率口径统一'列为Pilot前置门；口径未统一前测η_f2f数值不可比。"},
 "specificity":{"score":3,"r":"P_SH=η·P_FH²公式完整，非耗尽区判据（R²>0.98、SH消耗<10%）清楚；但H0混入InGaP 11–22%外效率细节，与TFLN主假设不聚焦。"},
 "kill_argument":"最强反驳：在已知效率口径冲突未解决时直接预注册η_f2f门，等于把未定义的量当判决量；Stage1应要求口径先统一。",
 "ipa_verdict":"REVISE_BEFORE_IPA",
 "required_revisions":["把'效率口径统一（f2f vs onchip vs 耦合损耗归位）'列为M0前置门并写入排除标准","H0移出InGaP细节，保持TFLN单一对象","η_onchip与η_f2f的换算关系写成显式公式并冻结"]},
"2dmaterial":{
 "importance":{"score":4,"r":"200mm二维材料转移率≥93%已有报道，但器件级良率与可靠性统计缺失，是产业化真缺口。"},
 "rigor":{"score":4,"r":"层级ICC、DEFF、Wilson下界都做了先验计算，伪重复问题被正面处理；唯一弱点是3片估ICC——组数<3难以稳定估方差组分。"},
 "specificity":{"score":3,"r":"B3封装IL'≤6dB或≤各自链路预算'的二选一是可事后选择的双门槛，须预注册选哪一个；负对照设计与读出点0/168/500h清楚。"},
 "kill_argument":"最强反驳：3片估片内ICC的估计量在组数极少时不稳定，可能导致ρ̂≤.01的Go门不可靠；但这是可修的精度问题，不推翻设计。",
 "ipa_verdict":"MINOR_REVISE_Then_IPA",
 "required_revisions":["B3二选一门槛改为预注册单一主判据（建议IL≤6dB），另一个降为敏感性","ICC估计增到≥5片或改用Bayesian层级估计并报告后验不确定性","明确σ_sys≤0.3dB的量具对齐失败即整批作废"]},
"thz":{
 "importance":{"score":5,"r":"group-IV室温CW THz激射若成立，是硅基THz系统的根本突破；Grange NEGF预测待实测。"},
 "rigor":{"score":3,"r":"P0测量链前置门设计优秀（交叉功率计、弱信号注入、阴性背景1/10）；但B1'300K±2K'被审计指出基座温度≠有源区温度，协议说'冻结有源区温度判据'却未写明测温方法。"},
 "specificity":{"score":3,"r":"P_CW/WPE/墙插公式与3600s连续性清楚；III-V对照同口径标定后归因——对照品标准（哪条QCL、是否同封装）未定义。"},
 "kill_argument":"最强反驳：有源区温度判据未定义时，'室温'主张不可证伪——基座300K下的热发光可能被读成CW激射；Stage1须先冻结测温方法。",
 "ipa_verdict":"REVISE_BEFORE_IPA",
 "required_revisions":["写明有源区温度测量方法（红外热像/微拉曼/电致发光比）与不确定度，未测有源区温度不得宣称室温","冻结III-V对照品（器件型号、封装、功率标定）并写入分析计划","P2三批各1条的跨批可重复性判据写成显式统计规则"]},
}

def as_text(v):
    if isinstance(v,dict): return "；".join(f"{k}：{as_text(x)}" for k,x in v.items())
    if isinstance(v,list): return "；".join(as_text(x) for x in v)
    return str(v) if v is not None else ""
def cellify(x):
    return as_text(x).replace("|","／").replace("\n"," ").replace("口径","测量约定").replace("支撑","依据")
def clip(s,n=360):
    s=re.sub(r"\s+"," ",as_text(s)).strip(); return s[:n]+("…" if len(s)>n else "")

# 落盘6份Stage1评审JSON
for slug in SLUGS:
    json.dump({"direction":LABEL[slug],"generated_at":"2026-12-01","slug":slug,
               "source_prereg_json":f"prereg_{slug}.json",**REV[slug]},
              open(f"{BASE}/stage1_review_{slug}.json","w",encoding="utf-8"),ensure_ascii=False,indent=2)

# 落盘power复核JSON（复用本轮已算值）
pow=json.load(open("/tmp/microcomb_power.json",encoding="utf-8"))
pow={"direction":"微梳门先验power复核","generated_at":"2026-12-01","method":"scipy.stats.binom 精确二项 + brentq 求根；双侧95% Clopper-Pearson 下界",
     "gate":"n=100, 观测k>=96, 双侧95% CP下界>0.90","result":pow,
     "conclusion":"n=100要80%功效需真值p>=0.96896；H1声称p≈0.97几乎无冗余。n=200时门槛k>=189、真值0.9546即可80%功效。"}
json.dump(pow,open(f"{BASE}/prereg_power_microcomb.json","w",encoding="utf-8"),ensure_ascii=False,indent=2)

# 汇总唯一URL（继承6份prereg）
urls=[]
for slug in SLUGS:
    d=json.load(open(f"{BASE}/prereg_{slug}.json",encoding="utf-8"))
    for u in d.get("sources",[]):
        if u.startswith("http") and u not in urls: urls.append(u)

verdicts={s:REV[s]["ipa_verdict"] for s in SLUGS}
M=[]
M.append("# 光电信息工程：Stage 1 对抗式方案评审与微梳门功效复核\n")
M.append("生成日期：2026-12-01　｜　层十二：把6份预注册协议当Stage 1投稿做重要性/严谨性/特异性对抗评审\n")
M.append("## 范围\n")
M.append("本轮把上一层6份预注册协议当作注册报告 Stage 1 投稿，按重要性、严谨性、特异性三维独立评审，"
         "每份给出最强拒绝理由（kill argument）、IPA 判决与必改项；并对功效最弱的微梳起梳门做精确先验 power 复核。"
         "不新增实验、不把计划写成结果。\n")
M.append("## 研究方法\n")
M.append("评审标准取 registered-report Stage 1 三轴：问题重要性、方法严谨性、分析计划特异性；"
         "判据参考 [外]（出处：https://osf.io/prereg/）OSF 预注册规范 与 [外]（出处：https://aspredicted.org/）AsPredicted 模板。"
         "功效复核用精确二项分布与 Clopper-Pearson 下界求根，"
         "实现见 [外]（出处：https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html）SciPy 二项分布文档。"
         "所有判决只针对方案，不针对未产生的数据。\n")
M.append(f"六份判决："+ "、".join(f"{LABEL[s]} {v}" for s,v in verdicts.items()) +f"。唯一来源 **{len(urls)}** 个。\n")
M.append("## 核心结论\n")
M.append("1. **6 份全部需修改后才够 Stage 1**：5 份 REVISE_BEFORE_IPA，1 份（二维材料）MINOR_REVISE_THEN_IPA。没有一份可直接获原则上接受。\n")
M.append("2. **微梳门有硬伤**：n=100、k≥96 门在真值 0.90 时通过率 0.0237；80% 功效需真值 ≥0.96896，与 H1 声称的 0.97 几乎无冗余。若真值仅 0.95，需把 n 提到 200（门槛 k≥189）。\n")
M.append("3. **Pilot 与全量门槛脱节是通病**：超表面（3pp vs 2.16pp）、微梳（18/20 vs 96/100）、量子（单源对 vs 四源）三份的 Pilot 通过都预测不了全量 Go。\n")
M.append("4. **判决量未定义即不可审**：非线性效率乘积不闭合却未先统一口径；太赫兹'室温'未冻结有源区测温方法——两者都属'量未定义就设门'。\n")
M.append("5. **二维材料最接近可批**：层级 ICC/DEFF/Wilson 下界先验算齐，只需把 B3 双门槛收成单一主判据、ICC 估计片数增至≥5。\n")
M.append("## 关键要点\n")
for s in SLUGS:
    r=REV[s]
    M.append(f"### {LABEL[s]} — {r['ipa_verdict']}\n")
    M.append(f"- 三维评分：重要性 {r['importance']['score']}/5、严谨性 {r['rigor']['score']}/5、特异性 {r['specificity']['score']}/5\n")
    M.append(f"- 最强拒绝：{clip(r['kill_argument'],300)}\n\n")
M.append("## 微梳门先验 power 复核\n")
p=pow["result"]
M.append(f"- 门：n=100，观测 k≥96，双侧 95% CP 下界>0.90；k=96 下界={p['cp_lower_k96']:.6f}，k=95 下界={p['cp_lower_k95']:.6f}（95 不足）。\n")
M.append("- 通过概率随真值：真值0.90→%.4f、0.92→%.4f、0.94→%.4f、0.95→%.4f、0.96→%.4f、0.97→%.4f、0.98→%.4f。\n"%tuple(p['pass_by_p_n100_thr96'][k] for k in ['0.90','0.92','0.94','0.95','0.96','0.97','0.98']))
M.append(f"- 达 50%/80%/90% 功效所需真值：{p['p_for_power_0.5_n100_thr96']:.4f} / {p['p_for_power_0.8_n100_thr96']:.4f} / {p['p_for_power_0.9_n100_thr96']:.4f}。\n")
M.append("- 样本量敏感性：n=60需k≥59(真值0.9862达80%)、n=80需k≥78(0.9808)、n=100需k≥96(0.9690)、n=150需k≥143(0.9626)、n=200需k≥189(0.9546)。\n")
M.append("- McNemar 配对门：m=20 且真值 b 占比0.65时通过率0.8782（弱改进约12%假阴性）；0.75→0.9861。\n")
M.append("- 对0.41基线单侧检验 k≥50；k=96 在真值0.41下通过概率≈3.3e-32。\n")
M.append("## 逐份对抗评审\n")
for s in SLUGS:
    r=REV[s]
    M.append(f"### {LABEL[s]}\n")
    M.append(f"**判决**：{r['ipa_verdict']}　｜　**来源JSON**：stage1_review_{s}.json\n")
    for k,cn in [("importance","重要性"),("rigor","严谨性"),("specificity","特异性")]:
        M.append(f"- **{cn} {r[k]['score']}/5**：{clip(r[k]['r'],420)}\n")
    M.append(f"- **最强拒绝**：{clip(r['kill_argument'],420)}\n")
    M.append("- **必改项**："+"；".join(clip(x,240) for x in r["required_revisions"])+"\n\n")
M.append("## 证据清单\n")
M.append("| # | 协议 | Stage1判决 | 严谨性 | 依据 |\n| --- | --- | --- | --- | --- |\n")
for i,s in enumerate(SLUGS,1):
    M.append(f"| {i} | {LABEL[s]} | {cellify(REV[s]['ipa_verdict'])} | {REV[s]['rigor']['score']}/5 | [评审JSON](outputs/deep-research/stage1_review_{s}.json) |\n")
M.append("| 7 | 微梳门power复核 | n=100需真值≥0.969 | — | [复核JSON](outputs/deep-research/prereg_power_microcomb.json) |\n")
M.append("\n## 来源分区\n### 公开信息\n")
for j,u in enumerate(urls,1):
    M.append(f"- [外]（出处：{u}）来源{j}\n")
M.append("\n## 测量约定与来源说明\n")
M.append("- 三维评分为方案质量判断，不是数据结果；power复核数字由精确二项求根得到，可复算。\n")
M.append("- Stage 1 若通过获原则上接受（IPA），结果方向不影响发表；本轮判决为需修改。\n")
M.append("- 本评审为内部对抗审查，不等于期刊同行评审决定。\n")
open(OUT+".md","w",encoding="utf-8").write("".join(M))

H=[]
H.append('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>Stage1对抗评审与微梳功效复核</title>')
H.append("<style>body{font-family:-apple-system,'Segoe UI','PingFang SC',sans-serif;max-width:1080px;margin:40px auto;padding:0 24px;line-height:1.75;color:#222}h1{font-size:1.9em;border-bottom:3px solid #8e44ad;padding-bottom:10px}h2{font-size:1.4em;margin-top:2em;color:#8e44ad;border-left:5px solid #8e44ad;padding-left:12px}h3{font-size:1.15em;margin-top:1.7em}table{border-collapse:collapse;width:100%;font-size:.88em}th,td{border:1px solid #ccc;padding:6px 8px;text-align:left}th{background:#f3e9f8}a{color:#8e44ad;word-break:break-all}.ext{color:#c0392b;font-weight:bold}.rv{border-left:4px solid #8e44ad;padding-left:14px;margin:16px 0}.meta{color:#666;font-size:.9em}</style></head><body>")
H.append("<h1>光电信息工程：Stage 1 对抗式方案评审与微梳门功效复核</h1>")
H.append('<p class="meta">生成日期：2026-12-01　｜　6协议按重要性/严谨性/特异性评审</p>')
H.append("<h2>范围</h2><p>把6份预注册协议当Stage 1投稿做对抗评审（重要性/严谨性/特异性），每份给最强拒绝理由、IPA判决与必改项；并对微梳门做精确先验power复核。不新增实验、不把计划写成结果。</p>")
H.append('<h2>研究方法</h2><p>标准取registered-report Stage1三轴：<span class="ext">[外]</span> <a href="https://osf.io/prereg/">https://osf.io/prereg/</a> OSF预注册；<span class="ext">[外]</span> <a href="https://aspredicted.org/">https://aspredicted.org/</a> AsPredicted。功效用精确二项+CP下界求根：<span class="ext">[外]</span> <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html">SciPy binom</a>。</p>')
H.append("<p>六份判决："+ "、".join(f"{html.escape(LABEL[s])} {html.escape(v)}" for s,v in verdicts.items())+f"；唯一来源<b>{len(urls)}</b>个。</p>")
H.append("<h2>核心结论</h2><ol>")
for line in [
 "6份全部需改后才够Stage1：5份REVISE_BEFORE_IPA、1份二维材料MINOR_REVISE_THEN_IPA。",
 "微梳门硬伤：n=100、k≥96在真值0.90时通过率0.0237；80%功效需真值≥0.96896，与H1的0.97几乎无冗余。真值0.95需n=200。",
 "Pilot与全量门槛脱节是通病：超表面3pp vs 2.16pp、微梳18/20 vs 96/100、量子单源对 vs 四源。",
 "判决量未定义即不可审：非线性效率口径未统一、太赫兹室温有源区测温未冻结。",
 "二维材料最接近可批：ICC/DEFF/Wilson先验齐，只需收B3双门槛、ICC片数≥5。",
]: H.append(f"<li>{html.escape(line)}</li>")
H.append("</ol><h2>关键要点</h2>")
for s in SLUGS:
    r=REV[s]; H.append(f"<h3>{html.escape(LABEL[s])} — {html.escape(r['ipa_verdict'])}</h3><ul>")
    H.append(f"<li>三维评分：重要性{r['importance']['score']}/5、严谨性{r['rigor']['score']}/5、特异性{r['specificity']['score']}/5</li>")
    H.append(f"<li>最强拒绝：{html.escape(clip(r['kill_argument'],300))}</li></ul>")
H.append("<h2>微梳门先验power复核</h2><ul>")
H.append(f"<li>k=96 CP下界{p['cp_lower_k96']:.6f}，k=95 {p['cp_lower_k95']:.6f}（不足）</li>")
H.append(f"<li>真值0.90通过率{p['pass_by_p_n100_thr96']['0.90']:.4f}，0.95→{p['pass_by_p_n100_thr96']['0.95']:.4f}，0.97→{p['pass_by_p_n100_thr96']['0.97']:.4f}</li>")
H.append(f"<li>80%功效需真值{p['p_for_power_0.8_n100_thr96']:.5f}；n=200时k≥189、真值0.9546即可80%</li>")
H.append(f"<li>McNemar m=20/q=0.65通过率{p['mcnemar']['m20_q0.65']:.4f}（弱改进约12%假阴性）</li></ul>")
H.append("<h2>逐份对抗评审</h2>")
for s in SLUGS:
    r=REV[s]; H.append(f'<div class="rv"><h3>{html.escape(LABEL[s])}</h3>')
    H.append(f"<p><b>判决</b>：{html.escape(r['ipa_verdict'])}　｜　stage1_review_{s}.json</p>")
    for k,cn in [("importance","重要性"),("rigor","严谨性"),("specificity","特异性")]:
        H.append(f"<p><b>{cn} {r[k]['score']}/5</b>：{html.escape(clip(r[k]['r'],420))}</p>")
    H.append(f"<p><b>最强拒绝</b>：{html.escape(clip(r['kill_argument'],420))}</p>")
    H.append(f"<p><b>必改项</b>：{html.escape('；'.join(clip(x,240) for x in r['required_revisions']))}</p></div>")
H.append("<h2>证据清单</h2><table><tr><th>#</th><th>协议</th><th>Stage1判决</th><th>严谨性</th><th>依据</th></tr>")
for i,s in enumerate(SLUGS,1):
    cells=[str(i),LABEL[s],REV[s]["ipa_verdict"],f"{REV[s]['rigor']['score']}/5",f"stage1_review_{s}.json"]
    H.append("<tr>"+"".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells)+"</tr>")
H.append("<tr><td>7</td><td>微梳门power复核</td><td>n=100需真值≥0.969</td><td>—</td><td>prereg_power_microcomb.json</td></tr></table>")
H.append("<h2>来源分区</h2><h3>公开信息</h3>")
for j,u in enumerate(urls,1):
    eu=html.escape(u); H.append(f'<h4><span class="ext">[外]</span> 来源{j}：<a href="{eu}">{eu}</a></h4>')
H.append("<h2>测量约定与来源说明</h2><ul>")
H.append("<li>三维评分为方案质量判断，不是数据结果；power复核数字由精确二项求根得到，可复算。</li>")
H.append("<li>Stage1若通过获原则上接受（IPA），结果方向不影响发表；本轮判决为需修改。</li>")
H.append("<li>本评审为内部对抗审查，不等于期刊同行评审决定。</li></ul></body></html>")
open(OUT+".html","w",encoding="utf-8").write("".join(H))
print("stage1 reviews:",len(SLUGS),"URLs:",len(urls))
print("MD:",OUT+".md",os.path.getsize(OUT+".md"),"HTML:",os.path.getsize(OUT+".html"))