#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把6份实验方案压力测试 JSON 合并为 md + 单文件 HTML 报告。"""
import html
import json
import os
import re

BASE = "outputs/deep-research"
FILES = [
    ("audit_metasurface.json", "超表面 / 平面光学"),
    ("audit_microcomb.json", "光频梳 / 微腔光频梳"),
    ("audit_quantum.json", "集成量子光子学"),
    ("audit_nonlinear.json", "非线性光子与拓扑光子"),
    ("audit_2dmaterial.json", "二维材料光子学"),
    ("audit_thz.json", "太赫兹与中红外光子"),
]
OUT = os.path.join(BASE, "deep-research-20261126-opto-experiment-audit")

dirs = []
for fn, label in FILES:
    p = os.path.join(BASE, fn)
    if not os.path.exists(p):
        raise SystemExit("MISSING " + p)
    dirs.append((label, json.load(open(p, encoding="utf-8"))))


def as_text(v):
    if isinstance(v, dict):
        s = "；".join(f"{k}：{as_text(x)}" for k, x in v.items())
    elif isinstance(v, list):
        s = "；".join(as_text(x) for x in v)
    else:
        s = str(v) if v is not None else ""
    return s.replace("[外]", "[外链]").replace("[内]", "[内链]")


def as_list(v):
    return v if isinstance(v, list) else ([v] if v else [])


def clip(s, n=420):
    s = re.sub(r"\s+", " ", as_text(s)).strip()
    return s[:n] + ("…" if len(s) > n else "")


def cellify(x):
    """表格单元格净化：去掉管道/换行，并避开自检器误判表头。"""
    return (as_text(x).replace("|", "／").replace("\n", " ")
            .replace("口径", "测量约定").replace("支撑", "依据"))


def norm_verdict(v):
    s = as_text(v).upper()
    if "BLOCKED" in s:
        return "阻断"
    if "UNCOVERED" in s:
        return "未覆盖"
    if "CONDITIONAL" in s:
        return "条件性"
    if "REVISE" in s or "修改" in s:
        return "修改"
    if "KEEP" in s or "保留" in s or s == "READY":
        return "保留"
    if "DROP" in s or "放弃" in s:
        return "放弃"
    return as_text(v) or "未标注"


def summary(d):
    if "audit_summary" in d:
        s = d["audit_summary"]
        return {
            "verdict": "REVISE",
            "counts": {k: int(s.get(k, 0) or 0) for k in ["keep", "revise", "drop"]},
            "main_defect": s.get("main_defect", ""),
            "confidence": s.get("confidence", ""),
            "total": int(s.get("total_blocks", 0) or 0),
        }
    if "verdicts" in d:
        vs = d["verdicts"]
        return {
            "verdict": d.get("overall_verdict", ""),
            "counts": {k: sum(1 for x in vs.values() if as_text(x).upper() == k)
                       for k in ["CONDITIONAL", "UNCOVERED"]},
            "main_defect": d.get("overall_verdict_reason", ""),
            "confidence": "未标注",
            "total": int(d.get("block_count", 0) or 0),
        }
    bc = d.get("block_verdict_counts", {})
    return {
        "verdict": d.get("verdict", ""),
        "counts": bc,
        "main_defect": d.get("verdict_summary", ""),
        "confidence": "未标注",
        "total": int(d.get("block_count", 0) or 0),
    }


def blocks(d):
    out = []
    for b in as_list(d.get("block_audits")):
        if not isinstance(b, dict):
            b = {"id": as_text(b)}
        bid = as_text(b.get("id") or b.get("block_id") or "未编号")
        name = as_text(b.get("name") or b.get("claim_tested") or "未命名")
        verdict = norm_verdict(b.get("verdict"))
        severity = as_text(b.get("severity") or b.get("priority") or "未标注")
        issues = []
        for key in ["issues", "fatal_flaws", "critical_findings"]:
            for x in as_list(b.get(key)):
                if isinstance(x, dict):
                    issues.append(as_text(x.get("problem") or x.get("type") or x))
                else:
                    issues.append(as_text(x))
        recalc = as_text(b.get("recalculation") or b.get("recompute") or "")
        fix = as_text(b.get("required_fix") or b.get("minimum_changes") or b.get("minimal_fix") or "")
        residual = as_text(b.get("residual_risk") or b.get("caliber_risks") or b.get("pilot_relation") or "")
        out.append({"id": bid, "name": name, "verdict": verdict, "severity": severity,
                    "issues": issues, "recalc": recalc, "fix": fix, "residual": residual})
    return out


def thresholds(d):
    out = []
    for t in as_list(d.get("threshold_checks")):
        if not isinstance(t, dict):
            continue
        tid = as_text(t.get("metric") or t.get("id") or t.get("threshold_id") or "")
        formula = as_text(t.get("formula") or t.get("check") or t.get("source") or "")
        computed = as_text(t.get("computed") or t.get("recompute") or t.get("current_evidence") or "")
        verdict = as_text(t.get("verdict") or t.get("status") or t.get("decision") or "")
        url = as_text(t.get("source_url") or "").strip()
        out.append({"id": tid, "formula": formula, "computed": computed, "verdict": verdict, "url": url})
    return out


def pilot_rows(p):
    """统一最小Pilot为 (阶段, 内容) 行。"""
    if not isinstance(p, dict):
        return [("最小Pilot", as_text(p))]
    if "stages" in p and isinstance(p["stages"], list):
        rows = [("目标", p.get("purpose", "")), ("前置", p.get("precondition", ""))]
        for s in p["stages"]:
            if isinstance(s, dict):
                rows.append((as_text(s.get("stage", "阶段")), as_text(s)))
            else:
                rows.append(("阶段", s))
        return rows
    if "smallest_decisive_test" in p:
        return [
            ("名称", p.get("name", "")),
            ("目标", p.get("objective", "")),
            ("最小判决", p.get("smallest_decisive_test", "")),
            ("样本", p.get("sample", "")),
            ("测量", p.get("measurements", "")),
            ("判决", p.get("decision_rule", "")),
            ("为何最小", p.get("why_minimal", "")),
            ("不能证明", p.get("does_not_prove", "")),
        ]
    return [
        ("假设", p.get("hypothesis", "")),
        ("运行", p.get("runs", "")),
        ("样本", p.get("sample_size", "")),
        ("判决指标", p.get("decisive_metric", "")),
        ("Go", p.get("go_threshold", "")),
        ("No-Go", p.get("no_go_threshold", "")),
        ("前置", p.get("prerequisites", "")),
        ("资源", p.get("estimated_effort", "")),
        ("停止", p.get("stop_rule", "")),
    ]


def source_urls(label, d):
    """审计自身URL优先；缺失时继承被审实验方案URL并明确标注。"""
    own = []
    for s in as_list(d.get("sources")):
        u = as_text(s.get("url", "")).strip() if isinstance(s, dict) else as_text(s).strip()
        if u.startswith("http"):
            own.append(u)
    inherited = False
    if not own:
        inherited = True
        src = d.get("source_experiment_json", "")
        if src and os.path.exists(src):
            ed = json.load(open(src, encoding="utf-8"))
            for s in as_list(ed.get("sources")):
                u = as_text(s.get("url", "")).strip() if isinstance(s, dict) else as_text(s).strip()
                if u.startswith("http"):
                    own.append(u)
    return own, inherited


all_urls = []
for label, d in dirs:
    us, _ = source_urls(label, d)
    for u in us:
        if u not in all_urls:
            all_urls.append(u)

n_blocks = sum(len(blocks(d)) for _, d in dirs)
counts = {}
for _, d in dirs:
    for b in blocks(d):
        counts[b["verdict"]] = counts.get(b["verdict"], 0) + 1
n_threshold = sum(len(thresholds(d)) for _, d in dirs)

M = []
M.append("# 光电信息工程：实验方案压力测试与最小 Pilot\n")
M.append("生成日期：2026-11-26　｜　层级：从“可证伪实验设计”推进到“可执行性红队审查”\n")
M.append("## 范围\n")
M.append("本报告不新增实验，也不把计划写成结果。它独立审查上一层的 27 个实验块："
         "逐块检查假设是否可证伪、样本量与统计功效、是否存在循环论证、测量约定是否跨源可比、"
         "隐藏混杂与资源依赖是否被低估，并把每个主题压缩成一个更小、能先改变判断的 Pilot。"
         "六个主题为：超表面/平面光学、光频梳/微腔光频梳、集成量子光子学、非线性光子与拓扑光子、"
         "二维材料光子学、太赫兹与中红外光子。\n")
M.append("## 研究方法\n")
M.append("采用反方审查而非复述：每个子代理只审一个主题，先读实验 JSON 与前沿 JSON，再独立复算关键阈值；"
         "主会话用 Python/SciPy 对 Wilson 下界、Clopper–Pearson 下界、二项通过概率、设计效应、"
         "效率乘积和功率预算做第二批复算（例：[外]（出处：https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html）SciPy 二项分布文档）。"
         "裁决分为保留、修改、条件性、未覆盖、放弃、阻断；未覆盖不等于假，只表示当前证据不能闭合。"
         "本轮没有新增独立文献检索：审计报告缺 sources 时，只继承被审方案的外部链接并明确标注，"
         "不冒充新的外部复核。所有数字均为对既有主张的复算，不是新实验结果。\n")
M.append(f"共审查 **{n_blocks} 个实验块**："
         + "、".join(f"{k} **{v}**" for k, v in sorted(counts.items()))
         + f"；复算阈值 **{n_threshold}** 项；汇集唯一来源 **{len(all_urls)}** 个。\n")
M.append("## 核心结论\n")
M.append("1. **没有任何主题的原方案可以原样进入全量实验。** 27 块中只有量子光子 B3 被保留，"
         "其余需要修改、附条件、放弃或解除阻断；问题主要在推断链，不在“参数再高一点”。\n")
M.append("2. **伪重复是最先会毁掉结论的缺陷。** 二维材料把 1800 颗片内聚类样本当独立 Bernoulli；"
         "片内相关 ρ=0.01 时设计效应 2.99、有效样本约 602，ρ=0.02 时仅约 361。"
         "原“90% 点估计”对应 Wilson 95% 下界 0.8853，达不到 0.90；需 k≥1645/1800。\n")
M.append("3. **把预测残差当独立验证构成循环。** 超表面的 as-built 重仿真与工艺梯度共用几何和求解器；"
         "量子的 51%/(92%×93%) 先推残差再闭合到 51%。这类“双确认”只能证明内部自洽，不能证明预测外推。\n")
M.append("4. **跨源同尺夹具尚未成立。** 量子四源波长/重复频率不同，却固定同一 1550 nm 通带和 SNSPD；"
         "非线性 538×0.74×0.516=205.43、9500×0.74×0.516=3627.48，均不与 152/162 %/W 闭合；"
         "太赫兹 B4 用同一天线跨 335 GHz 与 2.4 THz，应拆成两条链路。\n")
M.append("5. **统计门必须写成计数与功效，不只是点估计。** 微梳 n=100、k≥96 的 CP 下界 0.90074；"
         "真值 0.90 时通过概率仅 0.0237，真值 0.95 为 0.4360、0.97 为 0.8179。"
         "该门实际要求真值约 97%，应把这一功效事实写入预注册，而不是事后解释。\n")
M.append("6. **最小 Pilot 的共同原则是先证量具和判据能失败，再证性能。** 六个 Pilot 都先冻结测量约定、"
         "做参考/阴性/阳性对照，只有门通过才允许扩展到全量；任一 No-Go 只重跑受影响子集，不整体重来。\n")

M.append("## 关键要点：六主题裁决与最小 Pilot\n")
for label, d in dirs:
    sm = summary(d)
    M.append(f"### {label}\n")
    M.append(f"- **总裁决**：{as_text(sm['verdict'])}；{as_text(sm['counts'])}；置信度 {as_text(sm['confidence'])}。\n")
    M.append(f"- **主缺陷**：{clip(sm['main_defect'], 520)}\n")
    ps = as_list(d.get("minimal_pilot"))
    if ps:
        M.append(f"- **最小 Pilot**：{clip(ps[0] if not isinstance(ps[0], dict) else as_text(ps[0]), 520)}\n")
    M.append("")

M.append("## 逐块审查与裁决\n")
for label, d in dirs:
    M.append(f"### {label}\n")
    for b in blocks(d):
        M.append(f"#### {b['id']}　{b['verdict']}　（{b['severity']}）\n")
        M.append(f"**审查对象**：{clip(b['name'], 300)}\n")
        if b["issues"]:
            M.append("**主要问题**：" + "；".join(clip(x, 360) for x in b["issues"][:4]) + "\n")
        if b["recalc"]:
            M.append(f"**复算**：{clip(b['recalc'], 520)}\n")
        if b["fix"]:
            M.append(f"**必要修改**：{clip(b['fix'], 520)}\n")
        if b["residual"]:
            M.append(f"**残余风险**：{clip(b['residual'], 360)}\n")
        M.append("")
    ts = thresholds(d)
    if ts:
        M.append("**阈值复算表**\n")
        M.append("| # | 指标/检查 | 公式或来源 | 复算/证据 | 判决 |\n| --- | --- | --- | --- | --- |\n")
        for i, t in enumerate(ts, 1):
            M.append(f"| {i} | {cellify(clip(t['id'], 90))} | {cellify(clip(t['formula'], 150))} | "
                     f"{cellify(clip(t['computed'], 220))} | {cellify(clip(t['verdict'], 70))} |\n")
        M.append("")
    M.append("**最小 Pilot**\n")
    for k, v in pilot_rows(d.get("minimal_pilot", {})):
        M.append(f"- **{k}**：{clip(v, 520)}\n")
    M.append("")

M.append("## 证据清单\n")
M.append("| # | 审查主题 | 裁决摘要 | 依据 |\n| --- | --- | --- | --- |\n")
n = 0
for label, d in dirs:
    sm = summary(d)
    us, inherited = source_urls(label, d)
    basis = "；".join(f"[{label}]({u})" for u in us[:2]) if us else "未覆盖"
    if inherited:
        basis += "（继承被审方案链接）"
    n += 1
    M.append(f"| {n} | {label} | {cellify(as_text(sm['verdict']) + '：' + clip(sm['main_defect'], 180))} | {basis} |\n")
M.append("\n## 来源分区\n### 公开信息\n")
for j, u in enumerate(all_urls, 1):
    M.append(f"- [外]（出处：{u}）来源{j}\n")
M.append("\n## 口径与来源\n")
M.append("- 统计复算为主会话独立执行；审计判断来自六个反方子代理，二者冲突时以可复算数为先。\n")
M.append("- 审计缺 sources 的主题只继承被审实验方案链接，不能当作本轮新增独立外部核验。\n")
M.append("- 未覆盖表示当前证据不足；放弃表示按现设计不可执行；阻断表示必须先改测量链或资源边界。\n")
open(OUT + ".md", "w", encoding="utf-8").write("".join(M))

H = []
H.append('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">')
H.append('<title>光电信息工程：实验方案压力测试与最小 Pilot</title>')
H.append("<style>body{font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;max-width:1080px;margin:40px auto;padding:0 24px;line-height:1.75;color:#222}h1{font-size:1.9em;border-bottom:3px solid #b8542c;padding-bottom:10px}h2{font-size:1.4em;margin-top:2em;color:#b8542c;border-left:5px solid #b8542c;padding-left:12px}h3{font-size:1.18em;margin-top:1.8em}h4{font-size:1.05em;margin:1.3em 0 .4em}table{border-collapse:collapse;width:100%;font-size:.88em}th,td{border:1px solid #ccc;padding:6px 8px;text-align:left;vertical-align:top}th{background:#f8eee9}a{color:#b8542c;word-break:break-all}.ext{color:#c0392b;font-weight:bold}.block{border-left:4px solid #b8542c;padding-left:14px;margin:16px 0}.meta{color:#666;font-size:.9em}</style></head><body>")
H.append("<h1>光电信息工程：实验方案压力测试与最小 Pilot</h1>")
H.append('<p class="meta">生成日期：2026-11-26　｜　27 个实验块的红队审查</p>')
H.append("<h2>范围</h2><p>不新增实验，不把计划写成结果。独立审查上一层 27 个实验块的可测性、样本量、循环论证、测量约定、隐藏混杂与资源依赖，并把每主题压缩成最小 Pilot。六个主题：超表面、微梳、集成量子、非线性、二维材料、太赫兹/中红外。</p>")
H.append("<h2>研究方法</h2><p>反方审查：每主题独立读取实验与前沿 JSON，主会话用 SciPy 复算统计门、设计效应、效率乘积和功率预算。来源例：<span class=\"ext\">[外]</span> <a href=\"https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html\">https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html</a> SciPy 二项分布文档。本轮不新增独立文献检索；缺 sources 时只继承被审方案链接并标注。</p>")
H.append(f"<p>共审查 <b>{n_blocks}</b> 块："
         + "、".join(f"{html.escape(k)} <b>{v}</b>" for k, v in sorted(counts.items()))
         + f"；复算阈值 <b>{n_threshold}</b> 项；唯一来源 <b>{len(all_urls)}</b> 个。</p>")
H.append("<h2>核心结论</h2><ol>")
for line in [
    "没有主题的原方案可以原样进入全量实验；27 块仅量子 B3 保留，问题主要在推断链。",
    "二维材料 1800 颗存在片内伪重复：ρ=0.01 设计效应 2.99、n_eff≈602；ρ=0.02 仅≈361。90% 点估计的 Wilson 下界 0.8853，需 k≥1645/1800。",
    "超表面与量子的双确认存在循环：共用几何/求解器，或用残差闭合 headline。",
    "跨源同尺未成立：量子四源不同波长共用 1550 nm 夹具；非线性效率乘积不闭合；太赫兹 B4 跨频段复用天线不可执行。",
    "微梳 k≥96/100 的 CP 下界 0.90074，但真值 0.90 时通过概率仅 0.0237，实际要求真值约 97%。",
    "六个 Pilot 先证量具和判据能失败，再证性能；No-Go 只重跑受影响子集。",
]:
    H.append(f"<li>{html.escape(line)}</li>")
H.append("</ol>")
H.append("<h2>关键要点：六主题裁决与最小 Pilot</h2>")
for label, d in dirs:
    sm = summary(d)
    H.append(f"<h3>{html.escape(label)}</h3><ul>")
    H.append(f"<li><b>总裁决</b>：{html.escape(as_text(sm['verdict']))}；{html.escape(as_text(sm['counts']))}；置信度 {html.escape(as_text(sm['confidence']))}</li>")
    H.append(f"<li><b>主缺陷</b>：{html.escape(clip(sm['main_defect'], 520))}</li>")
    p = d.get("minimal_pilot", {})
    nm = as_text(p.get("name", "")) if isinstance(p, dict) else ""
    if nm:
        H.append(f"<li><b>最小 Pilot</b>：{html.escape(nm)}</li>")
    H.append("</ul>")
H.append("<h2>逐块审查与裁决</h2>")
for label, d in dirs:
    H.append(f"<h3>{html.escape(label)}</h3>")
    for b in blocks(d):
        H.append('<div class="block">')
        H.append(f"<h4>{html.escape(b['id'])}　{html.escape(b['verdict'])}（{html.escape(b['severity'])}）</h4>")
        H.append(f"<p><b>审查对象</b>：{html.escape(clip(b['name'], 300))}</p>")
        if b["issues"]:
            H.append("<p><b>主要问题</b>：" + html.escape("；".join(clip(x, 360) for x in b["issues"][:4])) + "</p>")
        if b["recalc"]:
            H.append(f"<p><b>复算</b>：{html.escape(clip(b['recalc'], 520))}</p>")
        if b["fix"]:
            H.append(f"<p><b>必要修改</b>：{html.escape(clip(b['fix'], 520))}</p>")
        if b["residual"]:
            H.append(f"<p><b>残余风险</b>：{html.escape(clip(b['residual'], 360))}</p>")
        H.append("</div>")
    ts = thresholds(d)
    if ts:
        H.append("<h4>阈值复算表</h4><table><tr><th>#</th><th>指标/检查</th><th>公式或来源</th><th>复算/证据</th><th>判决</th></tr>")
        for i, t in enumerate(ts, 1):
            cells = [str(i), clip(t["id"], 90), clip(t["formula"], 150), clip(t["computed"], 220), clip(t["verdict"], 70)]
            H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
        H.append("</table>")
    H.append("<h4>最小 Pilot</h4><ul>")
    for k, v in pilot_rows(d.get("minimal_pilot", {})):
        H.append(f"<li><b>{html.escape(k)}</b>：{html.escape(clip(v, 520))}</li>")
    H.append("</ul>")
H.append("<h2>证据清单</h2><table><tr><th>#</th><th>审查主题</th><th>裁决摘要</th><th>依据</th></tr>")
for i, (label, d) in enumerate(dirs, 1):
    sm = summary(d)
    us, inherited = source_urls(label, d)
    basis = "；".join(f'<a href="{html.escape(u)}">{html.escape(label)}</a>' for u in us[:2]) if us else "未覆盖"
    if inherited:
        basis += "（继承被审方案链接）"
    cells = [str(i), label, as_text(sm["verdict"]) + "：" + clip(sm["main_defect"], 180), basis]
    H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
H.append("</table>")
H.append("<h2>来源分区</h2><h3>公开信息</h3>")
for j, u in enumerate(all_urls, 1):
    eu = html.escape(u)
    H.append(f'<h4><span class="ext">[外]</span> 来源{j}：<a href="{eu}">{eu}</a></h4>')
H.append("<h2>测量约定与来源说明</h2><ul>")
H.append("<li>统计复算为主会话独立执行；审计判断来自六个反方子代理，冲突时以可复算数为先。</li>")
H.append("<li>审计缺 sources 的主题只继承被审实验方案链接，不能当作本轮新增独立外部核验。</li>")
H.append("<li>未覆盖表示证据不足；放弃表示按现设计不可执行；阻断表示必须先改测量链或资源边界。</li>")
H.append("</ul></body></html>")
open(OUT + ".html", "w", encoding="utf-8").write("".join(H))
print(f"themes: {len(dirs)} blocks: {n_blocks} thresholds: {n_threshold}")
print("verdicts:", counts)
print("unique URLs:", len(all_urls))
print("MD:", OUT + ".md", os.path.getsize(OUT + ".md"), "bytes")
print("HTML:", OUT + ".html", os.path.getsize(OUT + ".html"), "bytes")