"""Browse tables retain semantic context and scroll independently of the page."""
from html.parser import HTMLParser
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parents[1]


class Elements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.elements = []

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


def test_browse_template_provides_named_keyboard_region_and_column_scopes():
    env = Environment(loader=FileSystemLoader(ROOT / "src/taxonmech/templates"),
                      autoescape=select_autoescape(["html"]))
    page = env.get_template("browse.html").render(root="", records=[], pagination={
        "domain": "", "typed": False, "page": 1, "size": 200, "total": 0, "pages": 1})
    parsed = Elements()
    parsed.feed(page)
    region = next(attrs for _, attrs in parsed.elements if attrs.get("class") == "table-scroll")
    assert region["role"] == "region" and region["tabindex"] == "0"
    assert region["aria-label"] == "Taxon records"
    headers = [attrs for tag, attrs in parsed.elements if tag == "th"]
    assert len(headers) == 8 and all(attrs.get("scope") == "col" for attrs in headers)
    assert '<caption>All records</caption>' in page
    assert 'id="taxon-static-pages"' in page and 'id="taxon-dynamic-pages"' in page


def test_taxon_details_keep_source_links_without_low_coverage_mech_searches():
    """None of the five cross-site name searches reached 10% coverage."""
    from scripts.render_pages import template_environment

    template = template_environment().get_template("taxon-content.html")
    record = {"identifier": "NCBITaxon:9999", "label": "Example strain A & B"}
    page = template.render(r=record, root="", strain_page_count=0, source_path="data/taxa/example.yaml")
    parsed = Elements()
    parsed.feed(page)
    assert {attrs["href"] for tag, attrs in parsed.elements if tag == "a"} == {
        "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=9999",
        "https://github.com/CultureBotAI/TaxonMech/blob/main/data/taxa/example.yaml",
    }
    assert "cross-mech" not in page
    assert "Explore across X-Mech" not in page


def test_both_public_shells_link_the_maintained_project_directory():
    for path in [ROOT / "pages/index.html", ROOT / "pages/browse.html", ROOT / "pages/taxon.html"]:
        assert 'href="https://culturebotai.github.io/mechs/"' in path.read_text(), path


def test_mech_family_navigation_and_docs_include_naturalproductmech():
    """The footer family line and repository sibling lists must include NaturalProductMech (#76)."""
    nav_link = '<a href="https://culturebotai.github.io/NaturalProductMech/">NaturalProductMech</a>'
    for path in [
        ROOT / "src/taxonmech/templates/base.html",
        ROOT / "src/taxonmech/templates/index.html",
        ROOT / "pages/index.html",
        ROOT / "pages/browse.html",
        ROOT / "pages/taxon.html",
    ]:
        assert nav_link in path.read_text(encoding="utf-8"), path
    assert "[NaturalProductMech](https://github.com/CultureBotAI/NaturalProductMech)" in (
        ROOT / "README.md"
    ).read_text(encoding="utf-8")
    assert "NaturalProductMech" in (ROOT / "CLAUDE.md").read_text(encoding="utf-8")

