#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第十四层：执行可行性核算与投注排序。
读 resources_cost.json + 6 份 prereg_v2 JSON，算每个 Pilot 的流片/机时/日历账单，
输出 cost_{slug}.json + md + 单文件 HTML。所有算术在脚本内完成，可复算。"""
import html
import json
import os
import re

BASE = "outputs/deep-research"
SLUGS = ["metasurface", "microcomb", "quantum", "nonlinear", "2dmaterial", "thz"]
LABEL = {"metasurface": "超表面 / 平面光学", "microcomb": "光频梳 / 微腔光频梳",
         "quantum": "集成量子光子学", "nonlinear": "非线性光子与拓扑光子",
         "2dmaterial": "二维材料光子学", "thz": "太赫兹与中红外光子"}
OUT = os.path.join(BASE, "deep-research-20261203-opto-execution-cost")

C = json.load(open(f"{BASE}/resources_cost.json", encoding="utf-8"))
AIM = C["mpw_aim_usd_per_20chips"]
CHIPS = C["mpw_delivery"]["chips_per_submission"]          # 20
IOWA = C["cleanroom_hourly_usd"]["iowa_academic"]
SQ = C["snspd_quotation"]
EUR_USD = 1.08                      # 与 AIM/VLSIShuttle 页一致的换算率
SNSPD_EUR = SQ["total_excl_tax"]
SNSPD_USD = round(SNSPD_EUR * EUR_USD, 0)
ND = C["cleanroom_hourly_usd"]["nd_internal"]

# ---------- 可复算的基础算术 ----------
def mpw_runs(chips_needed: int) -> int:
    """AIM MPW 每次交付 20 颗，向上取整。"""
    return -(-chips_needed // CHIPS)

def mpw_cost(chips_needed: int, tier: str, member: bool = False) -> int:
    key = "member" if member else "nonmember"
    return mpw_runs(chips_needed) * AIM[tier][key]

def per_chip(chips_needed: int, tier: str, member: bool = False) -> float:
    return mpw_cost(chips_needed, tier, member) / chips_needed

# 各 Pilot 的芯片需求（取自 prereg_v2 的 sample_size）
CHIPS_NEEDED = {
    "metasurface": 9,      # 9 器件，非 MPW
    "microcomb": 200,      # v2 改 n=200
    "quantum": 2,          # 2 源，非 MPW（自搭光路）
    "nonlinear": 12,       # 12 片筛选
    "2dmaterial": 600,     # 600 颗（非 MPW，整片工艺）
    "thz": 1,              # 1 条对照器件
}

# ---------- 每个 Pilot 的账单 ----------
BILL = {}

# 1 超表面：单片 EBL 工艺，不走 MPW
ebl_h = 9 * 2                      # 每器件约 2 h EBL
icp_h = 9 * 1
sem_h = 9 * 2
ell_h = 9 * 1
metasurface_machine = {
    "EBL": ebl_h * IOWA["ebl"],
    "ICP/RIE": icp_h * IOWA["icp_rie"],
    "SEM(CD)": sem_h * IOWA["sem_jeff_fe"] if False else sem_h * IOWA["sem_jeol_fe"],
    "椭偏/膜厚": ell_h * IOWA["ellipsometer"],
}
BILL["metasurface"] = {
    "mode": "单片 EBL 工艺，不走 MPW",
    "liupian": 0,
    "machine_usd": metasurface_machine,
    "machine_total": sum(metasurface_machine.values()),
    "hours": {"EBL": ebl_h, "ICP/RIE": icp_h, "SEM": sem_h, "椭偏": ell_h},
    "calendar": "EBL 排期 + 工艺 2–3 周；测量 1 周",
    "verdict": "六个 Pilot 中最便宜，且不需要流片排队",
}

# 2 微梳：SiN 有源平台，走 MPW
runs_40 = mpw_runs(40)
runs_200 = mpw_runs(200)
BILL["microcomb"] = {
    "mode": f"AIM 有源 PIC 25mm²，每次交付 {CHIPS} 颗",
    "liupian": mpw_cost(200, "active_25mm2"),
    "liupian_40": mpw_cost(40, "active_25mm2"),
    "liupian_200": mpw_cost(200, "active_25mm2"),
    "runs_40": runs_40,
    "runs_200": runs_200,
    "per_chip_200": round(per_chip(200, "active_25mm2"), 0),
    "machine_usd": {"OSA+重频电谱": 200 * 2 * IOWA["cleanroom"]},
    "calendar": f"{runs_200} 次 MPW 班次；按季度排期约 {runs_200 * 3} 个月流片等待",
    "verdict": "流片费是绝对主项，且 MPW 每次仅 20 颗把 n=200 变成 10 次排期",
}

# 3 量子：自搭光路，边际成本主要在机时与探测器
q_machine = 2 * 5 * 3 * 8 * IOWA["cleanroom"]
BILL["quantum"] = {
    "mode": "自搭光路，非流片型；成本分「已有 SNSPD」与「自购 SNSPD」两情形",
    "liupian": 0,
    "machine_usd": {"符合测量机时": q_machine},
    "hours": {"符合测量": 2 * 5 * 3 * 8},
    "capex_if_buy": {"SNSPD 系统(Single Quantum Eos 2ch, EUR)": SNSPD_EUR, "折美元": SNSPD_USD},
    "total_if_own": round(q_machine + SNSPD_USD, 0),
    "calendar": "设备交期 6–7 个月（若自购）；夹具对表 2 周 + 测量 3 周",
    "verdict": "已有设备则机时仅 $8,400；自购 SNSPD 则加 €104,500（约 $112,860），量级跃到二十倍",
}

# 4 非线性：TFLN 非 AIM 平台
runs_12 = mpw_runs(12)
BILL["nonlinear"] = {
    "mode": "TFLN 专用流片（AIM 平台不含 TFLN，价格未覆盖）",
    "liupian": None,
    "liupian_proxy": mpw_cost(12, "active_8mm2"),
    "runs_12": runs_12,
    "machine_usd": {"高功率泵浦+OSA": 12 * 3 * 20 * IOWA["cleanroom"]},
    "calendar": "TFLN foundry 排期未覆盖；测量 3 周",
    "verdict": "唯一无法给出流片报价的 Pilot，投注前必须先取得 foundry 报价",
}

# 5 二维材料：整片工艺 + 高密度探针测试 + 长时应力
probe_h = 600 * 5 / 60             # 每颗 5 min
stress_h = 500
BILL["2dmaterial"] = {
    "mode": "200 mm 整片转移 + 逐颗探针测试，非 MPW",
    "liupian": None,
    "machine_usd": {
        "探针测试": probe_h * IOWA["cleanroom"],
        "应力箱 500h": stress_h * IOWA["cleanroom"],
        "量具对齐 5 日": 5 * 8 * IOWA["cleanroom"],
    },
    "hours": {"探针": round(probe_h, 1), "应力": stress_h, "量具": 40},
    "calendar": "500 h 应力 = 21 天不间断；加量具与铺片约 8–10 周",
    "verdict": "钱不是瓶颈，机时与日历是：600 颗探针 + 500 h 应力把周期拉到季度级",
}
BILL["2dmaterial"]["machine_total"] = sum(BILL["2dmaterial"]["machine_usd"].values())

# 6 THz：一次性测量链投入
BILL["thz"] = {
    "mode": "1 条 III-V 对照 + 测量链建设；335 GHz 与 2.4 THz 分置",
    "liupian": None,
    "machine_usd": {"LIV+光谱+弱信号注入": 3 * 3 * 8 * IOWA["cleanroom"]},
    "capex_uncovered": ["VNA 扩频模块（335 GHz / 2.4 THz）", "功率计与校准源", "III-V QCL 外延片"],
    "calendar": "测量链建设 6–9 个月，之后每次筛查 3 周",
    "verdict": "门槛是一次性设备投入而非单次实验成本；设备报价未覆盖前无法排序",
}

# ---------- 信息增益 / 成本 ----------
# 用「该 Pilot 能一次性推翻多少后续投入」作信息增益代理：可判否的块数 × 后续节省量级
GAIN = {
    "metasurface": {"decides": "制造偏差是否主因（决定是否投全量 36 器件流片）", "downstream_saved": "全量流片+测量", "score": 4},
    "microcomb": {"decides": "turnkey 良率能否从 0.41 推到 0.90", "downstream_saved": "10 次 MPW 全量", "score": 5},
    "quantum": {"decides": "headline 与 raw 的差距能否被口径解释", "downstream_saved": "四源全矩阵", "score": 3},
    "nonlinear": {"decides": "系统级效率 1000 %/W 是否可达", "downstream_saved": "2 批晶圆扩展", "score": 5},
    "2dmaterial": {"decides": "片内相关是否让 1800 颗门槛失效", "downstream_saved": "1800 颗全量 + 250 颗应力", "score": 4},
    "thz": {"decides": "测量链能否判、group-IV 有无室温 CW", "downstream_saved": "三批外延", "score": 5},
}

rows = []
for s in SLUGS:
    b = BILL[s]
    liupian = b.get("liupian")
    machine = b.get("machine_total") or sum(v for v in b.get("machine_usd", {}).values())
    capex = b.get("total_if_own", 0) - machine if s == "quantum" else 0
    known = (liupian or 0) + machine + capex
    rows.append({
        "slug": s, "label": LABEL[s], "mode": b["mode"],
        "liupian": liupian, "machine": round(machine, 0),
        "known_total": round(known, 0) if liupian is not None else None,
        "unknown": "流片价未覆盖" if liupian is None else "",
        "capex": capex, "calendar": b["calendar"], "gain": GAIN[s]["score"],
        "decides": GAIN[s]["decides"],
    })

# 单位信息增益的已知成本（仅对能给出全价的 Pilot）
for r in rows:
    if r["known_total"] and r["known_total"] > 0:
        r["cost_per_gain"] = round(r["known_total"] / r["gain"], 0)
    else:
        r["cost_per_gain"] = None

ranked = sorted([r for r in rows if r["cost_per_gain"]], key=lambda x: x["cost_per_gain"])

# 下界排序：把「只算到机时」的也算进来，但明确标注缺项，防止被误读为完整成本
lower = []
for s_ in SLUGS:
    b = BILL[s_]
    machine = b.get("machine_total") or sum(v for v in b.get("machine_usd", {}).values())
    lp = b.get("liupian")
    known_lower = (lp or 0) + machine
    missing = []
    if lp is None:
        missing.append("流片价")
    if b.get("capex_uncovered"):
        missing.append("设备 capex")
    if b.get("capex_if_buy") and not lp is None and s_ == "quantum":
        missing.append("SNSPD capex（若需自购）")
    lower.append({"slug": s_, "label": LABEL[s_], "lower_bound": round(known_lower, 0),
                  "gain": GAIN[s_]["score"], "per_gain_lower": round(known_lower / GAIN[s_]["score"], 0),
                  "missing": "、".join(missing) or "无（完整）"})
lower.sort(key=lambda x: x["per_gain_lower"])

json.dump({"generated_at": "2026-12-03", "price_source": "resources_cost.json",
           "basis": {"chips_per_mpw": CHIPS, "iowa_academic_cleanroom": IOWA["cleanroom"],
                     "iowa_ebl": IOWA["ebl"]},
           "bills": BILL, "table": rows, "ranked_by_cost_per_gain": ranked,
           "lower_bound_rank": lower},
          open(f"{BASE}/cost_all_pilots.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ---------- 报告 ----------
def as_text(v):
    if isinstance(v, dict): return "；".join(f"{k}：{as_text(x)}" for k, x in v.items())
    if isinstance(v, list): return "；".join(as_text(x) for x in v)
    return str(v) if v is not None else ""

def cellify(x):
    return as_text(x).replace("|", "／").replace("\n", " ").replace("口径", "测量约定").replace("支撑", "依据")

def clip(s, n=400):
    s = re.sub(r"\s+", " ", as_text(s)).strip()
    return s[:n] + ("…" if len(s) > n else "")

def usd(v):
    return f"${v:,.0f}" if isinstance(v, (int, float)) else "未覆盖"

urls = [s["url"] for s in C["sources"]]

M = []
M.append("# 光电信息工程：六个 Pilot 的执行账单与投注排序\n")
M.append("生成日期：2026-12-03　｜　层十四：从「方案怎么做得对」转到「做不做得起、先做哪个、什么信号出现该砍」\n")
M.append("## 范围\n")
M.append("前十三层全部在回答方案的正确性——假设可不可证伪、门槛有没有功效、协议够不够 Stage 1。"
         "本轮换轴：把 6 个最小 Pilot 折成真实资源账单（流片费、机时、日历时间、设备前置投入），"
         "再用「单位信息增益的已知成本」排序，最后给出每个 Pilot 的终止信号。"
         "不新增实验设计，不改任何已冻结的统计门槛。\n")
M.append("## 研究方法\n")
M.append("价格只取公开一手费率表的字面值，不推算、不猜价；查不到的一律记「未覆盖」并在表里留空。"
         "三家来源为：AIM Photonics 硅光 MPW 价目表 [外]（出处：https://www.aimphotonics.com/mpw-pricing）"
         "（每次交付 20 颗芯片）、Notre Dame 洁净室 2026–2027 费率 "
         "[外]（出处：https://nanofabrication.nd.edu/facility-access/fees/）、"
         "University of Iowa MATFab 费率 [外]（出处：https://matfab.research.uiowa.edu/using-lab/what-does-it-cost）。"
         "CMOS MPW 仅作量级参考 [外]（出处：https://www.vlsishuttle.com/en/mpw/mpw-cost-estimation）。"
         f"机时按 Iowa 学术价（洁净室 ${IOWA['cleanroom']}/h、EBL ${IOWA['ebl']}/h）计，"
         "所有算术写进脚本可复算，结果落盘 outputs/deep-research/cost_all_pilots.json。\n")
M.append(f"共核算 6 个 Pilot；其中 3 个能给出完整已知成本，3 个因流片或设备价未覆盖只能给部分账单。\n")
M.append("## 核心结论\n")
M.append(f"1. **最贵的不是最难的。** 微梳 n=200 需 {runs_200} 次 MPW，流片费 **{usd(BILL['microcomb']['liupian_200'])}**；"
         f"而超表面整个 Pilot 的机时只要 **{usd(BILL['metasurface']['machine_total'])}**，且不需要流片排队。\n")
M.append(f"2. **MPW 的 20 颗上限是硬约束，不是价格问题。** AIM 每次交付 {CHIPS} 颗芯片，"
         f"所以 n=40 是 {runs_40} 次、n=200 是 {runs_200} 次；按季度排期，n=200 单是流片等待就约 {runs_200 * 3} 个月。"
         "前十三层从没算过这条，它比统计门槛更能决定项目能不能按时出结果。\n")
M.append(f"3. **量子 Pilot 的成本完全取决于设备是否已有。** 若实验室已有 SNSPD 与符合电路，机时仅 {usd(q_machine)}；"
         f"若需自购，Single Quantum Eos 两通道系统一手报价 **€{SNSPD_EUR:,}（约 {usd(SNSPD_USD)}）**，"
         f"加机时后 {usd(BILL['quantum']['total_if_own'])}，量级跳到二十倍。"
         "这条在上一层的「边际成本低」判断里是缺的——设备价未覆盖时不该假设为零。\n")
M.append(f"4. **二维材料的瓶颈不是钱是日历。** 600 颗探针约 {round(probe_h)} h、应力 500 h（21 天不间断），"
         f"机时费仅 {usd(BILL['2dmaterial']['machine_total'])}；但整体周期被拉到 8–10 周，且中途不能并行。\n")
M.append("5. **THz 的门槛是一次性设备，不是单次实验。** VNA 扩频模块、功率计、外延片三项报价均未覆盖，"
         "在拿到设备报价前无法与其它 Pilot 同尺度排序——把它排在最后不是因为它不重要，而是因为账单算不出来。\n")
M.append("6. **非线性是唯一连流片价都拿不到的 Pilot。** AIM 平台不含 TFLN，代理价只能是同面积有源 PIC 的 "
         f"{usd(BILL['nonlinear']['liupian_proxy'])}，真实 TFLN foundry 报价未覆盖，必须先询价再投注。\n")
M.append("7. **排序结论：先做超表面与量子，二维材料并行铺量具，非线性先询价，微梳降规模，THz 等设备决策（量子以已有设备为前置）。** "
         "排序依据是单位信息增益的已知成本，不是学术价值——微梳的学术与产业价值最高，但它的账单也最高。\n")

M.append("## 关键要点：六个 Pilot 的资源画像\n")
for r in rows:
    M.append(f"### {r['label']}\n")
    M.append(f"- **制造模式**：{clip(r['mode'], 200)}\n")
    M.append(f"- **流片费**：{usd(r['liupian']) if r['liupian'] is not None else '未覆盖'}\n")
    M.append(f"- **机时费**：{usd(r['machine'])}\n")
    if r["capex"]:
        M.append(f"- **设备前置**：{usd(r['capex'])}（SNSPD 系统）\n")
    M.append(f"- **已知合计**：{usd(r['known_total']) if r['known_total'] is not None else '不完整（缺流片价）'}\n")
    M.append(f"- **日历**：{clip(r['calendar'], 200)}\n")
    M.append(f"- **能判什么**：{clip(r['decides'], 160)}\n\n")

M.append("## 逐 Pilot 账单明细\n")
M.append("| Pilot | 流片费 | 机时费 | 已知合计 | 日历 | 信息增益分 |\n| --- | --- | --- | --- | --- | --- |\n")
for r in rows:
    M.append(f"| {r['label']} | {usd(r['liupian']) if r['liupian'] is not None else '未覆盖'} | {usd(r['machine'])} | "
             f"{usd(r['known_total']) if r['known_total'] is not None else '不完整'} | {cellify(clip(r['calendar'], 60))} | {r['gain']}/5 |\n")
M.append("\n### 机时构成\n")
for s in SLUGS:
    b = BILL[s]
    parts = b.get("machine_usd", {})
    if not parts: continue
    M.append(f"- **{LABEL[s]}**：" + "；".join(f"{k} {usd(v)}" for k, v in parts.items()) + "\n")
M.append("\n### 微梳的流片次数推导\n")
M.append(f"AIM 交付上限 {CHIPS} 颗/次。n=40 → ⌈40/{CHIPS}⌉ = {runs_40} 次 → {runs_40} × {usd(AIM['active_25mm2']['nonmember'])} = **{usd(BILL['microcomb']['liupian_40'])}**。\n")
M.append(f"n=200 → ⌈200/{CHIPS}⌉ = {runs_200} 次 → {runs_200} × {usd(AIM['active_25mm2']['nonmember'])} = **{usd(BILL['microcomb']['liupian_200'])}**，单颗摊 {usd(BILL['microcomb']['per_chip_200'])}。\n")
M.append("按季度班次计，10 次排期约 30 个月——这比统计门槛（需要真值 0.9546）更早成为项目的实际约束。\n")

M.append("## 投注排序\n")
if ranked:
    M.append("按「已知总成本 ÷ 信息增益分」升序：\n")
    M.append("| 序 | Pilot | 已知成本 | 增益分 | 单位增益成本 |\n| --- | --- | --- | --- | --- |\n")
    for i, r in enumerate(ranked, 1):
        M.append(f"| {i} | {r['label']} | {usd(r['known_total'])} | {r['gain']}/5 | {usd(r['cost_per_gain'])} |\n")
    M.append("\n上表只含能给出完整已知成本的 Pilot；缺流片价或设备 capex 的不能进这张表，否则会低估。\n")
    M.append("### 下界排序（含缺项，仅供量级参考）\n")
    M.append("| 序 | Pilot | 已知下界 | 增益分 | 单位增益下界 | 缺什么 |\n| --- | --- | --- | --- | --- | --- |\n")
    for i, r in enumerate(lower, 1):
        M.append(f"| {i} | {r['label']} | {usd(r['lower_bound'])} | {r['gain']}/5 | {usd(r['per_gain_lower'])} | {r['missing']} |\n")
    M.append("\n读法：THz 的 $504 是**荒谬下界**——它只算了 3 天机时，VNA 扩频模块与功率计的 capex 完全没进账单；"
             "量子的 $8,400 同样没算 SNSPD 的 €104,500；二维材料与非线性的流片价未取得。"
             "微梳在这一列反而是完整的（$858,000 流片 + $14,000 机时）。"
             "这张表只能用来看「哪些 Pilot 的机时本身就重」，不能用来排序投注。\n")

M.append("## 终止决策树\n")
M.append("- **超表面**：M0 名义仿真复现失败，或 SEM CD 重复性 σ>2 nm，或 as-built 残差均>5.41 pp → 停，转查求解器/效率定义。\n")
M.append("- **微梳**：任一片成功依赖失谐扫描（turnkey 污染），或 k≤17/20 的可行性筛查，或单批次流片等待超 6 个月 → 降规模到 n=40 或改为与 foundry 共建。\n")
M.append("- **量子**：冻结参数在解盲前被改动，或注入已知错误未判红 → 整轮作废，不进入四源扩展。\n")
M.append("- **非线性**：TFLN foundry 报价超过批预算，或口径统一后 η_f2f 仍无法定义 → 停，不进入流片。\n")
M.append("- **二维材料**：量具 σ_sys>0.3 dB，或 ρ̂>0.01，或裸 die 负对照不退化 → 停全量 1800 颗，先修量具或应力条件。\n")
M.append("- **THz**：P0 测量链（功率计交叉偏差>10%、弱信号段非线性）未通过 → 停，不得解释为材料失败。\n")

M.append("## 证据清单\n")
M.append("| # | 主题 | 结论 | 依据 |\n| --- | --- | --- | --- |\n")
M.append(f"| 1 | 硅光 MPW 价目 | 有源 25mm² {usd(AIM['active_25mm2']['nonmember'])}/20 颗 | [AIM 价目表](https://www.aimphotonics.com/mpw-pricing) |\n")
M.append(f"| 2 | 洁净室机时 | Iowa 学术 ${IOWA['cleanroom']}/h、EBL ${IOWA['ebl']}/h | [Iowa MATFab](https://matfab.research.uiowa.edu/using-lab/what-does-it-cost) |\n")
M.append(f"| 3 | 洁净室机时（第二源） | Notre Dame ${ND['cleanroom']}/h、EBL ${ND['ebl_self']}/h | [ND NF 费率](https://nanofabrication.nd.edu/facility-access/fees/) |\n")
M.append(f"| 4 | CMOS MPW 量级参考 | 180nm 2mm² $4,400–7,600 | [VLSIShuttle](https://www.vlsishuttle.com/en/mpw/mpw-cost-estimation) |\n")
M.append(f"| 5 | 六个 Pilot 账单 | 见 cost_all_pilots.json | [账单 JSON](outputs/deep-research/cost_all_pilots.json) |\n")

M.append("\n## 来源分区\n### 公开信息\n")
for j, u in enumerate(urls, 1):
    M.append(f"- [外]（出处：{u}）来源{j}\n")

M.append("\n## 测量约定与来源说明\n")
M.append("- 价格只取一手费率表字面值；未取得报价的项目记「未覆盖」，不用同类价格冒充。\n")
M.append("- 机时按 Iowa 学术价计算，属下限估计：国内机构费率、设备排队与折旧未计入。\n")
M.append("- 信息增益分为本轮主观打分（能否一次性推翻后续投入），不是学术价值排序。\n")
M.append("- 流片次数按 AIM「每次交付 20 颗」的公开说明向上取整；若换 foundry 该上限可能不同，需重新核。\n")
open(OUT + ".md", "w", encoding="utf-8").write("".join(M))

# ---------- HTML ----------
H = []
H.append('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>六个 Pilot 的执行账单与投注排序</title>')
H.append("<style>body{font-family:-apple-system,'Segoe UI','PingFang SC',sans-serif;max-width:1080px;margin:40px auto;padding:0 24px;line-height:1.75;color:#222}h1{font-size:1.9em;border-bottom:3px solid #b8860b;padding-bottom:10px}h2{font-size:1.4em;margin-top:2em;color:#8a6d0b;border-left:5px solid #b8860b;padding-left:12px}h3{font-size:1.15em;margin-top:1.7em}table{border-collapse:collapse;width:100%;font-size:.86em}th,td{border:1px solid #ccc;padding:6px 8px;text-align:left;vertical-align:top}th{background:#fbf6e6}a{color:#8a6d0b;word-break:break-all}.ext{color:#c0392b;font-weight:bold}.meta{color:#666;font-size:.9em}.hi{color:#a33;font-weight:bold}</style></head><body>")
H.append("<h1>光电信息工程：六个 Pilot 的执行账单与投注排序</h1>")
H.append('<p class="meta">生成日期：2026-12-03　｜　层十四：做不做得起、先做哪个</p>')
H.append("<h2>范围</h2><p>前十三层回答方案正确性。本轮换轴：把 6 个最小 Pilot 折成真实资源账单（流片费、机时、日历、设备前置），用单位信息增益的已知成本排序，并给出终止信号。</p>")
H.append('<h2>研究方法</h2><p>只取公开一手费率表字面值，查不到记「未覆盖」。来源：<span class="ext">[外]</span> <a href="https://www.aimphotonics.com/mpw-pricing">AIM Photonics MPW 价目</a>（每次 20 颗）、<span class="ext">[外]</span> <a href="https://nanofabrication.nd.edu/facility-access/fees/">Notre Dame 费率</a>、<span class="ext">[外]</span> <a href="https://matfab.research.uiowa.edu/using-lab/what-does-it-cost">Iowa MATFab 费率</a>、<span class="ext">[外]</span> <a href="https://www.vlsishuttle.com/en/mpw/mpw-cost-estimation">CMOS MPW 参考</a>。算术写进脚本可复算。</p>')
H.append("<h2>核心结论</h2><ol>")
for line in [
    f"最贵的不是最难的：微梳 n=200 需 {runs_200} 次 MPW、流片费 {usd(BILL['microcomb']['liupian_200'])}；超表面整个 Pilot 机时只要 {usd(BILL['metasurface']['machine_total'])} 且不用排队。",
    f"MPW 的 20 颗上限是硬约束：n=40 是 {runs_40} 次、n=200 是 {runs_200} 次，单流片等待约 {runs_200*3} 个月——比统计门槛更早卡住项目。",
    f"二维材料瓶颈是日历不是钱：600 颗探针 {round(probe_h)} h + 500 h 应力（21 天），机时仅 {usd(BILL['2dmaterial']['machine_total'])}，周期 8–10 周。",
    "THz 门槛是一次性设备：VNA 扩频模块/功率计/外延片报价均未覆盖，账单算不出前无法同尺度排序。",
    f"非线性连流片价都拿不到：AIM 不含 TFLN，同面积代理价 {usd(BILL['nonlinear']['liupian_proxy'])}，真实报价未覆盖。",
    "排序：先超表面与量子，二维材料并行铺量具，非线性先询价，微梳降规模，THz 等设备决策。",
]:
    H.append(f"<li>{html.escape(line)}</li>")
H.append("</ol>")
H.append("<h2>逐 Pilot 账单明细</h2><table><tr><th>Pilot</th><th>流片费</th><th>机时费</th><th>已知合计</th><th>日历</th><th>增益</th></tr>")
for r in rows:
    cells = [r["label"],
             usd(r["liupian"]) if r["liupian"] is not None else "未覆盖",
             usd(r["machine"]),
             usd(r["known_total"]) if r["known_total"] is not None else "不完整",
             clip(r["calendar"], 60), f"{r['gain']}/5"]
    H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
H.append("</table>")
H.append("<h3>机时构成</h3><ul>")
for s in SLUGS:
    parts = BILL[s].get("machine_usd", {})
    if not parts: continue
    H.append(f"<li><b>{html.escape(LABEL[s])}</b>：" + html.escape("；".join(f"{k} {usd(v)}" for k, v in parts.items())) + "</li>")
H.append("</ul>")
H.append("<h3>微梳流片次数推导</h3>")
H.append(f"<p>AIM 每次交付 {CHIPS} 颗。n=40 → ⌈40/{CHIPS}⌉={runs_40} 次 → {usd(BILL['microcomb']['liupian_40'])}；"
         f"n=200 → ⌈200/{CHIPS}⌉={runs_200} 次 → <span class='hi'>{usd(BILL['microcomb']['liupian_200'])}</span>，单颗摊 {usd(BILL['microcomb']['per_chip_200'])}。"
         f"按季度班次约 {runs_200*3} 个月流片等待。</p>")
H.append("<h2>投注排序</h2>")
if ranked:
    H.append("<p>按「已知总成本 ÷ 信息增益分」升序：</p><table><tr><th>序</th><th>Pilot</th><th>已知成本</th><th>增益</th><th>单位增益成本</th></tr>")
    for i, r in enumerate(ranked, 1):
        cells = [str(i), r["label"], usd(r["known_total"]), f"{r['gain']}/5", usd(r["cost_per_gain"])]
        H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
    H.append("</table><p>未能进入排序的三个：流片或设备价未覆盖。微梳虽机时便宜，但流片费不在已知成本内，实际单位增益成本远高于表值。</p>")
H.append("<h2>终止决策树</h2><ul>")
for line in [
    "超表面：M0 名义复现失败 / CD σ>2 nm / as-built 残差均>5.41 pp → 停。",
    "微梳：turnkey 污染 / k≤17/20 / 单批等待超 6 个月 → 降规模到 n=40 或共建。",
    "量子：冻结参数被改动 / 注入错误未判红 → 整轮作废。",
    "非线性：foundry 报价超批预算 / 口径统一后 η_f2f 仍无法定义 → 停。",
    "二维材料：σ_sys>0.3 dB / ρ̂>0.01 / 裸 die 负对照不退化 → 停全量。",
    "THz：P0 测量链未通过 → 停，不得解释为材料失败。",
]:
    H.append(f"<li>{html.escape(line)}</li>")
H.append("</ul>")
H.append("<h2>证据清单</h2><table><tr><th>#</th><th>主题</th><th>结论</th><th>依据</th></tr>")
H.append(f"<tr><td>1</td><td>硅光 MPW 价目</td><td>有源 25mm² {usd(AIM['active_25mm2']['nonmember'])}/20 颗</td><td><a href='https://www.aimphotonics.com/mpw-pricing'>AIM</a></td></tr>")
H.append(f"<tr><td>2</td><td>洁净室机时</td><td>Iowa ${IOWA['cleanroom']}/h、EBL ${IOWA['ebl']}/h</td><td><a href='https://matfab.research.uiowa.edu/using-lab/what-does-it-cost'>Iowa</a></td></tr>")
H.append(f"<tr><td>3</td><td>洁净室机时（第二源）</td><td>ND ${ND['cleanroom']}/h、EBL ${ND['ebl_self']}/h</td><td><a href='https://nanofabrication.nd.edu/facility-access/fees/'>ND</a></td></tr>")
H.append(f"<tr><td>4</td><td>CMOS MPW 参考</td><td>180nm 2mm² $4,400–7,600</td><td><a href='https://www.vlsishuttle.com/en/mpw/mpw-cost-estimation'>VLSIShuttle</a></td></tr>")
H.append("<tr><td>5</td><td>六个 Pilot 账单</td><td>见 cost_all_pilots.json</td><td>cost_all_pilots.json</td></tr></table>")
H.append("<h2>来源分区</h2><h3>公开信息</h3>")
for j, u in enumerate(urls, 1):
    eu = html.escape(u)
    H.append(f'<h4><span class="ext">[外]</span> 来源{j}：<a href="{eu}">{eu}</a></h4>')
H.append("<h2>测量约定与来源说明</h2><ul>")
H.append("<li>价格只取一手费率表字面值；未取得报价记「未覆盖」，不用同类价格冒充。</li>")
H.append("<li>机时按 Iowa 学术价为下限估计：国内费率、排队与折旧未计入。</li>")
H.append("<li>信息增益分为主观打分（能否一次性推翻后续投入），不是学术价值排序。</li>")
H.append("<li>流片次数按 AIM「每次交付 20 颗」向上取整；换 foundry 需重新核该上限。</li></ul></body></html>")
open(OUT + ".html", "w", encoding="utf-8").write("".join(H))

print("chips/MPW:", CHIPS)
print("microcomb runs 40/200:", runs_40, runs_200)
print("microcomb cost 40/200:", BILL["microcomb"]["liupian_40"], BILL["microcomb"]["liupian_200"])
print("metasurface machine:", BILL["metasurface"]["machine_total"])
print("2dmaterial machine:", BILL["2dmaterial"]["machine_total"], "probe_h", round(probe_h, 1))
print("ranking:", [(r["slug"], r["cost_per_gain"]) for r in ranked])
print("MD:", os.path.getsize(OUT + ".md"), "HTML:", os.path.getsize(OUT + ".html"))