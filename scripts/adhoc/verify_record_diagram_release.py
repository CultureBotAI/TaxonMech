"""Verify the served taxon graph shards for PR #71, 2026-12-11.

Inputs are the pre-diagram Git revision, explicit reviewed YAML records, and
the Pages tree. Output is one verification line per record. Run with
PYTHONPATH=scripts:src. An optional Chromium executable exercises the viewer.
"""

import argparse
import gzip
import json
import subprocess
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import yaml

from taxonmech.mechanism_graph import graph_svg, published_graph

if __package__:
    from ..render_pages import PAGES_DIR
    from .refresh_record_diagrams import graph_table_offset
else:
    from refresh_record_diagrams import graph_table_offset
    from render_pages import PAGES_DIR


def reviewed_graphs(record):
    approved = []
    for instance, graph in enumerate(record['causal_graphs'], 1):
        figure = str(published_graph(graph, record['identifier'], instance))
        if figure:
            approved.append((graph, figure))
    if not approved:
        raise ValueError(f"{record['identifier']}: no reviewed graph matches this release input")
    return approved


def check_served_shard(response_bytes, local_path):
    expected = local_path.read_bytes()
    if response_bytes != expected and gzip.decompress(response_bytes) != gzip.decompress(expected):
        raise ValueError(f"{local_path.name}: the served shard differs from the verified release")


def check_browser(records, executable, site_url=None):
    from playwright.sync_api import expect, sync_playwright

    def check_scale(figure, title, identifier):
        region = figure.get_by_role("region", name=f"{title} — scrollable diagram")
        if not region.evaluate("e => e.getBoundingClientRect().right <= innerWidth + 1"):
            raise ValueError(f"{identifier}: graph region extends beyond the viewport")
        svg = region.locator('svg')
        fitted = svg.evaluate('e => e.getBoundingClientRect().width')
        intrinsic = int(svg.get_attribute('width'))
        available = region.evaluate('e => e.clientWidth')
        if abs(fitted - min(intrinsic, available)) > 1:
            raise ValueError(f"{identifier}: fitted diagram exceeds its native width or region")
        checkbox = figure.get_by_role("checkbox")
        checkbox.focus()
        checkbox.press("Space")
        expect(checkbox).to_be_checked()
        expanded = svg.evaluate('e => e.getBoundingClientRect().width')
        if abs(expanded - intrinsic) > 1:
            raise ValueError(f"{identifier}: full-size SVG does not reach its native width")
        if intrinsic > available + 1:
            if expanded <= fitted + 1:
                raise ValueError(f"{identifier}: full-size control did not enlarge the SVG")
            if not region.evaluate('e => { e.scrollLeft = 20; return e.scrollLeft > 0 }'):
                raise ValueError(f"{identifier}: oversized SVG cannot scroll horizontally")

    def serve_tree(route):
        url = urlsplit(route.request.url)
        if url.netloc != "taxonmech.test" or not url.path.startswith("/pages/"):
            return route.abort()
        path = (PAGES_DIR / unquote(url.path.removeprefix("/pages/"))).resolve()
        if not path.is_relative_to(PAGES_DIR) or not path.is_file():
            return route.abort()
        return route.fulfill(path=path)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=executable)
        for width in (390, 1280):
            context = browser.new_context(viewport={"width": width, "height": 850})
            if not site_url:
                context.route("**/*", serve_tree)
            page = context.new_page()
            for record in records:
                identifier = record["identifier"]
                viewer = urljoin(site_url or "http://taxonmech.test/pages/", "taxon.html")
                bucket = int(identifier.split(':')[1]) // 1000
                shard = f'taxon-details/{bucket:04}.json.gz'
                with page.expect_response(urljoin(viewer, shard), timeout=40000) as received:
                    page.goto(f"{viewer}?id={identifier}")
                response = received.value
                if not response.ok:
                    raise ValueError(f"{identifier}: shard request returned HTTP {response.status}")
                check_served_shard(response.body(), PAGES_DIR / shard)
                figures = page.locator("figure.mechanism-diagram")
                approved = reviewed_graphs(record)
                expect(figures).to_have_count(len(approved), timeout=40000)
                for figure, (graph, _) in zip(figures.all(), approved, strict=True):
                    expected = [[e["subject"], e["object"]] for e in graph["edges"]]
                    actual = figure.locator("g.graph-edge").evaluate_all(
                        "edges => edges.map(e => [e.dataset.subject, e.dataset.object])"
                    )
                    if actual != expected:
                        raise ValueError(f"{identifier}: directed endpoints differ from the native graph")
                    overflowing = figure.locator('g.graph-node').evaluate_all('''nodes => nodes.some(node => {
                        const box = node.querySelector('rect').getBBox();
                        return [...node.querySelectorAll('text')].some(text => {
                            const b = text.getBBox();
                            return b.x < box.x || b.x + b.width > box.x + box.width ||
                                   b.y < box.y || b.y + b.height > box.y + box.height;
                        });
                    })''')
                    if overflowing:
                        raise ValueError(f"{identifier}: a node label overflows its box")
                    summary = figure.locator("details.graph-node-details summary")
                    summary.focus()
                    page.keyboard.press("Enter")
                    details = figure.locator("details[open] li")
                    expect(details).to_have_count(len(graph["nodes"]))
                    for item, node in zip(details.all(), graph["nodes"], strict=True):
                        expect(item).to_be_visible()
                        expect(item).to_contain_text(node.get("grounding") or node["node_id"])
                    title = graph.get('title') or graph.get('graph_id') or 'Mechanism graph'
                    check_scale(figure, title, identifier)
            page.set_content(str(graph_svg({'title': 'Small graph', 'nodes': [{'node_id': 'only'}]})))
            check_scale(page.locator('figure'), 'Small graph', 'single-node fixture')
            context.close()
        browser.close()


def remove_verified_figure(html, figure, graph_id, identifier):
    _, table = graph_table_offset(html, graph_id)
    if not figure or html.count(figure) != 1 or not html[:table].endswith(figure):
        raise ValueError(f"{identifier}: expected the reviewed figure immediately before its evidence table")
    return html[:table - len(figure)] + html[table:]


def check_bucket(base, path, records):
    git_path = path.relative_to(PAGES_DIR.parent)
    previous = subprocess.run(
        ["git", "show", f"{base}:{git_path}"], check=True, capture_output=True
    ).stdout
    original = json.loads(gzip.decompress(previous))
    result = json.loads(gzip.decompress(path.read_bytes()))
    for record in records:
        item = result[record["identifier"]]
        for graph, figure in reviewed_graphs(record):
            item["html"] = remove_verified_figure(
                item["html"], figure, graph["graph_id"], record["identifier"])
    if result != original:
        raise ValueError(f"non-diagram content differs in {path.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--browser", type=Path)
    parser.add_argument("--site-url", help="Published Pages directory ending in /, to check with --browser")
    parser.add_argument("records", nargs="+", type=Path)
    args = parser.parse_args()
    if args.site_url and not args.browser:
        parser.error("--site-url requires --browser")
    records = []
    groups = defaultdict(list)
    for path in args.records:
        with path.open() as file:
            record = yaml.load(file, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        records.append(record)
        bucket = int(record["identifier"].split(":")[1]) // 1000
        groups[bucket].append(record)
    for bucket, group in groups.items():
        check_bucket(args.base, PAGES_DIR / "taxon-details" / f"{bucket:04}.json.gz", group)
    if args.browser:
        check_browser(records, args.browser, args.site_url)
    for record in records:
        print(record["identifier"], "verified")


if __name__ == "__main__":
    main()
