"""Exercise SVG integrity and safety independently of the record corpus."""

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml

from taxonmech.mechanism_graph import PUBLISHED, graph_digest, graph_svg

NS = {"s": "http://www.w3.org/2000/svg"}


def svg(graph, instance="one"):
    html = str(graph_svg(graph, instance))
    return ET.fromstring(html[html.index("<svg ") : html.index("</svg>") + 6])


def test_cycles_parallel_edges_isolated_and_unresolved_nodes_are_visible():
    graph = {
        "title": "Mechanism",
        "nodes": [
            {"node_id": "a", "label": "Source"},
            {"node_id": "b", "label": "Target"},
            {"node_id": "alone", "label": "Isolated"},
        ],
        "edges": [
            {"subject": "a", "object": "b", "predicate": "activates"},
            {"subject": "a", "object": "b", "predicate": "binds"},
            {"subject": "b", "object": "a", "predicate": "feedback"},
            {"subject": "b", "object": "b", "predicate": "self"},
            {"subject": "b", "object": "missing", "predicate": "causes"},
        ],
    }
    root = svg(graph)
    nodes = root.findall('.//s:g[@class="graph-node"]', NS)
    edges = root.findall('.//s:g[@class="graph-edge"]', NS)
    assert {n.attrib["data-node-id"] for n in nodes} == {"a", "b", "alone", "missing"}
    assert len(edges) == 5
    assert len({e.find("s:path", NS).attrib["d"] for e in edges}) == 5
    assert all(e.find("s:path", NS).attrib.get("marker-end") for e in edges)
    assert "UNRESOLVED" in "".join(root.itertext())
    assert graph["nodes"][-1]["node_id"] == "alone"  # source remains untouched


def test_labels_evidence_and_ids_are_escaped_and_keyboard_accessible():
    attack = '<script>alert("x")</script> & "quoted"'
    graph = {
        "title": attack,
        "nodes": [{"node_id": attack, "label": attack}],
        "edges": [
            {
                "subject": attack,
                "object": attack,
                "predicate": attack,
                "evidence": [{"reference": "PMID:123"}],
            }
        ],
    }
    root = svg(graph)
    assert root.find(".//s:script", NS) is None
    assert attack in "".join(root.itertext())
    assert "PMID:123" in "".join(root.itertext())
    assert all(g.attrib["tabindex"] == "0" for g in root.findall(".//s:g", NS))
    assert root.attrib["aria-labelledby"]


def test_multiple_graphs_have_distinct_markers_and_deterministic_output():
    graph = {"nodes": [{"node_id": "a", "label": "A"}], "edges": []}
    one, two = svg(graph, "one"), svg(graph, "two")
    assert one.find(".//s:marker", NS).attrib["id"] != two.find(".//s:marker", NS).attrib["id"]
    assert str(graph_svg(graph, "one")) == str(graph_svg(graph, "one"))
    assert "<svg" not in str(graph_svg({}))


@pytest.mark.parametrize('node_ids,pairs', [
    ('STUABC', ['SA', 'AB', 'BC', 'TU', 'UC']),
    ('ABCD', ['AC', 'AD', 'BC', 'BD']),
    ('A', ['AA', 'AA', 'AA']),
])
def test_directed_lanes_avoid_boxes_and_predicates_stay_separate(node_ids, pairs):
    root = svg({'nodes': [{'node_id': n} for n in node_ids],
                'edges': [{'subject': a, 'object': b, 'predicate': f'predicate {i}'}
                          for i, (a, b) in enumerate(pairs)]})
    width, height = map(int, root.attrib['viewBox'].split()[2:])
    boxes = {}
    for node in root.findall('.//s:g[@class="graph-node"]', NS):
        box = node.find('s:rect', NS)
        boxes[node.attrib['data-node-id']] = tuple(int(box.attrib[attr])
                                                  for attr in ('x', 'y', 'width', 'height'))
    right = max(x + w for x, _, w, _ in boxes.values())
    previous_label_y = 0
    lanes = set()
    for edge, (a, b) in zip(root.findall('.//s:g[@class="graph-edge"]', NS), pairs, strict=True):
        path = edge.find('s:path', NS).attrib['d']
        start, sy, lane, ty, end = map(int, re.fullmatch(r'M(\d+),(\d+) H(\d+) V(\d+) H(\d+)', path).groups())
        assert start == end == right < lane < width and lane not in lanes
        lanes.add(lane)
        assert boxes[a][1] < sy < boxes[a][1] + boxes[a][3]
        assert boxes[b][1] < ty < boxes[b][1] + boxes[b][3]
        assert sy != ty
        label = edge.find('s:text[@class="edge-predicate"]', NS)
        label_y = int(label.attrib['y'])
        assert previous_label_y + 16 < label_y < height
        assert lane < int(label.attrib['x']) < width
        previous_label_y = label_y


@pytest.mark.parametrize('taxon,path,graph_id', [
    ('562', 'bacteria/escherichia_coli', 'lactose_catabolism'),
    ('83333', 'bacteria/escherichia_coli_k_12', 'lactose_catabolism'),
    ('511145', 'bacteria/escherichia_coli_str_k_12_substr_mg1655', 'lactose_catabolism'),
    ('2190', 'archaea/methanocaldococcus_jannaschii', 'hydrogenotrophic_methanogenesis'),
    ('243232', 'archaea/methanocaldococcus_jannaschii_dsm_2661', 'hydrogenotrophic_methanogenesis'),
])
def test_reviewed_record_keeps_its_figure_beside_its_evidence(taxon, path, graph_id):
    from scripts.render_pages import REPO_ROOT, taxon_payload, template_environment

    record = REPO_ROOT / 'data/taxa' / f'{path}.yaml'
    with record.open() as stream:
        doc = yaml.load(stream, Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
    assert doc['identifier'] == f'NCBITaxon:{taxon}'
    html = taxon_payload(template_environment(), record, doc)['html']
    section = html.split(f'<h3 id="causal_graphs-{graph_id}">', 1)[1].split('<h3', 1)[0].split('<h2', 1)[0]
    assert section.count('<figure class="mechanism-diagram"') == 1
    assert re.search(r'</figure>\s*<table><thead><tr><th>Subject</th>', section)
    assert '<summary>Node identifiers and groundings</summary>' in section


def test_node_disclosure_includes_grounded_isolated_nodes():
    html = str(graph_svg({'nodes': [{'node_id': 'isolated', 'label': 'Example <node>',
                                    'node_type': 'TEST', 'grounding': 'EXAMPLE:12'}], 'edges': []}))
    details = html.partition('<details class="graph-node-details">')[2]
    assert '<strong>Example &lt;node&gt;</strong> · TEST · <code>isolated</code>' in details
    assert 'Grounding <code>EXAMPLE:12</code>' in details


def test_nullable_labels_evidence_and_accessible_names():
    root = svg({'title': 'Example', 'nodes': [{'node_id': 'a', 'label': None}, {'node_id': 'b'}],
                'edges': [{'subject': 'a', 'object': 'b', 'predicate': 'feeds', 'evidence': None},
                          {'subject': 'b', 'object': 'a', 'evidence': [{'reference': None}, {},
                                                                       {'reference': 'SOURCE:1'}]}]})
    assert root.attrib['role'] == 'group'
    assert root.find('s:title', NS).attrib['id'] == root.attrib['aria-labelledby']
    assert root.find('s:desc', NS).attrib['id'] == root.attrib['aria-describedby']
    descriptions = [g.attrib['aria-label'] for g in root.findall('.//s:g[@class="graph-edge"]', NS)]
    assert descriptions == ['1. a — feeds → b', '2. b — related to → a; Evidence: SOURCE:1']


def test_updater_refreshes_only_reviewed_figures_and_matches_template_escaping(tmp_path, monkeypatch):
    import gzip
    import json

    from markupsafe import escape

    from scripts.adhoc.refresh_record_diagrams import TABLE, refresh
    from scripts.render_pages import published_graph, template_environment
    from taxonmech.mechanism_graph import published_graph as shared_renderer

    assert template_environment().filters['published_graph'] is published_graph is shared_renderer
    graph = {'graph_id': 'one"\'', 'nodes': [{'node_id': 'a'}], 'edges': []}
    slug = 'example'
    monkeypatch.setitem(PUBLISHED, (slug, graph['graph_id']), graph_digest(graph))
    other = {'graph_id': 'other', 'nodes': [{'node_id': 'b'}], 'edges': []}
    record = {'identifier': slug, 'causal_graphs': [graph, other]}
    section = f'<h3 id="causal_graphs-{escape(graph["graph_id"])}">One</h3>'
    table = TABLE + '</tr></thead><tbody></tbody></table>'
    original = section + table + '<h3 id="causal_graphs-other">Other</h3>' + table
    old = '<figure class="mechanism-diagram">Obsolete</figure>\n'
    path = tmp_path / '0000.json.gz'
    previous = {slug: {'html': section + old + original[len(section):]}}
    path.write_bytes(gzip.compress(json.dumps(previous).encode()))
    refresh(path, [record], True)
    first = path.read_bytes()
    refreshed = json.loads(gzip.decompress(first))[slug]['html']
    figure = str(shared_renderer(graph, slug, 1))
    assert figure and refreshed == section + figure + original[len(section):]
    refresh(path, [record], True)
    assert path.read_bytes() == first
    monkeypatch.delitem(PUBLISHED, (slug, graph['graph_id']))
    refresh(path, [record], True)
    assert json.loads(gzip.decompress(path.read_bytes()))[slug]['html'] == original


def test_release_check_ties_figure_to_its_own_evidence_table():
    from scripts.adhoc.refresh_record_diagrams import TABLE
    from scripts.adhoc.verify_record_diagram_release import remove_verified_figure

    heading = '<h3 id="causal_graphs-one">Example</h3>'
    table = TABLE + '</tr></thead><tbody></tbody></table>'
    figure = '<figure>Diagram</figure>\n'
    assert remove_verified_figure(heading + figure + table, figure, 'one', 'example') == heading + table
    for displaced in [heading + table, heading + table + figure, heading + figure * 2 + table]:
        with pytest.raises(ValueError, match='immediately before'):
            remove_verified_figure(displaced, figure, 'one', 'example')


def test_served_shard_checks_evidence_independently_of_gzip_encoding(tmp_path):
    import gzip

    from scripts.adhoc.verify_record_diagram_release import check_served_shard

    evidence = b'{"example":{"html":"<td>observed relationship</td>"}}\n'
    path = tmp_path / '0001.json.gz'
    path.write_bytes(gzip.compress(evidence, mtime=0))
    check_served_shard(gzip.compress(evidence, mtime=1), path)
    with pytest.raises(ValueError, match='served shard differs'):
        check_served_shard(gzip.compress(evidence.replace(b'observed', b'different')), path)


def test_taxon_fragment_embeds_svg_without_requiring_script_execution(monkeypatch):
    from jinja2 import Environment, FileSystemLoader, select_autoescape

    from scripts.render_pages import TEMPLATES_DIR, curie_url, external_url, taxon_payload

    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR), autoescape=select_autoescape(["html"]))
    env.filters.update(curie_url=curie_url, external_url=external_url)
    doc = {
        "identifier": "NCBITaxon:562",
        "label": "Test taxon",
        "causal_graphs": [
            {
                "graph_id": "test",
                "title": "Example",
                "nodes": [{"node_id": "a", "label": "A"}, {"node_id": "b", "label": "B"}],
                "edges": [{"subject": "a", "object": "b", "predicate": "causes"}],
            }
        ],
    }
    root = Path(__file__).resolve().parents[1]
    path = root / "data/taxa/bacteria/test.yaml"
    original = taxon_payload(env, path, doc)["html"]
    assert "<table>" in original and "<svg " not in original
    monkeypatch.setitem(PUBLISHED, (doc["identifier"], "test"), graph_digest(doc["causal_graphs"][0]))
    payload = taxon_payload(env, path, doc)
    html = payload["html"]
    assert "<svg " in html
    assert 'class="graph-edge"' in html
    assert "<script" not in html
    doc["causal_graphs"][0]["title"] = "Another graph"
    assert "<svg " not in taxon_payload(env, path, doc)["html"]
