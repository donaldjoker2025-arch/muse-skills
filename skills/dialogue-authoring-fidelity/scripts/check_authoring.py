#!/usr/bin/env python3
"""dialogue-authoring v1 静态检查（dialogue-authoring-fidelity 配套）。

检查作者格式文档的结构红线（导入校验之外的作者侧自检，导入前先跑）：
- format/version 正确；characters 非空且 id 唯一
- story.startNode 存在；从 startNode 出发所有节点与结局可达
- 每个 requires.flags 都至少被某个选项 setFlags 置位（否则该门永不开）
- 每个选项的 next 指向存在节点；结局节点可达
- requires.endings 多于一个时警告（播放器只取第一个 code）
- notFlags 与 flags/endings 同时出现时警告（组合时 notFlags 不生效）
- 视角槽位 <=2；viewpoints.startNode 存在

用法：check_authoring.py <authoring.json>
退出码：0 无错误（可有警告）/ 2 有错误 / 1 解析失败。
"""
import argparse
import json
import sys


def check(d):
    errors, warns = [], []
    if d.get("format") != "dialogue-authoring":
        errors.append(f"format 应为 dialogue-authoring，实为 {d.get('format')!r}")
    if d.get("version") != 1:
        errors.append(f"version 应为 1，实为 {d.get('version')!r}")
    chars = d.get("characters") or []
    ids = [c.get("id") for c in chars]
    if not chars or len(set(ids)) != len(ids):
        errors.append("characters 为空或 id 不唯一")
    story = d.get("story") or {}
    nodes = {n.get("id"): n for n in story.get("nodes") or []}
    start = story.get("startNode")
    if start not in nodes:
        errors.append(f"story.startNode {start!r} 不存在")
        return errors, warns
    vps = d.get("viewpoints") or []
    if len(vps) > 2:
        errors.append(f"视角槽位 {len(vps)} > 2（建议上限）")
    for vp in vps:
        if vp.get("startNode") and vp["startNode"] not in nodes:
            errors.append(f"视角 {vp.get('id')} 的 startNode {vp['startNode']!r} 不存在")

    settable = set()
    edges = {}
    for nid, n in nodes.items():
        nxts = []
        if n.get("next"):
            nxts.append(n["next"])
        for opt in n.get("options") or []:
            if opt.get("next"):
                nxts.append(opt["next"])
            for f in opt.get("setFlags") or []:
                settable.add(f)
            req = opt.get("requires") or {}
            if len(req.get("endings") or []) > 1:
                warns.append(f"{nid}/{opt.get('id')}: requires.endings 多于一个，播放器只取第一个 code")
            if req.get("notFlags") and (req.get("flags") or req.get("endings")):
                warns.append(f"{nid}/{opt.get('id')}: notFlags 与 flags/endings 组合时不生效，拆开写")
        edges[nid] = nxts
        for t in nxts:
            if t not in nodes:
                errors.append(f"{nid} 的 next 指向不存在的节点 {t!r}")

    seen, stack = set(), [start]
    while stack:
        cur = stack.pop()
        if cur in seen or cur not in nodes:
            continue
        seen.add(cur)
        stack.extend(edges.get(cur, []))
    for nid in nodes:
        if nid not in seen:
            kind = "结局" if nodes[nid].get("type") == "ending" else "节点"
            errors.append(f"{kind} {nid} 从 startNode 不可达")
    for nid, n in nodes.items():
        for opt in n.get("options") or []:
            for f in (opt.get("requires") or {}).get("flags") or []:
                if f not in settable:
                    errors.append(f"{nid}/{opt.get('id')}: requires.flags 的 {f!r} 没有任何选项置位，门永不开")
    return errors, warns


def main():
    ap = argparse.ArgumentParser(
        description="dialogue-authoring v1 静态检查：format/version、角色 id、"
                    "节点与结局可达性、flags 门可置位、视角槽位<=2，"
                    "并警告 endings 多 code 与 notFlags 组合失效。")
    ap.add_argument("authoring_json", help="dialogue-authoring v1 JSON 文件")
    a = ap.parse_args()
    try:
        d = json.load(open(a.authoring_json, encoding="utf-8"))
    except Exception as e:
        print(f"解析失败: {e}", file=sys.stderr)
        return 1
    errors, warns = check(d)
    for w in warns:
        print(f"[警告] {w}")
    for e in errors:
        print(f"[错误] {e}")
    print(f"检查完成：错误 {len(errors)}，警告 {len(warns)}")
    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
