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
from urllib.parse import unquote, urlsplit

import yaml
from mechanism_graph import published_graph
from render_pages import PAGES_DIR


def check_browser(records, executable):
    from playwright.sync_api import sync_playwright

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
            context.route("**/*", serve_tree)
            page = context.new_page()
            for record in records:
                identifier = record["identifier"]
                page.goto(f"http://taxonmech.test/pages/taxon.html?id={identifier}")
                figures = page.locator("figure.mechanism-diagram")
                figures.first.wait_for()
                assert figures.count() == len(record["causal_graphs"])
                for figure, graph in zip(figures.all(), record["causal_graphs"], strict=True):
                    expected = [[e["subject"], e["object"]] for e in graph["edges"]]
                    assert figure.locator("g.graph-edge").evaluate_all(
                        "edges => edges.map(e => [e.dataset.subject, e.dataset.object])"
                    ) == expected
                    region = figure.get_by_role("region")
                    assert region.evaluate("e => e.getBoundingClientRect().right <= innerWidth + 1")
                    checkbox = figure.get_by_role("checkbox")
                    checkbox.focus()
                    page.keyboard.press("Space")
                    assert checkbox.is_checked()
                    assert region.evaluate("e => e.scrollWidth >= e.clientWidth")
            context.close()
        browser.close()


def check_bucket(base, path, records):
    git_path = path.relative_to(PAGES_DIR.parent)
    previous = subprocess.run(
        ["git", "show", f"{base}:{git_path}"], check=True, capture_output=True
    ).stdout
    original = json.loads(gzip.decompress(previous))
    result = json.loads(gzip.decompress(path.read_bytes()))
    for record in records:
        item = result[record["identifier"]]
        for instance, graph in enumerate(record["causal_graphs"], 1):
            figure = str(published_graph(graph, record["identifier"], instance))
            assert figure and item["html"].count(figure) == 1
            item["html"] = item["html"].replace(figure, "", 1)
        print(record["identifier"], "verified")
    assert result == original, f"non-diagram content differs in {path.name}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--browser", type=Path)
    parser.add_argument("records", nargs="+", type=Path)
    args = parser.parse_args()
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
        check_browser(records, args.browser)


if __name__ == "__main__":
    main()
