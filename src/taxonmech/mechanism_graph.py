"""Deterministic, dependency-free SVG diagrams for record mechanism graphs.

SVG is emitted during the site build, including for asynchronously loaded record
fragments. No browser library, network request or JavaScript is needed. Tables
remain the complete, accessible evidence view. The layout never infers edges.
"""

from __future__ import annotations

import json
import textwrap
from collections import Counter
from hashlib import sha256
from html import escape

from markupsafe import Markup

# The published figures are keyed to the exact reviewed graph content.
PUBLISHED = {
    ("NCBITaxon:562", "lactose_catabolism"):
        "38aa85d0de51f62dbb07ede10708ce5e31b61ee6c7ae5d07f41f4624e0fcf48a",
    ("NCBITaxon:2190", "hydrogenotrophic_methanogenesis"):
        "efee50e038c7cd00feb82e09a47beae2c45fc711bea09e7823b55952364796e0",
    ("NCBITaxon:83333", "lactose_catabolism"):
        "b90e2cd36e121d3e051e60b37159f26fb0226ebda0e4445e259b843ec8f05c01",
    ("NCBITaxon:243232", "hydrogenotrophic_methanogenesis"):
        "216e0e0fa20f8c34ecaa2cca3761327044748c6bedb4f2ef62d8ff4924ee74bc",
    ("NCBITaxon:511145", "lactose_catabolism"):
        "6b938b2976ccf537d81339ce2ab9b22ebd30a9dde78d76a83954f067c8472ca7",
}


def graph_digest(graph: dict) -> str:
    serialized = json.dumps(graph, sort_keys=True, ensure_ascii=False, default=str)
    return sha256(serialized.encode()).hexdigest()


def published_graph(graph: dict, record_id: str, instance: int) -> Markup:
    key = (record_id, graph.get("graph_id"))
    if key not in PUBLISHED or graph_digest(graph) != PUBLISHED[key]:
        return Markup("")
    return graph_svg(graph, instance) + Markup("\n")


def graph_svg(graph: dict, instance: str = "graph") -> Markup:
    """Render every supplied node and directed edge, including cycles/isolates.

    Each relationship gets a separate lane beside the nodes. The number on
    the lane identifies its predicate and its row in the adjacent evidence table.
    """
    nodes = {str(n["node_id"]): dict(n) for n in (graph.get("nodes") or [])}
    edges = graph.get("edges") or []
    if not nodes and not edges:
        return Markup('<p class="graph-empty">No graph nodes or edges recorded.</p>')
    for edge in edges:
        for key in ("subject", "object"):
            node_id = str(edge[key])
            nodes.setdefault(
                node_id, {"node_id": node_id, "label": node_id, "node_type": "UNRESOLVED", "unresolved": True}
            )
    uid = (
        "graph-"
        + sha256((str(instance) + json.dumps(graph, sort_keys=True, default=str)).encode()).hexdigest()[:16]
    )
    title = str(graph.get("title") or graph.get("graph_id") or "Mechanism graph")
    # Distinct attachment points keep both ends of a self-loop and repeated
    # relationships visible. All line segments stay to the right of the boxes.
    degree = Counter(str(edge[end]) for edge in edges for end in ("subject", "object"))
    used_ports = Counter()
    lines = {key: textwrap.wrap(str(n.get("label") or key), 17) or [key] for key, n in nodes.items()}
    types = {key: textwrap.wrap(str(n.get('node_type') or 'NODE'), 21) or ['NODE']
             for key, n in nodes.items()}
    box_x, box_w = 16, 236
    right = box_x + box_w
    boxes = {}
    next_y = 34
    for key, wrapped in lines.items():
        box_h = max(64, 20 + len(types[key]) * 14 + len(wrapped) * 17, (degree[key] + 1) * 10)
        boxes[key] = (next_y, box_h)
        next_y += box_h + 16

    def port(key):
        used_ports[key] += 1
        y, height = boxes[key]
        return y + height * used_ports[key] // (degree[key] + 1)

    lane_step = max(30, len(str(len(edges))) * 9 + 14)
    key_x = right + len(edges) * lane_step + 35
    predicates = [textwrap.wrap(str(edge.get("predicate") or "related to"), 17) or ['related to']
                  for edge in edges]
    key_height = sum(max(1, len(wrapped)) * 18 + 8 for wrapped in predicates)
    height = max(next_y, 54 + key_height)
    width = key_x + 278 if edges else right + 16
    out = [
        '<figure class="mechanism-diagram" style="margin:1rem 0">',
        "<figcaption>Arrows run from subject to object. Each arrow number matches a predicate "
        "in the diagram and a row in the evidence table below.</figcaption>",
        f'<input type="checkbox" id="{uid}-scale"/>'
        f'<label for="{uid}-scale"> Show at full size (scroll to explore)</label>',
        f"<style>#{uid}-scale:checked ~ div svg {{width:{width}px;height:{height}px;max-width:none}}"
        ".mechanism-diagram + table tbody{counter-reset:graph-edge}"
        ".mechanism-diagram + table tbody tr{counter-increment:graph-edge}"
        '.mechanism-diagram + table tbody td:first-child::before{content:counter(graph-edge) ". ";'
        "font-weight:600}</style>",
        f'<div tabindex="0" role="region" aria-label="{escape(title, quote=True)} — scrollable diagram" '
        'style="overflow:auto;max-height:75vh;border:1px solid #94a3b8;'
        'border-radius:8px;background:#f8fafc">',
        f'<svg xmlns="http://www.w3.org/2000/svg" class="mechanism-svg" role="group" '
        f'aria-labelledby="{uid}-title" aria-describedby="{uid}-desc" '
        f'width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        'style="display:block;font:13px system-ui,sans-serif;color:#172033">',
        f'<title id="{uid}-title">{escape(title)}</title>',
        f'<desc id="{uid}-desc">{len(nodes)} nodes and {len(edges)} directed relationships. '
        "Node identifiers and groundings follow the diagram. "
        "The adjacent table gives each relationship and its evidence.</desc>",
        f'<defs><marker id="{uid}-arrow" markerWidth="10" markerHeight="8" '
        'refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
        '<path d="M0,0 L10,4 L0,8 Z" fill="#475569"/></marker></defs>',
        "<style>.mechanism-svg{max-width:100%;height:auto}.mechanism-svg .graph-node:focus rect,"
        ".mechanism-svg .graph-node:hover rect"
        "{stroke:#0369a1;stroke-width:3}.mechanism-svg .graph-edge:focus path,"
        ".mechanism-svg .graph-edge:hover path{stroke:#0369a1;stroke-width:3}</style>",
    ]
    if edges:
        out.append(f'<text x="{key_x}" y="24" font-weight="600">Directed relationships</text>')
    key_y = 47
    for index, edge in enumerate(edges, 1):
        a, b = str(edge["subject"]), str(edge["object"])
        sy, ty = port(a), port(b)
        lane = right + index * lane_step
        path = f"M{right},{sy} H{lane} V{ty} H{right}"
        predicate = str(edge.get("predicate") or "related to")
        evidence = ", ".join(str(e['reference']) for e in (edge.get('evidence') or [])
                             if isinstance(e, dict) and e.get('reference'))
        details = f"{index}. {nodes[a].get('label') or a} — {predicate} → {nodes[b].get('label') or b}"
        if evidence:
            details += "; Evidence: " + evidence
        out += [
            f'<g class="graph-edge" tabindex="0" role="group" aria-label="{escape(details, quote=True)}" '
            f'data-subject="{escape(a, quote=True)}" data-object="{escape(b, quote=True)}">',
            f'<title>{escape(details)}</title><path d="{path}" fill="none" stroke="#475569" '
            f'stroke-width="1.7" marker-end="url(#{uid}-arrow)"/>',
            f'<text x="{lane}" y="{(sy + ty) // 2 + 4}" text-anchor="middle" fill="#334155" '
            'style="paint-order:stroke;stroke:#f8fafc;stroke-width:4;stroke-linejoin:round">'
            f"{index}</text>",
            f'<text x="{key_x}" y="{key_y}" fill="#334155">{index}.</text>',
        ]
        for line in predicates[index - 1]:
            out.append(f'<text class="edge-predicate" x="{key_x + 28}" y="{key_y}">{escape(line)}</text>')
            key_y += 18
        key_y += 8
        out.append('</g>')
    node_details = []
    for key, node in nodes.items():
        x = box_x
        y, box_h = boxes[key]
        node_type = str(node.get("node_type") or "NODE")
        label = str(node.get("label") or key)
        detail = f"{label} ({node_type}), {key}"
        entry = f'<strong>{escape(label)}</strong> · {escape(node_type)} · <code>{escape(key)}</code>'
        if node.get("grounding"):
            detail += ", " + str(node["grounding"])
            entry += f' · Grounding <code>{escape(str(node["grounding"]))}</code>'
        node_details.append(f'<li>{entry}</li>')
        dash = ' stroke-dasharray="5 3"' if node.get("unresolved") else ""
        out += [
            f'<g class="graph-node" tabindex="0" role="group" aria-label="{escape(detail, quote=True)}" '
            f'data-node-id="{escape(key, quote=True)}"><title>{escape(detail)}</title>',
            f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="8" '
            f'fill="#e0f2fe" stroke="#0369a1"{dash}/>',
        ]
        for i, line in enumerate(types[key]):
            out.append(f'<text x="{x + 12}" y="{y + 17 + 14 * i}" fill="#075985" font-size="10">'
                       f'{escape(line)}</text>')
        label_y = y + 23 + 14 * len(types[key])
        for i, line in enumerate(lines[key]):
            out.append(f'<text x="{x + 12}" y="{label_y + i * 17}" fill="#172033">{escape(line)}</text>')
        out.append("</g>")
    out.append('</svg></div><details class="graph-node-details">'
               '<summary>Node identifiers and groundings</summary>')
    out.append('<ul>' + ''.join(node_details) + '</ul></details></figure>')
    return Markup("\n".join(out))
