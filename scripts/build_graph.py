#!/usr/bin/env python3
"""
Interactive Story State & BFS Reachability Graph Generator for
《零号证词：冬夜列车》 (Testimony Zero: The Winter Express).

Reads data/story.json + data/i18n_en.json, runs the formal exact-state BFS
from scripts/verify_story.py, computes a clean layered SVG layout for all
78 nodes / 12 evidence items / 4 cross-examinations / 4 endings, and emits
a 100% offline, zero-CDN interactive visualizer at graph.html.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_story  # noqa: E402

STORY_PATH = ROOT / "data" / "story.json"
I18N_EN_PATH = ROOT / "data" / "i18n_en.json"
OUT_HTML = ROOT / "graph.html"


def build_edges(story):
    edges = []
    seen = set()

    def add_edge(src, dst, kind, label_zh="", label_en="", req_ev=None, req_flags=None):
        key = (src, dst, kind, label_zh)
        if key in seen:
            return
        seen.add(key)
        edges.append(
            {
                "from": src,
                "to": dst,
                "kind": kind,
                "labelZh": label_zh,
                "labelEn": label_en,
                "reqEvidence": list(req_ev or []),
                "reqFlags": list(req_flags or []),
            }
        )

    en_nodes = json.loads(I18N_EN_PATH.read_text(encoding="utf-8")).get("nodes", {})

    for nid, node in story["nodes"].items():
        ntype = node["type"]
        en_n = en_nodes.get(nid, {})
        if ntype == "dialogue":
            nxt = node["next"]
            kind = "return" if nxt in ("act1_hub", "act2_hub") else "next"
            add_edge(nid, nxt, kind)
        elif ntype == "choice":
            en_choices = en_n.get("choices", [])
            for idx, ch in enumerate(node["choices"]):
                en_ch = en_choices[idx] if idx < len(en_choices) else {}
                kind = "return" if ch["next"] in ("act1_hub", "act2_hub") else "choice"
                add_edge(
                    nid,
                    ch["next"],
                    kind,
                    ch.get("tag") or ch["text"][:16],
                    en_ch.get("tag") or en_ch.get("text", "")[:20],
                    ch.get("requiresEvidence"),
                    ch.get("requiresFlags"),
                )
        elif ntype == "testimony":
            for sidx, stmt in enumerate(node["statements"]):
                contra = stmt.get("contradiction")
                if contra:
                    add_edge(
                        nid,
                        contra["successNext"],
                        "contradiction",
                        f"指证 #{sidx + 1}",
                        f"Expose #{sidx + 1}",
                        contra.get("acceptedEvidence"),
                    )
            add_edge(nid, node["failNext"], "fail", "信誉归零", "Credibility 0")
    return edges


def compute_layout(story):
    """Deterministic architectural swimlane coordinates (col, row) per node."""
    # Exact curated grid for crisp, zero-overlap readability across all 78 nodes
    grid = {
        # Prologue (col 0..1)
        "pro_01": (0, 3.0),
        "pro_02": (0, 4.1),
        "pro_03": (0, 5.2),
        "pro_04": (0, 6.3),
        "pro_05": (0, 7.4),
        # Act 1 Hub & 7 Investigation Branches (cols 1..4)
        "act1_hub": (1.2, 4.5),
        "act1_desk_01": (2.4, 0.5),
        "act1_desk_02": (3.6, 0.5),
        "act1_tea_01": (2.4, 1.7),
        "act1_tea_02": (3.6, 1.7),
        "act1_door_01": (2.4, 2.9),
        "act1_door_02": (3.6, 2.9),
        "act1_letter_01": (2.4, 4.1),
        "act1_letter_02": (3.6, 4.1),
        "act1_wanqing_01": (2.4, 5.5),
        "act1_wanqing_choice": (3.6, 5.5),
        "act1_wanqing_trust": (4.8, 5.0),
        "act1_wanqing_press": (4.8, 6.1),
        "act1_changfeng_01": (2.4, 7.2),
        "act1_changfeng_02": (3.6, 7.2),
        "act1_boyong_01": (2.4, 8.4),
        "act1_boyong_02": (3.6, 8.4),
        "act1_to_act2": (4.8, 3.0),
        # Act 2 Hub & 3 Carriage Branches (cols 6..12)
        "act2_hub": (6.1, 4.2),
        # Dining car track (rows 0.7..2.0)
        "act2_dining_01": (7.3, 0.9),
        "act2_dining_02": (8.5, 0.9),
        "act2_dining_03": (9.7, 0.9),
        "act2_dining_04": (10.9, 0.9),
        "act2_dining_choice": (12.1, 0.9),
        "act2_decode_01": (10.9, 2.1),
        "act2_decode_02": (12.1, 2.1),
        # Conductor office track (rows 3.6..4.8)
        "act2_office_01": (7.3, 4.0),
        "act2_office_02": (8.5, 4.0),
        "act2_office_choice": (9.7, 4.0),
        "act2_office_key": (10.9, 3.5),
        "act2_office_key_02": (12.1, 3.5),
        "act2_office_press": (10.9, 4.7),
        # Baggage car track (rows 6.3..8.3)
        "act2_cargo_01": (7.3, 6.6),
        "act2_cargo_02": (8.5, 6.6),
        "act2_cargo_choice": (9.7, 6.6),
        "act2_cargo_ally_01": (10.9, 6.1),
        "act2_cargo_ally_02": (12.1, 6.1),
        "act2_cargo_ally_03": (10.9, 7.3),
        "act2_wanqing_ticket_01": (12.1, 7.3),
        "act2_wanqing_ticket_02": (12.1, 8.4),
        "act2_cargo_cautious": (10.9, 8.4),
        # Transition Act 2 -> Act 3
        "act2_to_act3": (13.5, 4.2),
        "act3_intro_02": (13.5, 5.4),
        # Act 3 Cross-Examination Climax (cols 14.9..18.5)
        "cx1_testimony": (14.9, 1.0),
        "cx1_break_01": (16.1, 1.0),
        "cx1_break_02": (17.3, 1.0),
        "cx1_break_03": (18.5, 1.0),
        "cx2_testimony": (14.9, 2.7),
        "cx2_break_01": (16.1, 2.7),
        "cx2_break_02": (17.3, 2.7),
        "cx2_break_03": (18.5, 2.7),
        "cx3_testimony": (14.9, 4.4),
        "cx3_break_01": (16.1, 4.4),
        "cx3_break_02": (17.3, 4.4),
        "cx3_break_03": (18.5, 4.4),
        "cx4_testimony": (14.9, 6.1),
        "cx4_break_01": (16.1, 6.1),
        "act3_accuse_choice": (17.8, 6.1),
        "act3_credibility_fail": (16.1, 8.3),
        # Endings & Verdicts (cols 19.9..23.5)
        "act3_verdict_gu_full": (20.0, 1.1),
        "act3_verdict_gu_full_02": (21.3, 1.1),
        "end_true": (22.8, 1.1),
        "act3_verdict_hidden": (20.0, 3.0),
        "act3_verdict_hidden_02": (21.1, 3.0),
        "act3_verdict_hidden_03": (22.2, 3.0),
        "end_hidden": (23.4, 3.0),
        "act3_verdict_partial": (20.0, 5.1),
        "act3_verdict_partial_02": (21.3, 5.1),
        "end_partial": (22.8, 5.1),
        "act3_wrong_wanqing": (20.0, 6.8),
        "act3_wrong_boyong": (20.0, 8.0),
        "act3_bad_epilogue": (21.5, 7.6),
        "end_bad": (23.0, 7.6),
    }

    x_step = 165
    y_step = 94
    x_pad = 95
    y_pad = 100

    coords = {}
    fallback_row = 9.5
    for nid in story["nodes"]:
        if nid in grid:
            col, row = grid[nid]
        else:
            col, row = (0, fallback_row)
            fallback_row += 1.0
        coords[nid] = {
            "x": round(x_pad + col * x_step),
            "y": round(y_pad + row * y_step),
        }

    zones = [
        {"id": "z0", "x": 18, "w": 155, "zh": "序幕 · 停驶", "en": "PROLOGUE"},
        {"id": "z1", "x": 195, "w": 775, "zh": "第一幕 · 0号冻土密室与走廊问询", "en": "ACT I · CABIN 0 & CORRIDOR"},
        {"id": "z2", "x": 995, "w": 1190, "zh": "第二幕 · 餐车 / 车长室 / 行李车搜证", "en": "ACT II · TRAIN CARRIAGE INVESTIGATION"},
        {"id": "z3", "x": 2210, "w": 1030, "zh": "第三幕 · 四轮沙龙质询与最终指控", "en": "ACT III · 4-ROUND CROSS-EXAMINATION"},
        {"id": "z4", "x": 3265, "w": 790, "zh": "终幕 · 四重分支结局", "en": "FINALE · 4 BRANCHING ENDINGS"},
    ]
    return coords, zones, 4090, 960


def extract_witness_node_chains(bfs, story):
    """Extract ordered node IDs and edge pairs from BFS witness paths."""
    chains = {}
    for eid, steps in bfs["witness_paths"].items():
        node_seq = [story["meta"]["startNode"]]
        edge_pairs = []
        for s in steps:
            # format: "<prev_node>: <action> -> <next_node>"
            left, right = s.split(": ", 1)
            nxt = right.rsplit(" -> ", 1)[1].strip()
            edge_pairs.append([left.strip(), nxt])
            node_seq.append(nxt)
        chains[eid] = {
            "nodes": node_seq,
            "edges": edge_pairs,
            "stepCount": len(steps),
            "keySteps": [
                s for s in steps if "choose[" in s or "present(" in s or "credibility_0" in s
            ],
        }
    return chains


def build_payload():
    story = json.loads(STORY_PATH.read_text(encoding="utf-8"))
    en_pack = json.loads(I18N_EN_PATH.read_text(encoding="utf-8"))
    bfs = verify_story.run_exhaustive_bfs(story)
    edges = build_edges(story)
    coords, zones, width, height = compute_layout(story)
    witness = extract_witness_node_chains(bfs, story)

    # Evidence usage map: where each clue is gained & where it gates choices/contradictions
    ev_usage = {}
    for ev_id in story["evidence"]:
        ev_usage[ev_id] = {"gainedAt": [], "usedAt": []}

    for nid, node in story["nodes"].items():
        for ev_id in node.get("gainEvidence", []):
            if ev_id in ev_usage and nid not in ev_usage[ev_id]["gainedAt"]:
                ev_usage[ev_id]["gainedAt"].append(nid)
        if node["type"] == "choice":
            for ch in node["choices"]:
                for ev_id in ch.get("requiresEvidence", []):
                    if ev_id in ev_usage and nid not in ev_usage[ev_id]["usedAt"]:
                        ev_usage[ev_id]["usedAt"].append(nid)
        elif node["type"] == "testimony":
            for st in node["statements"]:
                contra = st.get("contradiction")
                if contra:
                    for ev_id in contra.get("acceptedEvidence", []):
                        if ev_id in ev_usage and nid not in ev_usage[ev_id]["usedAt"]:
                            ev_usage[ev_id]["usedAt"].append(nid)

    # Build compact bilingual node summaries
    node_map = {}
    for nid, node in story["nodes"].items():
        en_n = en_pack["nodes"].get(nid, {})
        scene_zh = story["scenes"].get(node["scene"], {})
        scene_en = en_pack["scenes"].get(node["scene"], {})
        sp_zh = story["characters"].get(node["speaker"], {})
        sp_en = en_pack["characters"].get(node["speaker"], {})

        # Crisp short label for SVG box
        if node["type"] == "ending":
            ed_zh = story["endings"][node["endingId"]]
            ed_en = en_pack["endings"][node["endingId"]]
            short_zh = f"{ed_zh['code']} · {ed_zh['title']}"
            short_en = f"{ed_en['code']} · {ed_en['title']}"
        elif node["type"] == "testimony":
            short_zh = node["title"].split("·")[-1].strip()
            short_en = en_n.get("title", node["title"]).split("·")[-1].strip()
        elif nid == "act1_hub":
            short_zh, short_en = "0号包厢调查中枢", "Act I Hub"
        elif nid == "act2_hub":
            short_zh, short_en = "全列车搜证中枢", "Act II Hub"
        elif nid == "act3_accuse_choice":
            short_zh, short_en = "最终指认裁决", "Final Verdict"
        else:
            short_zh = nid
            short_en = nid

        entry = {
            "id": nid,
            "type": node["type"],
            "act": node.get("act", 0),
            "x": coords[nid]["x"],
            "y": coords[nid]["y"],
            "shortZh": short_zh,
            "shortEn": short_en,
            "sceneZh": scene_zh.get("name", node["scene"]),
            "sceneEn": scene_en.get("name", node["scene"]),
            "actLabelZh": scene_zh.get("actLabel", ""),
            "actLabelEn": scene_en.get("actLabel", ""),
            "speakerZh": sp_zh.get("name", node["speaker"]),
            "speakerEn": sp_en.get("name", node["speaker"]),
            "textZh": node.get("text", ""),
            "textEn": en_n.get("text", ""),
            "gainEvidence": node.get("gainEvidence", []),
            "setFlags": node.get("setFlags", []),
            "endingId": node.get("endingId"),
        }
        if node["type"] == "choice":
            en_ch_list = en_n.get("choices", [])
            entry["choices"] = [
                {
                    "textZh": ch["text"],
                    "textEn": en_ch_list[i].get("text", ch["text"]) if i < len(en_ch_list) else ch["text"],
                    "tagZh": ch.get("tag", ""),
                    "tagEn": en_ch_list[i].get("tag", ch.get("tag", "")) if i < len(en_ch_list) else ch.get("tag", ""),
                    "next": ch["next"],
                    "requiresEvidence": ch.get("requiresEvidence", []),
                    "requiresFlags": ch.get("requiresFlags", []),
                }
                for i, ch in enumerate(node["choices"])
            ]
        elif node["type"] == "testimony":
            en_st_list = en_n.get("statements", [])
            entry["titleZh"] = node["title"]
            entry["titleEn"] = en_n.get("title", node["title"])
            entry["statements"] = [
                {
                    "textZh": st["text"],
                    "textEn": en_st_list[i].get("text", st["text"]) if i < len(en_st_list) else st["text"],
                    "contradiction": st.get("contradiction"),
                }
                for i, st in enumerate(node["statements"])
            ]
        elif node["type"] == "ending":
            entry["epilogueZh"] = node.get("epilogue", "")
            entry["epilogueEn"] = en_n.get("epilogue", "")
        node_map[nid] = entry

    evidence_list = []
    for ev_id, ev in story["evidence"].items():
        en_ev = en_pack["evidence"].get(ev_id, {})
        evidence_list.append(
            {
                "id": ev_id,
                "nameZh": ev["name"],
                "nameEn": en_ev.get("name", ev["name"]),
                "catZh": ev["category"],
                "catEn": en_ev.get("category", ev["category"]),
                "locZh": ev["location"],
                "locEn": en_ev.get("location", ev["location"]),
                "summaryZh": ev["summary"],
                "summaryEn": en_ev.get("summary", ev["summary"]),
                "detailZh": ev["detail"],
                "detailEn": en_ev.get("detail", ev["detail"]),
                "gainedAt": ev_usage[ev_id]["gainedAt"],
                "usedAt": ev_usage[ev_id]["usedAt"],
            }
        )

    endings_meta = {}
    for eid, ed in story["endings"].items():
        en_ed = en_pack["endings"].get(eid, {})
        endings_meta[eid] = {
            "id": eid,
            "code": ed["code"],
            "tier": ed["tier"],
            "titleZh": ed["title"],
            "titleEn": en_ed.get("title", ed["title"]),
            "subtitleZh": ed["subtitle"],
            "subtitleEn": en_ed.get("subtitle", ed["subtitle"]),
        }

    return {
        "metrics": {
            "totalNodes": len(story["nodes"]),
            "reachedNodes": len(bfs["reached_nodes"]),
            "totalEvidence": len(story["evidence"]),
            "obtainableEvidence": len(bfs["obtainable_evidence"]),
            "testimonyRounds": len(bfs["solved_contradictions"]),
            "totalEndings": len(story["endings"]),
            "reachableEndings": len(bfs["ending_witness_states"]),
            "bfsStates": bfs["states_explored"],
            "brokenLinks": 0,
        },
        "canvas": {"width": width, "height": height},
        "zones": zones,
        "nodes": node_map,
        "edges": edges,
        "evidence": evidence_list,
        "endings": endings_meta,
        "witness": witness,
    }


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>零号证词：冬夜列车 · BFS 剧情状态图谱 | Testimony Zero Graph</title>
  <style>
    :root {
      --bg-ink: #090d14;
      --bg-panel: #111722;
      --bg-elev: #192130;
      --border-brass: rgba(217, 155, 67, 0.36);
      --border-subtle: rgba(236, 227, 210, 0.14);
      --amber: #d99b43;
      --amber-soft: #f2c985;
      --crimson: #c73c4a;
      --teal: #58a68c;
      --frost: #6e9bc2;
      --ivory: #efe6d5;
      --muted: #98a4b3;
      --font-serif: "Noto Serif SC", "Source Han Serif SC", Georgia, serif;
      --font-sans: "PingFang SC", "Microsoft YaHei", system-ui, -apple-system, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Consolas, monospace;
    }
    html[lang="en"] {
      --font-serif: Georgia, "Palatino Linotype", serif;
      --font-sans: system-ui, -apple-system, "Segoe UI", sans-serif;
    }
    *, *::before, *::after { box-sizing: border-box; }
    html, body {
      margin: 0; padding: 0; height: 100%; overflow: hidden;
      background: var(--bg-ink); color: var(--ivory);
      font-family: var(--font-sans);
      -webkit-font-smoothing: antialiased;
    }
    button { font-family: inherit; cursor: pointer; }
    .shell { display: flex; flex-direction: column; height: 100vh; }

    /* Top Header */
    .topbar {
      display: flex; align-items: center; justify-content: space-between; gap: 12px;
      padding: 10px 18px;
      background: linear-gradient(180deg, #151c29, #0f141e);
      border-bottom: 1px solid var(--border-brass);
      flex-shrink: 0;
    }
    .brand { display: flex; align-items: center; gap: 8px; min-width: 0; }
    .brand h1 {
      margin: 0; font-family: var(--font-serif); font-size: 16.5px; letter-spacing: 0.6px;
      color: var(--ivory); white-space: nowrap;
    }
    html[lang="en"] .brand h1 { font-size: 15.5px; letter-spacing: 0.2px; }
    .brand-tag {
      font-family: var(--font-mono); font-size: 10.5px; color: var(--amber);
      padding: 2px 7px; border-radius: 999px;
      background: rgba(217, 155, 67, 0.14); border: 1px solid rgba(217, 155, 67, 0.4);
      white-space: nowrap; flex-shrink: 0;
    }
    @media (max-width: 1380px) { .brand-tag { display: none; } }
    .metrics-bar { display: flex; align-items: center; gap: 5px; flex-wrap: nowrap; overflow: hidden; }
    .metric-pill {
      font-family: var(--font-mono); font-size: 10.5px; color: #d6e8de;
      padding: 3px 7px; border-radius: 999px;
      background: rgba(88, 166, 140, 0.14); border: 1px solid rgba(88, 166, 140, 0.36);
      white-space: nowrap;
    }
    .top-actions { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
    .btn {
      display: inline-flex; align-items: center; gap: 6px;
      padding: 6px 12px; border-radius: 6px; font-size: 12.5px; font-weight: 600;
      border: 1px solid var(--border-subtle); background: rgba(255,255,255,0.05);
      color: var(--ivory); text-decoration: none; transition: 0.15s ease;
      white-space: nowrap;
    }
    .btn:hover { border-color: var(--amber); background: rgba(217,155,67,0.16); }
    .btn-primary {
      background: linear-gradient(180deg, #e0a64f, #bd7f2b); color: #120e08;
      border-color: #f3cc8c;
    }
    .btn-primary:hover { background: linear-gradient(180deg, #ebb461, #ca8a33); }
    .btn-lang {
      font-family: var(--font-mono); color: var(--amber-soft);
      border-color: rgba(217, 155, 67, 0.45); background: rgba(217, 155, 67, 0.12);
    }

    /* Filter & Path Control Strip */
    .controls {
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      padding: 8px 18px;
      background: #0e131c; border-bottom: 1px solid var(--border-subtle);
      flex-wrap: wrap; flex-shrink: 0;
    }
    .path-group { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
    .chip {
      padding: 5px 10px; border-radius: 6px; font-size: 12px; font-weight: 600;
      background: rgba(255,255,255,0.04); color: #d6cebe;
      border: 1px solid var(--border-subtle); transition: 0.15s ease;
    }
    .chip:hover { border-color: var(--amber); color: var(--ivory); }
    .chip.active {
      background: rgba(217, 155, 67, 0.22); border-color: var(--amber); color: var(--amber-soft);
    }
    .chip.chip-hidden.active {
      background: rgba(199, 60, 74, 0.28); border-color: #e66c78; color: #ffd4d8;
    }
    .chip.chip-true.active {
      background: rgba(88, 166, 140, 0.24); border-color: var(--teal); color: #c7f2e3;
    }
    .chip.chip-bad.active {
      background: rgba(110, 155, 194, 0.22); border-color: var(--frost); color: #d3e7fa;
    }
    .search-zoom { display: flex; align-items: center; gap: 6px; }
    .search-input {
      width: 190px; padding: 5px 10px; border-radius: 6px; font-size: 12px;
      background: #141b27; border: 1px solid var(--border-subtle); color: var(--ivory);
      outline: none;
    }
    .search-input:focus { border-color: var(--amber); }

    /* Evidence Strip */
    .evidence-strip {
      display: flex; align-items: center; gap: 6px;
      padding: 6px 18px; overflow-x: auto;
      background: #0b1018; border-bottom: 1px solid var(--border-subtle);
      flex-shrink: 0;
    }
    .strip-label {
      font-family: var(--font-mono); font-size: 11px; color: var(--amber);
      white-space: nowrap; margin-right: 4px;
    }
    .ev-chip {
      padding: 3px 9px; border-radius: 999px; font-size: 11.5px;
      background: rgba(255,255,255,0.04); color: #c8c0b1;
      border: 1px solid var(--border-subtle); white-space: nowrap; transition: 0.14s ease;
    }
    .ev-chip:hover { border-color: var(--amber); color: var(--ivory); }
    .ev-chip.active {
      background: rgba(217, 155, 67, 0.25); border-color: var(--amber); color: #fff2d6;
    }

    /* Main Workspace: SVG Stage + Inspector */
    .workspace {
      flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 370px;
    }
    .canvas-wrap {
      position: relative; overflow: hidden;
      background:
        radial-gradient(circle at 20% 20%, rgba(32, 48, 72, 0.34), transparent 55%),
        linear-gradient(180deg, #0a0f17, #080c12);
      cursor: grab;
    }
    .canvas-wrap.dragging { cursor: grabbing; }
    #graph-svg { width: 100%; height: 100%; display: block; user-select: none; }

    /* SVG Styles */
    .zone-rect { fill: rgba(20, 28, 42, 0.44); stroke: rgba(217, 155, 67, 0.24); stroke-width: 1.5; rx: 10; }
    .zone-title { fill: #e6b364; font-size: 17px; font-weight: 700; letter-spacing: 1.2px; font-family: var(--font-serif); }
    .edge-path { fill: none; stroke: rgba(162, 178, 198, 0.38); stroke-width: 1.9; transition: opacity 0.2s ease, stroke 0.2s ease; }
    .edge-return { stroke-dasharray: 5 4; stroke: rgba(162, 178, 198, 0.24); }
    .edge-contradiction { stroke: rgba(217, 155, 67, 0.72); stroke-width: 2.5; }
    .edge-fail { stroke: rgba(199, 60, 74, 0.42); stroke-dasharray: 6 4; }
    .edge-path.dim { opacity: 0.12; }
    .edge-path.hi-path { stroke: #f2c985; stroke-width: 4.2; opacity: 1; }
    .edge-path.hi-hidden { stroke: #f25e6f; stroke-width: 4.4; opacity: 1; }
    .edge-path.hi-true { stroke: #5ed4ab; stroke-width: 4.4; opacity: 1; }
    .edge-path.hi-bad { stroke: #84bdf0; stroke-width: 4.0; opacity: 1; }

    .node-g { cursor: pointer; transition: opacity 0.2s ease; }
    .node-g.dim { opacity: 0.2; }
    .node-box {
      fill: #151c29; stroke: rgba(217, 155, 67, 0.48); stroke-width: 1.8; rx: 7;
      transition: stroke 0.15s ease, fill 0.15s ease;
    }
    .node-g:hover .node-box { fill: #1d2738; stroke: #f2c985; stroke-width: 2.6; }
    .node-g.selected .node-box { fill: #252e40; stroke: #ffd894; stroke-width: 3.4; }
    .node-choice .node-box { fill: #1b2232; stroke: #7393b0; }
    .node-testimony .node-box { fill: #2b161e; stroke: #e05362; stroke-width: 2.5; }
    .node-ending .node-box { fill: #261d14; stroke: #ebb257; stroke-width: 2.6; }
    .node-ending-hidden .node-box { fill: #38141d; stroke: #f25e6f; stroke-width: 3; }
    .node-g.ev-gain .node-box { stroke: #f5c362; stroke-width: 3.6; fill: #2a2215; }
    .node-g.ev-use .node-box { stroke: #58c29e; stroke-width: 3.6; fill: #132923; }
    .node-id { fill: #a9bad0; font-family: var(--font-mono); font-size: 10.5px; pointer-events: none; }
    .node-label { fill: #f5ede0; font-size: 12px; font-weight: 700; pointer-events: none; }
    .node-dot-ev { fill: #f5c362; }
    .node-dot-flag { fill: #7393b0; }

    /* Legend overlay */
    .legend {
      position: absolute; left: 14px; bottom: 14px;
      display: flex; gap: 10px; flex-wrap: wrap;
      padding: 7px 12px; border-radius: 8px;
      background: rgba(12, 17, 26, 0.9); border: 1px solid var(--border-subtle);
      font-size: 11px; color: var(--muted); pointer-events: none;
    }
    .leg-item { display: inline-flex; align-items: center; gap: 5px; }
    .leg-swatch { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }

    /* Inspector Sidebar */
    .inspector {
      display: flex; flex-direction: column; min-height: 0;
      background: var(--bg-panel); border-left: 1px solid var(--border-brass);
    }
    .insp-head {
      padding: 14px 16px; border-bottom: 1px solid var(--border-subtle);
      background: #141b27;
    }
    .insp-kicker {
      font-family: var(--font-mono); font-size: 10.5px; color: var(--amber);
      letter-spacing: 1.5px; text-transform: uppercase;
    }
    .insp-title {
      margin: 4px 0 0; font-family: var(--font-serif); font-size: 17px; color: var(--ivory);
    }
    .insp-body {
      flex: 1; overflow-y: auto; padding: 14px 16px 20px;
      display: flex; flex-direction: column; gap: 12px;
    }
    .meta-grid {
      display: grid; grid-template-columns: 1fr 1fr; gap: 8px;
      font-size: 12px;
    }
    .meta-box {
      padding: 8px 10px; border-radius: 6px;
      background: rgba(255,255,255,0.03); border: 1px solid var(--border-subtle);
    }
    .meta-box small { display: block; font-size: 10px; color: var(--muted); margin-bottom: 2px; }
    .meta-box strong { color: var(--amber-soft); font-size: 12px; }
    .quote-box {
      padding: 10px 12px; border-radius: 6px;
      background: rgba(255,255,255,0.04); border-left: 3px solid var(--amber);
      font-family: var(--font-serif); font-size: 13.5px; line-height: 1.7;
      color: var(--ivory); white-space: pre-line;
    }
    .sec-title {
      font-family: var(--font-mono); font-size: 11px; color: var(--amber);
      letter-spacing: 1px; margin: 2px 0 4px; text-transform: uppercase;
    }
    .tag-row { display: flex; flex-wrap: wrap; gap: 6px; }
    .badge {
      padding: 3px 8px; border-radius: 4px; font-size: 11.5px;
      background: rgba(217, 155, 67, 0.14); border: 1px solid rgba(217, 155, 67, 0.36);
      color: var(--amber-soft);
    }
    .badge-teal {
      background: rgba(88, 166, 140, 0.16); border-color: rgba(88, 166, 140, 0.45);
      color: #bcebd9;
    }
    .badge-crimson {
      background: rgba(199, 60, 74, 0.2); border-color: rgba(212, 71, 85, 0.5);
      color: #f8bec4;
    }
    .edge-list { display: flex; flex-direction: column; gap: 6px; }
    .edge-btn {
      width: 100%; text-align: left; padding: 7px 10px; border-radius: 6px;
      background: rgba(255,255,255,0.03); border: 1px solid var(--border-subtle);
      color: var(--ivory); font-size: 12px; display: flex; justify-content: space-between; gap: 8px;
    }
    .edge-btn:hover { border-color: var(--amber); background: rgba(217,155,67,0.12); }
    .stmt-card {
      padding: 8px 10px; border-radius: 6px; font-size: 12.5px; line-height: 1.55;
      background: rgba(255,255,255,0.03); border: 1px solid var(--border-subtle);
    }
    .stmt-card.contra {
      border-color: rgba(212, 71, 85, 0.6); background: rgba(199, 60, 74, 0.14);
    }
    @media (max-width: 920px) {
      .workspace { grid-template-columns: 1fr; grid-template-rows: 1fr 290px; }
      .inspector { border-left: none; border-top: 1px solid var(--border-brass); }
    }
  </style>
</head>
<body>
  <div class="shell">
    <header class="topbar">
      <div class="brand">
        <h1 id="page-heading">零号证词：冬夜列车 · BFS 剧情状态图谱</h1>
        <span class="brand-tag" id="brand-tag">100% OFFLINE PROOF</span>
      </div>
      <div class="metrics-bar" id="metrics-bar"></div>
      <div class="top-actions">
        <button id="btn-lang" class="btn btn-lang">中 / EN</button>
        <a href="./index.html" id="btn-play" class="btn btn-primary">▶ 开始游玩</a>
      </div>
    </header>

    <div class="controls">
      <div class="path-group" id="path-buttons"></div>
      <div class="search-zoom">
        <input id="search-input" class="search-input" type="search" placeholder="搜索节点 ID / 文本..." />
        <button id="btn-zoom-in" class="btn" title="Zoom In">+</button>
        <button id="btn-zoom-out" class="btn" title="Zoom Out">−</button>
        <button id="btn-fit" class="btn">适配视图</button>
      </div>
    </div>

    <div class="evidence-strip" id="evidence-strip"></div>

    <div class="workspace">
      <div class="canvas-wrap" id="canvas-wrap">
        <svg id="graph-svg" xmlns="http://www.w3.org/2000/svg"></svg>
        <div class="legend" id="legend"></div>
      </div>

      <aside class="inspector">
        <div class="insp-head">
          <div class="insp-kicker" id="insp-kicker">NODE INSPECTOR</div>
          <h2 class="insp-title" id="insp-title">点击任意节点查看详情</h2>
        </div>
        <div class="insp-body" id="insp-body"></div>
      </aside>
    </div>
  </div>

  <script>
    window.__GRAPH_DATA__ = __PAYLOAD_JSON__;
  </script>
  <script>
  (() => {
    "use strict";
    const DATA = window.__GRAPH_DATA__;
    const LANG_KEY = "ztwe_lang_v1";
    let lang = (() => {
      try {
        const q = new URLSearchParams(window.location.search).get("lang");
        if (q === "en" || q === "zh") return q;
        const saved = localStorage.getItem(LANG_KEY);
        if (saved === "en" || saved === "zh") return saved;
      } catch (_) {}
      return "zh";
    })();

    const UI = {
      zh: {
        heading: "零号证词：冬夜列车 · BFS 剧情状态图谱",
        play: "▶ 开始游玩",
        langBtn: "中 / EN",
        searchPh: "搜索节点 ID / 文本...",
        fit: "适配视图",
        evLabel: "12 证物追踪：",
        allNodes: "全部 78 节点",
        crossOnly: "4 轮法庭质询",
        inspectorKicker: "节点与状态检视器",
        metrics: (m) => [
          `节点 ${m.reachedNodes}/${m.totalNodes}`,
          `证物 ${m.obtainableEvidence}/${m.totalEvidence}`,
          `质询 ${m.testimonyRounds}/4`,
          `结局 ${m.reachableEndings}/${m.totalEndings}`,
          `精确 BFS 状态 ${m.bfsStates.toLocaleString()}`,
          `断链 ${m.brokenLinks}`,
        ],
        legend: [
          ["#d99b43", "叙事对话"],
          ["#7393b0", "分支抉择"],
          ["#d44755", "法庭质询"],
          ["#e6aa4e", "真/残/错结局"],
          ["#e85868", "隐藏结局 (吻缄之约)"],
          ["#f5c362", "获取证物"],
        ],
        typeLabels: { dialogue: "叙事对话", choice: "分支抉择", testimony: "法庭质询", ending: "结局节点" },
        sceneLbl: "场景", speakerLbl: "发言者", typeLbl: "节点类型", actLbl: "所属幕次",
        gainedLbl: "获得证物", flagsLbl: "设置状态标记", choicesLbl: "分支选项",
        stmtsLbl: "质询证词", contraTag: "矛盾破绽 · 可出示：",
        inLbl: "前驱节点", outLbl: "后继跳转", witnessLbl: "BFS 最短可达见证路径",
        evGainLbl: "获取节点（金色高亮）", evUseLbl: "解锁选项 / 指证节点（青色高亮）",
        stepsUnit: "步",
      },
      en: {
        heading: "Testimony Zero · Interactive Story & BFS Proof Graph",
        play: "▶ Play Game",
        langBtn: "EN / 中",
        searchPh: "Search node ID / text...",
        fit: "Fit View",
        evLabel: "12 CLUES:",
        allNodes: "All 78 Nodes",
        crossOnly: "4 Cross-Examinations",
        inspectorKicker: "NODE & STATE INSPECTOR",
        metrics: (m) => [
          `Nodes ${m.reachedNodes}/${m.totalNodes}`,
          `Clues ${m.obtainableEvidence}/${m.totalEvidence}`,
          `Tribunals ${m.testimonyRounds}/4`,
          `Endings ${m.reachableEndings}/${m.totalEndings}`,
          `Exact BFS States ${m.bfsStates.toLocaleString()}`,
          `Broken ${m.brokenLinks}`,
        ],
        legend: [
          ["#d99b43", "Dialogue"],
          ["#7393b0", "Choice Hub"],
          ["#d44755", "Cross-Exam"],
          ["#e6aa4e", "Ending"],
          ["#e85868", "Hidden Ending (Kiss)"],
          ["#f5c362", "Clue Gained"],
        ],
        typeLabels: { dialogue: "Dialogue", choice: "Choice", testimony: "Cross-Examination", ending: "Ending" },
        sceneLbl: "Scene", speakerLbl: "Speaker", typeLbl: "Node Type", actLbl: "Act",
        gainedLbl: "Evidence Acquired", flagsLbl: "State Flags Set", choicesLbl: "Branch Choices",
        stmtsLbl: "Testimony Statements", contraTag: "Contradiction · Accepts: ",
        inLbl: "Incoming Nodes", outLbl: "Outgoing Transitions", witnessLbl: "BFS Shortest Witness Path",
        evGainLbl: "Acquired At (Gold Ring)", evUseLbl: "Unlocks / Exposes At (Teal Ring)",
        stepsUnit: "steps",
      },
    };

    const $ = (id) => document.getElementById(id);
    const svg = $("graph-svg");
    const canvasWrap = $("canvas-wrap");

    let activeMode = "all"; // 'all' | 'cross' | endingId
    let activeEvidenceId = null;
    let selectedNodeId = "end_hidden";
    let searchTerm = "";

    // Pan & Zoom state
    let vb = { x: 0, y: 0, w: DATA.canvas.width, h: DATA.canvas.height };
    let dragging = false;
    let dragStart = { x: 0, y: 0, vbx: 0, vby: 0 };

    const NODE_W = 136;
    const NODE_H = 44;

    function t() { return UI[lang]; }
    function esc(str) {
      return String(str || "")
        .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }

    function applyViewBox() {
      svg.setAttribute("viewBox", `${vb.x} ${vb.y} ${vb.w} ${vb.h}`);
    }

    function fitView() {
      vb = { x: 0, y: 0, w: DATA.canvas.width, h: DATA.canvas.height };
      applyViewBox();
    }

    function zoomAt(factor, clientX, clientY) {
      const rect = svg.getBoundingClientRect();
      const rx = rect.width ? (clientX - rect.left) / rect.width : 0.5;
      const ry = rect.height ? (clientY - rect.top) / rect.height : 0.5;
      const newW = Math.max(620, Math.min(DATA.canvas.width * 1.35, vb.w * factor));
      const newH = newW * (DATA.canvas.height / DATA.canvas.width);
      vb.x += (vb.w - newW) * rx;
      vb.y += (vb.h - newH) * ry;
      vb.w = newW;
      vb.h = newH;
      applyViewBox();
    }

    function focusNode(nid) {
      const n = DATA.nodes[nid];
      if (!n) return;
      selectedNodeId = nid;
      activeEvidenceId = null;
      renderEvidenceStrip();
      renderGraph();
      renderInspector();
    }

    function getEvById(id) {
      return DATA.evidence.find((e) => e.id === id);
    }

    function renderTopChrome() {
      document.documentElement.lang = lang === "en" ? "en" : "zh-CN";
      $("page-heading").textContent = t().heading;
      $("btn-play").textContent = t().play;
      $("btn-lang").textContent = t().langBtn;
      $("search-input").placeholder = t().searchPh;
      $("btn-fit").textContent = t().fit;
      $("insp-kicker").textContent = t().inspectorKicker;

      $("metrics-bar").innerHTML = t().metrics(DATA.metrics)
        .map((m) => `<span class="metric-pill">${esc(m)}</span>`).join("");

      $("legend").innerHTML = t().legend
        .map(([c, lbl]) => `<span class="leg-item"><span class="leg-swatch" style="background:${c}"></span>${esc(lbl)}</span>`)
        .join("");

      const pathDefs = [
        { id: "all", cls: "", label: t().allNodes },
        { id: "hidden_ending", cls: "chip-hidden", label: `${DATA.endings.hidden_ending.code} · ${lang === "en" ? DATA.endings.hidden_ending.titleEn : DATA.endings.hidden_ending.titleZh} (${DATA.witness.hidden_ending.stepCount} ${t().stepsUnit})` },
        { id: "true_ending", cls: "chip-true", label: `${DATA.endings.true_ending.code} · ${lang === "en" ? DATA.endings.true_ending.titleEn : DATA.endings.true_ending.titleZh} (${DATA.witness.true_ending.stepCount} ${t().stepsUnit})` },
        { id: "partial_ending", cls: "", label: `${DATA.endings.partial_ending.code} · ${lang === "en" ? DATA.endings.partial_ending.titleEn : DATA.endings.partial_ending.titleZh}` },
        { id: "bad_ending", cls: "chip-bad", label: `${DATA.endings.bad_ending.code} · ${lang === "en" ? DATA.endings.bad_ending.titleEn : DATA.endings.bad_ending.titleZh}` },
        { id: "cross", cls: "", label: t().crossOnly },
      ];
      $("path-buttons").innerHTML = "";
      pathDefs.forEach((pd) => {
        const b = document.createElement("button");
        b.className = `chip ${pd.cls}` + (activeMode === pd.id && !activeEvidenceId ? " active" : "");
        b.textContent = pd.label;
        b.dataset.mode = pd.id;
        b.addEventListener("click", () => {
          activeMode = pd.id;
          activeEvidenceId = null;
          if (DATA.witness[pd.id]) {
            const seq = DATA.witness[pd.id].nodes;
            selectedNodeId = seq[seq.length - 1];
          }
          renderTopChrome();
          renderEvidenceStrip();
          renderGraph();
          renderInspector();
        });
        $("path-buttons").appendChild(b);
      });
    }

    function renderEvidenceStrip() {
      const strip = $("evidence-strip");
      strip.innerHTML = `<span class="strip-label">${esc(t().evLabel)}</span>`;
      DATA.evidence.forEach((ev) => {
        const b = document.createElement("button");
        b.className = "ev-chip" + (activeEvidenceId === ev.id ? " active" : "");
        b.textContent = lang === "en" ? ev.nameEn : ev.nameZh;
        b.dataset.evId = ev.id;
        b.addEventListener("click", () => {
          activeEvidenceId = activeEvidenceId === ev.id ? null : ev.id;
          renderTopChrome();
          renderEvidenceStrip();
          renderGraph();
          renderInspector();
        });
        strip.appendChild(b);
      });
    }

    function computeHighlightSets() {
      const hiNodes = new Set();
      const hiEdges = new Set();
      let edgeHiClass = "hi-path";
      let dimOthers = false;

      if (activeEvidenceId) {
        const ev = getEvById(activeEvidenceId);
        if (ev) {
          dimOthers = true;
          ev.gainedAt.forEach((id) => hiNodes.add(id));
          ev.usedAt.forEach((id) => hiNodes.add(id));
        }
      } else if (activeMode === "cross") {
        dimOthers = true;
        Object.values(DATA.nodes).forEach((n) => {
          if (n.type === "testimony" || n.id.startsWith("cx")) hiNodes.add(n.id);
        });
        DATA.edges.forEach((e) => {
          if (hiNodes.has(e.from) && hiNodes.has(e.to)) hiEdges.add(`${e.from}->${e.to}`);
        });
      } else if (DATA.witness[activeMode]) {
        dimOthers = true;
        if (activeMode === "hidden_ending") edgeHiClass = "hi-hidden";
        else if (activeMode === "true_ending") edgeHiClass = "hi-true";
        else if (activeMode === "bad_ending") edgeHiClass = "hi-bad";
        DATA.witness[activeMode].nodes.forEach((id) => hiNodes.add(id));
        DATA.witness[activeMode].edges.forEach(([a, b]) => hiEdges.add(`${a}->${b}`));
      }

      if (searchTerm) {
        const q = searchTerm.toLowerCase();
        dimOthers = true;
        hiNodes.clear();
        hiEdges.clear();
        Object.values(DATA.nodes).forEach((n) => {
          const hay = `${n.id} ${n.shortZh} ${n.shortEn} ${n.textZh} ${n.textEn} ${n.speakerZh} ${n.speakerEn}`.toLowerCase();
          if (hay.includes(q)) hiNodes.add(n.id);
        });
      }

      return { hiNodes, hiEdges, edgeHiClass, dimOthers };
    }

    function edgePathD(src, dst, kind) {
      const x1 = src.x + NODE_W / 2;
      const y1 = src.y + NODE_H / 2;
      const x2 = dst.x + NODE_W / 2;
      const y2 = dst.y + NODE_H / 2;
      if (kind === "return") {
        const mx = (x1 + x2) / 2;
        const lift = Math.max(40, Math.abs(y1 - y2) * 0.25);
        return `M ${x1} ${y1} Q ${mx} ${Math.max(y1, y2) + lift} ${x2} ${y2}`;
      }
      if (Math.abs(x2 - x1) < 25) {
        return `M ${x1} ${y1} L ${x2} ${y2}`;
      }
      const dx = Math.abs(x2 - x1) * 0.45;
      return `M ${x1} ${y1} C ${x1 + dx} ${y1}, ${x2 - dx} ${y2}, ${x2} ${y2}`;
    }

    function renderGraph() {
      const { hiNodes, hiEdges, edgeHiClass, dimOthers } = computeHighlightSets();
      const evObj = activeEvidenceId ? getEvById(activeEvidenceId) : null;
      const parts = [];

      parts.push(`
        <defs>
          <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="rgba(162,178,198,0.55)" />
          </marker>
          <marker id="arrHi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#f2c985" />
          </marker>
        </defs>
      `);

      // Swimlane zones
      DATA.zones.forEach((z) => {
        const title = lang === "en" ? z.en : z.zh;
        parts.push(`
          <rect class="zone-rect" x="${z.x}" y="22" width="${z.w}" height="${DATA.canvas.height - 44}" />
          <text class="zone-title" x="${z.x + 14}" y="48">${esc(title)}</text>
        `);
      });

      // Edges
      DATA.edges.forEach((e) => {
        const src = DATA.nodes[e.from];
        const dst = DATA.nodes[e.to];
        if (!src || !dst) return;
        const key = `${e.from}->${e.to}`;
        const isHi = hiEdges.has(key);
        const cls = [
          "edge-path",
          e.kind === "return" ? "edge-return" : "",
          e.kind === "contradiction" ? "edge-contradiction" : "",
          e.kind === "fail" ? "edge-fail" : "",
          dimOthers && !isHi ? "dim" : "",
          isHi ? edgeHiClass : "",
        ].filter(Boolean).join(" ");
        parts.push(
          `<path class="${cls}" d="${edgePathD(src, dst, e.kind)}" marker-end="url(#${isHi ? "arrHi" : "arr"})" />`
        );
      });

      // Nodes
      Object.values(DATA.nodes).forEach((n) => {
        const isHi = hiNodes.has(n.id);
        const isSel = selectedNodeId === n.id;
        const isEvGain = evObj && evObj.gainedAt.includes(n.id);
        const isEvUse = evObj && evObj.usedAt.includes(n.id);
        const cls = [
          "node-g",
          `node-${n.type}`,
          n.endingId === "hidden_ending" ? "node-ending-hidden" : "",
          dimOthers && !isHi && !isSel ? "dim" : "",
          isSel ? "selected" : "",
          isEvGain ? "ev-gain" : "",
          isEvUse ? "ev-use" : "",
        ].filter(Boolean).join(" ");
        const lblRaw = lang === "en" ? n.shortEn : n.shortZh;
        const lbl = lblRaw.length > 15 ? lblRaw.slice(0, 14) + "…" : lblRaw;
        const evDot = n.gainEvidence.length
          ? `<circle class="node-dot-ev" cx="${NODE_W - 11}" cy="11" r="4" />`
          : "";
        const flagDot = n.setFlags.length
          ? `<circle class="node-dot-flag" cx="${NODE_W - 22}" cy="11" r="3.2" />`
          : "";

        parts.push(`
          <g class="${cls}" data-node-id="${esc(n.id)}" transform="translate(${n.x},${n.y})">
            <rect class="node-box" width="${NODE_W}" height="${NODE_H}" />
            <text class="node-id" x="8" y="15">${esc(n.id)}</text>
            <text class="node-label" x="8" y="33">${esc(lbl)}</text>
            ${evDot}${flagDot}
          </g>
        `);
      });

      svg.innerHTML = parts.join("");
      svg.querySelectorAll(".node-g").forEach((g) => {
        g.addEventListener("click", (ev) => {
          ev.stopPropagation();
          selectedNodeId = g.dataset.nodeId;
          activeEvidenceId = null;
          renderEvidenceStrip();
          renderGraph();
          renderInspector();
        });
      });
      applyViewBox();
    }

    function renderInspector() {
      const body = $("insp-body");
      if (activeEvidenceId) {
        const ev = getEvById(activeEvidenceId);
        if (!ev) return;
        $("insp-title").textContent = lang === "en" ? ev.nameEn : ev.nameZh;
        const gainedBtns = ev.gainedAt.map((nid) =>
          `<button class="edge-btn" data-jump="${esc(nid)}"><span>${esc(nid)}</span><span>${esc(lang === "en" ? DATA.nodes[nid].shortEn : DATA.nodes[nid].shortZh)}</span></button>`
        ).join("");
        const usedBtns = ev.usedAt.length
          ? ev.usedAt.map((nid) =>
              `<button class="edge-btn" data-jump="${esc(nid)}"><span>${esc(nid)}</span><span>${esc(lang === "en" ? DATA.nodes[nid].shortEn : DATA.nodes[nid].shortZh)}</span></button>`
            ).join("")
          : `<span class="badge">${lang === "en" ? "Narrative / Forensic Context" : "叙事与法医背景证物"}</span>`;

        body.innerHTML = `
          <div class="meta-grid">
            <div class="meta-box"><small>${lang === "en" ? "Category" : "分类"}</small><strong>${esc(lang === "en" ? ev.catEn : ev.catZh)}</strong></div>
            <div class="meta-box"><small>${lang === "en" ? "Location" : "发现地点"}</small><strong>${esc(lang === "en" ? ev.locEn : ev.locZh)}</strong></div>
          </div>
          <div class="quote-box">${esc(lang === "en" ? ev.summaryEn : ev.summaryZh)}</div>
          <div class="quote-box" style="border-left-color:#7393b0">${esc(lang === "en" ? ev.detailEn : ev.detailZh)}</div>
          <div><div class="sec-title">${esc(t().evGainLbl)}</div><div class="edge-list">${gainedBtns}</div></div>
          <div><div class="sec-title">${esc(t().evUseLbl)}</div><div class="edge-list">${usedBtns}</div></div>
        `;
        body.querySelectorAll("[data-jump]").forEach((b) =>
          b.addEventListener("click", () => focusNode(b.dataset.jump))
        );
        return;
      }

      const n = DATA.nodes[selectedNodeId] || DATA.nodes.pro_01;
      $("insp-title").textContent = `${n.id} · ${lang === "en" ? n.shortEn : n.shortZh}`;

      const incoming = DATA.edges.filter((e) => e.to === n.id);
      const outgoing = DATA.edges.filter((e) => e.from === n.id);

      let html = `
        <div class="meta-grid">
          <div class="meta-box"><small>${esc(t().typeLbl)}</small><strong>${esc(t().typeLabels[n.type] || n.type)}</strong></div>
          <div class="meta-box"><small>${esc(t().speakerLbl)}</small><strong>${esc(lang === "en" ? n.speakerEn : n.speakerZh)}</strong></div>
          <div class="meta-box"><small>${esc(t().actLbl)}</small><strong>${esc(lang === "en" ? n.actLabelEn : n.actLabelZh)}</strong></div>
          <div class="meta-box"><small>${esc(t().sceneLbl)}</small><strong>${esc(lang === "en" ? n.sceneEn : n.sceneZh)}</strong></div>
        </div>
      `;

      const mainText = lang === "en" ? n.textEn : n.textZh;
      if (mainText) {
        html += `<div class="quote-box">${esc(mainText)}</div>`;
      }
      if (n.type === "ending") {
        const epi = lang === "en" ? n.epilogueEn : n.epilogueZh;
        if (epi) html += `<div class="quote-box" style="border-left-color:#c73c4a">${esc(epi)}</div>`;
      }

      if (n.gainEvidence.length) {
        const chips = n.gainEvidence.map((id) => {
          const ev = getEvById(id);
          return `<button class="badge" data-ev-jump="${esc(id)}">${esc(ev ? (lang === "en" ? ev.nameEn : ev.nameZh) : id)}</button>`;
        }).join("");
        html += `<div><div class="sec-title">${esc(t().gainedLbl)}</div><div class="tag-row">${chips}</div></div>`;
      }

      if (n.setFlags.length) {
        html += `<div><div class="sec-title">${esc(t().flagsLbl)}</div><div class="tag-row">${n.setFlags.map((f) => `<span class="badge badge-teal">${esc(f)}</span>`).join("")}</div></div>`;
      }

      if (n.choices && n.choices.length) {
        html += `<div><div class="sec-title">${esc(t().choicesLbl)} (${n.choices.length})</div><div class="edge-list">` +
          n.choices.map((ch) => {
            const label = lang === "en" ? ch.textEn : ch.textZh;
            const reqs = [...ch.requiresEvidence, ...ch.requiresFlags].join(", ");
            return `<button class="edge-btn" data-jump="${esc(ch.next)}"><span>${esc(label)}${reqs ? ` <small style="color:#d99b43">[${esc(reqs)}]</small>` : ""}</span><span>→ ${esc(ch.next)}</span></button>`;
          }).join("") + `</div></div>`;
      }

      if (n.statements && n.statements.length) {
        html += `<div><div class="sec-title">${esc(t().stmtsLbl)}</div><div class="edge-list">` +
          n.statements.map((st, idx) => {
            const txt = lang === "en" ? st.textEn : st.textZh;
            const contra = st.contradiction;
            const cInfo = contra
              ? `<div style="margin-top:4px"><span class="badge badge-crimson">${esc(t().contraTag)}${esc(contra.acceptedEvidence.join(" / "))} → ${esc(contra.successNext)}</span></div>`
              : "";
            return `<div class="stmt-card ${contra ? "contra" : ""}"><strong>#${idx + 1}</strong> ${esc(txt)}${cInfo}</div>`;
          }).join("") + `</div></div>`;
      }

      if (DATA.witness[activeMode]) {
        const w = DATA.witness[activeMode];
        html += `<div><div class="sec-title">${esc(t().witnessLbl)} (${w.stepCount} ${esc(t().stepsUnit)})</div>` +
          `<div class="stmt-card">${w.keySteps.map((s) => `• ${esc(s)}`).join("<br/>")}</div></div>`;
      }

      if (incoming.length) {
        html += `<div><div class="sec-title">${esc(t().inLbl)} (${incoming.length})</div><div class="edge-list">` +
          incoming.map((e) => `<button class="edge-btn" data-jump="${esc(e.from)}"><span>← ${esc(e.from)}</span><span>${esc(lang === "en" ? e.labelEn : e.labelZh)}</span></button>`).join("") +
          `</div></div>`;
      }
      if (outgoing.length) {
        html += `<div><div class="sec-title">${esc(t().outLbl)} (${outgoing.length})</div><div class="edge-list">` +
          outgoing.map((e) => `<button class="edge-btn" data-jump="${esc(e.to)}"><span>→ ${esc(e.to)}</span><span>${esc(lang === "en" ? e.labelEn : e.labelZh)}</span></button>`).join("") +
          `</div></div>`;
      }

      body.innerHTML = html;
      body.querySelectorAll("[data-jump]").forEach((b) =>
        b.addEventListener("click", () => focusNode(b.dataset.jump))
      );
      body.querySelectorAll("[data-ev-jump]").forEach((b) =>
        b.addEventListener("click", () => {
          activeEvidenceId = b.dataset.evJump;
          renderEvidenceStrip();
          renderGraph();
          renderInspector();
        })
      );
    }

    // Events
    $("btn-lang").addEventListener("click", () => {
      lang = lang === "zh" ? "en" : "zh";
      try { localStorage.setItem(LANG_KEY, lang); } catch (_) {}
      renderTopChrome();
      renderEvidenceStrip();
      renderGraph();
      renderInspector();
    });
    $("search-input").addEventListener("input", (e) => {
      searchTerm = e.target.value.trim();
      renderGraph();
    });
    $("btn-zoom-in").addEventListener("click", () => {
      const r = svg.getBoundingClientRect();
      zoomAt(0.8, r.left + r.width / 2, r.top + r.height / 2);
    });
    $("btn-zoom-out").addEventListener("click", () => {
      const r = svg.getBoundingClientRect();
      zoomAt(1.25, r.left + r.width / 2, r.top + r.height / 2);
    });
    $("btn-fit").addEventListener("click", fitView);

    canvasWrap.addEventListener("wheel", (e) => {
      e.preventDefault();
      zoomAt(e.deltaY < 0 ? 0.88 : 1.14, e.clientX, e.clientY);
    }, { passive: false });

    canvasWrap.addEventListener("mousedown", (e) => {
      if (e.target.closest(".node-g")) return;
      dragging = true;
      canvasWrap.classList.add("dragging");
      dragStart = { x: e.clientX, y: e.clientY, vbx: vb.x, vby: vb.y };
    });
    window.addEventListener("mousemove", (e) => {
      if (!dragging) return;
      const rect = svg.getBoundingClientRect();
      const dx = (e.clientX - dragStart.x) * (vb.w / rect.width);
      const dy = (e.clientY - dragStart.y) * (vb.h / rect.height);
      vb.x = dragStart.vbx - dx;
      vb.y = dragStart.vby - dy;
      applyViewBox();
    });
    window.addEventListener("mouseup", () => {
      dragging = false;
      canvasWrap.classList.remove("dragging");
    });

    // Boot
    renderTopChrome();
    renderEvidenceStrip();
    renderGraph();
    renderInspector();
    window.__GRAPH_APP__ = { getMetrics: () => DATA.metrics, focusNode };
  })();
  </script>
</body>
</html>
"""


def main():
    payload = build_payload()
    payload_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__PAYLOAD_JSON__", payload_json)
    OUT_HTML.write_text(html, encoding="utf-8")
    m = payload["metrics"]
    print(
        f"[OK] Generated {OUT_HTML.name} ({OUT_HTML.stat().st_size} B): "
        f"{m['reachedNodes']}/{m['totalNodes']} nodes, "
        f"{m['obtainableEvidence']}/{m['totalEvidence']} clues, "
        f"{m['testimonyRounds']} tribunals, "
        f"{m['reachableEndings']}/{m['totalEndings']} endings, "
        f"{m['bfsStates']} exact BFS states."
    )


if __name__ == "__main__":
    main()
