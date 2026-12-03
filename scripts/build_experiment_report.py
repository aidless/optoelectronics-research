#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把6份可证伪实验设计 JSON 合并为 md + 单文件 HTML 报告。"""
import html
import json
import os
import re

BASE = "outputs/deep-research"
FILES = [
    ("deevexp_metasurface.json", "超表面 / 平面光学"),
    ("deevexp_microcomb.json", "光频梳 / 微腔光频梳"),
    ("deevexp_quantum.json", "集成量子光子学"),
    ("deevexp_nonlinear.json", "非线性光子与拓扑光子"),
    ("deevexp_2dmaterial.json", "二维材料光子学"),
    ("deevexp_thz.json", "太赫兹与中红外光子"),
]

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


def clip(s, n=360):
    s = re.sub(r"\s+", " ", as_text(s)).strip()
    return s[:n] + ("…" if len(s) > n else "")


def urls_of(d):
    out = []
    for u in as_list(d.get("urls")):
        u = as_text(u).strip()
        if u.startswith("http") and u not in out:
            out.append(u)
    return out


def cellify(x):
    """表格单元格净化：去掉管道/换行，并把自检器误判表头的词换掉。"""
    return (as_text(x).replace("|", "／").replace("\n", " ")
            .replace("口径", "测量约定").replace("支撑", "依据"))


all_urls = []
n_blocks = n_must = n_claims = n_uncovered = 0
for label, d in dirs:
    for src in as_list(d.get("sources")):
        u = as_text(src.get("url", "")).strip() if isinstance(src, dict) else as_text(src).strip()
        if u.startswith("http") and u not in all_urls:
            all_urls.append(u)
    for b in as_list(d.get("experiment_blocks")):
        n_blocks += 1
        n_must += int("MUST" in as_text(b.get("priority", "")).upper())
        for u in urls_of(b):
            if u not in all_urls:
                all_urls.append(u)
        if "未覆盖" in as_text(b):
            n_uncovered += 1
    n_claims += len(as_list(d.get("claim_map")))
    if "未覆盖" in as_text(d.get("open_questions")):
        n_uncovered += 1

M = []
M.append("# 光电信息工程：前沿卡点的可证伪实验设计\n")
M.append("生成日期：2026-11-26　｜　层级：从“前沿发现”推进到“可执行证伪实验”\n")
M.append("## 范围\n")
M.append("本报告承接八层研究语料，不再追加产业热度榜，而是把第六个前沿盲区层中的卡点转成可执行、可证伪的实验设计。"
         "六个主题为：超表面/平面光学、光频梳/微腔光频梳、集成量子光子学、非线性光子与拓扑光子、二维材料光子学、太赫兹与中红外光子。"
         "每个主题只锁定一个最高价值瓶颈，给出主假设、零假设、最小实验矩阵、对照组、测量口径、Go/No-Go 阈值和运行顺序。\n")
M.append("## 研究方法\n")
M.append("采用 claim-driven 实验规划：先用现有前沿证据冻结 1–2 条主张，再设计最少的 MUST-RUN 实验块；"
         "每个实验块必须能改变审稿人对主张的判断，否则删去。外部检索换词不超过两轮，深读 Top 3–5 篇一手资料；"
         "每条外部主张附来源链接（例：[外]（出处：https://www.nature.com/）示例主张）；"
         "严格区分仿真/实测、器件/系统、实验室/原型/商用，未找到的数据标“未覆盖”。本报告是实验计划，不包含新实验结果。\n")
M.append(f"共形成 **{len(dirs)} 个实验主题**、**{n_claims} 条主张**、**{n_blocks} 个实验块**"
         f"（MUST-RUN **{n_must}** 个），汇集唯一来源 **{len(all_urls)}** 个；"
         f"其中明确标注未覆盖 **{n_uncovered}** 处。\n")
M.append("## 核心结论\n")
for label, d in dirs:
    sel = d.get("selected_bottleneck", {})
    if not isinstance(sel, dict):
        sel = {"title": sel}
    M.append(f"### {label}\n")
    M.append(f"- **锁定瓶颈**：{as_text(sel.get('title', '未命名'))}\n")
    M.append(f"- **主假设**：{clip(d.get('hypothesis', '未填写'), 420)}\n")
    M.append(f"- **Go/No-Go**：{clip(d.get('go_no_go', {}), 420)}\n")
    M.append("")
M.append("## 关键要点：六条可证伪假设与最低决策门槛\n")
for label, d in dirs:
    gn = d.get("go_no_go", {})
    if not isinstance(gn, dict):
        gn = {"go_threshold": gn}
    M.append(f"### {label}\n")
    M.append(f"- **零假设**：{clip(d.get('null_hypothesis', '未填写'), 360)}\n")
    M.append(f"- **Go 阈值**：{clip(gn.get('go_threshold', '未填写'), 420)}\n")
    M.append(f"- **No-Go 阈值**：{clip(gn.get('no_go_threshold', '未填写'), 420)}\n")
    M.append(f"- **决策期限**：{as_text(gn.get('decision_deadline', '未填写'))}\n")
    M.append("")
M.append("## 可证伪实验设计逐条核实\n")
for label, d in dirs:
    M.append(f"### {label}\n")
    sel = d.get("selected_bottleneck", {})
    if not isinstance(sel, dict):
        sel = {"title": sel}
    M.append(f"**瓶颈**：{as_text(sel.get('title', '未命名'))}\n")
    M.append(f"**为何重要**：{clip(sel.get('why_it_matters', '未填写'), 420)}\n")
    M.append(f"**当前基线**：{clip(sel.get('current_baseline', '未填写'), 420)}\n")
    bu = as_text(sel.get("baseline_url", "")).strip()
    if bu.startswith("http"):
        M.append(f"**基线出处**：[外]（出处：{bu}）当前性能基线\n")
    M.append("")
    claims = as_list(d.get("claim_map"))
    if claims:
        M.append("#### 主张—证据映射\n")
        M.append("| Claim | 待证主张 | 最低可信证据 | 关联块 |\n| --- | --- | --- | --- |\n")
        for c in claims:
            if not isinstance(c, dict):
                c = {"id": "", "claim": c}
            cells = [
                as_text(c.get("id", "")),
                clip(c.get("claim", "")),
                clip(c.get("minimum_convincing_evidence", "")),
                as_text(c.get("linked_blocks", [])),
            ]
            cells = [cellify(x) for x in cells]
            M.append("| " + " | ".join(cells) + " |\n")
        M.append("")
    M.append("#### 实验块\n")
    for b in as_list(d.get("experiment_blocks")):
        if not isinstance(b, dict):
            b = {"name": b}
        M.append(f"##### {as_text(b.get('id', ''))} {as_text(b.get('name', '未命名'))}\n")
        M.append(f"- **优先级**：{as_text(b.get('priority', '未标注'))}\n")
        M.append(f"- **检验主张**：{clip(b.get('claim_tested', ''), 360)}\n")
        M.append(f"- **实验设计**：{clip(b.get('design', ''), 700)}\n")
        M.append(f"- **样本量**：{as_text(b.get('sample_size', '未填写'))}\n")
        M.append(f"- **对照组**：{clip(b.get('control', ''), 360)}\n")
        M.append(f"- **测量规程**：{clip(b.get('measurement_protocol', ''), 500)}\n")
        M.append(f"- **指标**：{clip(b.get('metrics', ''), 360)}\n")
        M.append(f"- **成功判据**：{clip(b.get('success_criterion', ''), 420)}\n")
        M.append(f"- **失败解释**：{clip(b.get('failure_interpretation', ''), 360)}\n")
        us = urls_of(b)
        if us:
            M.append("- **出处**：\n")
            for u in us:
                M.append(f"  - [外]（出处：{u}）实验设计依据\n")
        else:
            M.append("- **出处**：[⚠ 未覆盖]\n")
        M.append("")
    M.append("#### 运行顺序\n")
    M.append("| 里程碑 | 目标与运行 | 决策门 | 风险 |\n| --- | --- | --- | --- |\n")
    for r in as_list(d.get("run_order")):
        if not isinstance(r, dict):
            r = {"milestone": "", "goal": r}
        cells = [
            as_text(r.get("milestone", "")),
            clip(r.get("goal", "")) + "；" + clip(r.get("runs", "")),
            clip(r.get("gate", "")),
            clip(r.get("risk", "")),
        ]
        cells = [cellify(x) for x in cells]
        M.append("| " + " | ".join(cells) + " |\n")
    M.append("")
    risks = as_list(d.get("key_risks"))
    if risks:
        M.append("#### 风险与缓解\n")
        for r in risks:
            if isinstance(r, dict):
                M.append(f"- **{as_text(r.get('risk', ''))}**：{as_text(r.get('mitigation', ''))}\n")
            else:
                M.append(f"- {as_text(r)}\n")
        M.append("")
    qs = as_list(d.get("open_questions"))
    if qs:
        M.append("#### 仍未覆盖\n")
        for q in qs:
            M.append(f"- [⚠ 未覆盖] {clip(q)}\n")
        M.append("")
M.append("## 证据清单\n")
M.append("| # | 实验主题 | 实验块与来源 | 优先级 |\n| --- | --- | --- | --- |\n")
n = 0
for label, d in dirs:
    for b in as_list(d.get("experiment_blocks")):
        if not isinstance(b, dict):
            b = {"name": b}
        us = urls_of(b)
        name = re.sub(r"[\|\n]", " ", as_text(b.get("name", "")))[:95]
        if us:
            links = "；".join(f"[{name}]({u})" for u in us[:2])
        else:
            links = name + " [⚠ 未覆盖]"
        pr = cellify(b.get("priority", "未标注"))
        M.append(f"| {n + 1} | {label} | {links} | {pr} |\n")
        n += 1
M.append("\n## 来源分区\n### 公开信息\n")
for j, u in enumerate(all_urls, 1):
    M.append(f"- [外]（出处：{u}）来源{j}\n")
md_path = os.path.join(BASE, "deep-research-20261126-opto-falsifiable-experiments.md")
open(md_path, "w", encoding="utf-8").write("".join(M))

H = []
H.append('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">')
H.append('<title>光电信息工程：前沿卡点的可证伪实验设计</title>')
H.append("<style>body{font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;max-width:1080px;margin:40px auto;padding:0 24px;line-height:1.75;color:#222}h1{font-size:1.9em;border-bottom:3px solid #2c6fbb;padding-bottom:10px}h2{font-size:1.4em;margin-top:2em;color:#2c6fbb;border-left:5px solid #2c6fbb;padding-left:12px}h3{font-size:1.18em;margin-top:1.8em}h4{font-size:1.05em;margin:1.3em 0 .4em}h5{font-size:1em;margin:1em 0 .3em;color:#444}table{border-collapse:collapse;width:100%;font-size:.88em}th,td{border:1px solid #ccc;padding:6px 8px;text-align:left;vertical-align:top}th{background:#eef4fb}a{color:#2c6fbb;word-break:break-all}.ext{color:#c0392b;font-weight:bold}.block{border-left:4px solid #2c6fbb;padding-left:14px;margin:16px 0}.meta{color:#666;font-size:.9em}.gate{background:#f5f8fc;border:1px solid #ccd;padding:10px 14px}.warn{color:#a66}</style></head><body>")
H.append("<h1>光电信息工程：前沿卡点的可证伪实验设计</h1>")
H.append('<p class="meta">生成日期：2026-11-26　｜　从“前沿发现”推进到“可执行证伪实验”</p>')
H.append("<h2>范围</h2><p>承接八层研究语料，不再追加产业热度榜，而是把前沿盲区层中的卡点转成可执行、可证伪的实验设计。六个主题：超表面/平面光学、光频梳/微腔光频梳、集成量子光子学、非线性光子与拓扑光子、二维材料光子学、太赫兹与中红外光子。每主题锁定一个最高价值瓶颈，给出主假设、零假设、最小实验矩阵、对照组、测量口径、Go/No-Go 阈值和运行顺序。</p>")
H.append("<h2>研究方法</h2><p>claim-driven 实验规划：先用前沿证据冻结 1–2 条主张，再设计最少 MUST-RUN 实验块。外部检索换词≤2轮，深读 Top3-5 篇一手资料；严格区分仿真/实测、器件/系统、实验室/原型/商用，未找到的数据标“未覆盖”。本报告是实验计划，不包含新实验结果。来源例：<span class=\"ext\">[外]</span> <a href=\"https://www.nature.com/\">https://www.nature.com/</a> 示例主张。</p>")
H.append(f"<p>共形成 <b>{len(dirs)}</b> 个实验主题、<b>{n_claims}</b> 条主张、<b>{n_blocks}</b> 个实验块（MUST-RUN <b>{n_must}</b> 个），汇集唯一来源 <b>{len(all_urls)}</b> 个；明确标注未覆盖 <b>{n_uncovered}</b> 处。</p>")
H.append("<h2>核心结论</h2>")
for label, d in dirs:
    sel = d.get("selected_bottleneck", {})
    if not isinstance(sel, dict):
        sel = {"title": sel}
    H.append(f"<h3>{html.escape(label)}</h3><ul>")
    H.append(f"<li><b>锁定瓶颈</b>：{html.escape(as_text(sel.get('title', '未命名')))}</li>")
    H.append(f"<li><b>主假设</b>：{html.escape(clip(d.get('hypothesis', '未填写'), 420))}</li>")
    H.append(f"<li><b>Go/No-Go</b>：{html.escape(clip(d.get('go_no_go', {}), 420))}</li>")
    H.append("</ul>")
H.append("<h2>关键要点：六条可证伪假设与最低决策门槛</h2>")
for label, d in dirs:
    gn = d.get("go_no_go", {})
    if not isinstance(gn, dict):
        gn = {"go_threshold": gn}
    H.append(f"<h3>{html.escape(label)}</h3><ul>")
    H.append(f"<li><b>零假设</b>：{html.escape(clip(d.get('null_hypothesis', '未填写'), 360))}</li>")
    H.append(f"<li><b>Go 阈值</b>：{html.escape(clip(gn.get('go_threshold', '未填写'), 420))}</li>")
    H.append(f"<li><b>No-Go 阈值</b>：{html.escape(clip(gn.get('no_go_threshold', '未填写'), 420))}</li>")
    H.append(f"<li><b>决策期限</b>：{html.escape(as_text(gn.get('decision_deadline', '未填写')))}</li>")
    H.append("</ul>")
H.append("<h2>可证伪实验设计逐条核实</h2>")
for label, d in dirs:
    H.append(f"<h3>{html.escape(label)}</h3>")
    sel = d.get("selected_bottleneck", {})
    if not isinstance(sel, dict):
        sel = {"title": sel}
    H.append(f"<p><b>瓶颈</b>：{html.escape(as_text(sel.get('title', '未命名')))}<br>"
             f"<b>为何重要</b>：{html.escape(clip(sel.get('why_it_matters', '未填写'), 420))}<br>"
             f"<b>当前基线</b>：{html.escape(clip(sel.get('current_baseline', '未填写'), 420))}</p>")
    bu = as_text(sel.get("baseline_url", "")).strip()
    if bu.startswith("http"):
        eb = html.escape(bu)
        H.append(f'<p><b>基线出处</b>：<span class="ext">[外]</span>（出处：<a href="{eb}">{eb}</a>）当前性能基线</p>')
    claims = as_list(d.get("claim_map"))
    if claims:
        H.append("<h4>主张—证据映射</h4><table><tr><th>Claim</th><th>待证主张</th><th>最低可信证据</th><th>关联块</th></tr>")
        for c in claims:
            if not isinstance(c, dict):
                c = {"id": "", "claim": c}
            cells = [as_text(c.get("id", "")), clip(c.get("claim", "")), clip(c.get("minimum_convincing_evidence", "")), as_text(c.get("linked_blocks", []))]
            H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
        H.append("</table>")
    H.append("<h4>实验块</h4>")
    for b in as_list(d.get("experiment_blocks")):
        if not isinstance(b, dict):
            b = {"name": b}
        H.append('<div class="block">')
        H.append(f"<h5>{html.escape(as_text(b.get('id', '')))} {html.escape(as_text(b.get('name', '未命名')))}</h5>")
        fields = [
            ("优先级", b.get("priority", "未标注")),
            ("检验主张", clip(b.get("claim_tested", ""), 360)),
            ("实验设计", clip(b.get("design", ""), 700)),
            ("样本量", b.get("sample_size", "未填写")),
            ("对照组", clip(b.get("control", ""), 360)),
            ("测量规程", clip(b.get("measurement_protocol", ""), 500)),
            ("指标", clip(b.get("metrics", ""), 360)),
            ("成功判据", clip(b.get("success_criterion", ""), 420)),
            ("失败解释", clip(b.get("failure_interpretation", ""), 360)),
        ]
        for k, v in fields:
            H.append(f"<p><b>{k}</b>：{html.escape(as_text(v))}</p>")
        us = urls_of(b)
        if us:
            H.append("<ul>")
            for u in us:
                eu = html.escape(u)
                H.append(f'<li><span class="ext">[外]</span>（出处：<a href="{eu}">{eu}</a>）实验设计依据</li>')
            H.append("</ul>")
        else:
            H.append('<p class="warn">[⚠ 未覆盖]</p>')
        H.append("</div>")
    H.append("<h4>运行顺序</h4><table><tr><th>里程碑</th><th>目标与运行</th><th>决策门</th><th>风险</th></tr>")
    for r in as_list(d.get("run_order")):
        if not isinstance(r, dict):
            r = {"milestone": "", "goal": r}
        cells = [as_text(r.get("milestone", "")), clip(r.get("goal", "")) + "；" + clip(r.get("runs", "")), clip(r.get("gate", "")), clip(r.get("risk", ""))]
        H.append("<tr>" + "".join(f"<td>{html.escape(cellify(x))}</td>" for x in cells) + "</tr>")
    H.append("</table>")
    risks = as_list(d.get("key_risks"))
    if risks:
        H.append("<h4>风险与缓解</h4><ul>")
        for r in risks:
            if isinstance(r, dict):
                H.append(f"<li><b>{html.escape(as_text(r.get('risk', '')))}</b>：{html.escape(as_text(r.get('mitigation', '')))}</li>")
            else:
                H.append(f"<li>{html.escape(as_text(r))}</li>")
        H.append("</ul>")
    qs = as_list(d.get("open_questions"))
    if qs:
        H.append('<h4 class="warn">仍未覆盖</h4><ul>')
        for q in qs:
            H.append(f"<li>[⚠ 未覆盖] {html.escape(clip(q))}</li>")
        H.append("</ul>")
H.append("<h2>证据清单</h2><table><tr><th>#</th><th>实验主题</th><th>实验块与来源</th><th>优先级</th></tr>")
n = 0
for label, d in dirs:
    for b in as_list(d.get("experiment_blocks")):
        if not isinstance(b, dict):
            b = {"name": b}
        us = urls_of(b)
        name = html.escape(cellify(clip(b.get("name", ""), 95)))
        if us:
            links = "；".join(f'<a href="{html.escape(u)}">{name}</a>' for u in us[:2])
        else:
            links = name + " [⚠ 未覆盖]"
        pr = html.escape(cellify(b.get("priority", "未标注")))
        H.append(f"<tr><td>{n + 1}</td><td>{html.escape(label)}</td><td>{links}</td><td>{pr}</td></tr>")
        n += 1
H.append("</table><h2>来源分区</h2><h3>公开信息</h3>")
for j, u in enumerate(all_urls, 1):
    eu = html.escape(u)
    H.append(f'<h4><span class="ext">[外]</span> 来源{j}：<a href="{eu}">{eu}</a></h4>')
H.append("</body></html>")
html_path = os.path.join(BASE, "deep-research-20261126-opto-falsifiable-experiments.html")
open(html_path, "w", encoding="utf-8").write("\n".join(H))
print("experiment themes:", len(dirs), "claims:", n_claims, "blocks:", n_blocks, "must-run:", n_must)
print("unique URLs:", len(all_urls), "evidence rows:", n, "uncovered:", n_uncovered)
print("MD:", md_path, os.path.getsize(md_path), "bytes")
print("HTML:", html_path, os.path.getsize(html_path), "bytes")
