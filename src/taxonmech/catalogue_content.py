"""Record-content facets for the TaxonMech catalogue and its static fallback pages."""
from functools import lru_cache
from html import escape

from taxonmech.claw_facets.facets import STATES, Facets

PROFILE = {"version": 1, "features": [
    {"key": "synonyms", "short": "Syn", "label": "Synonym listing"},
    {"key": "strains", "short": "Str", "label": "Strain entries"},
    {"key": "mappings", "short": "Map", "label": "GTDB taxonomy mappings"},
]}
FACETS = Facets(PROFILE)


def content_vector(synonyms: bool, row: dict) -> str:
    """These predicates mirror the three published sections on the taxon detail page."""
    return "".join("+" if found else "-" for found in (
        synonyms, row["strain_count"] > 0, row["gtdb_mapping_count"] > 0,
    ))


def description_id(vector: str) -> str:
    return "rc" + "".join(str(tuple(STATES).index(mark)) for mark in vector)


@lru_cache(maxsize=64)
def static_strip(vector: str) -> str:
    # The 626k records occur on both general and scoped pages. Reuse the accessible
    # description once per vector on each page to fit the existing publication budget.
    cells = []
    for feature, mark in zip(PROFILE["features"], vector, strict=True):
        state, symbol, _ = STATES[mark]
        cells.append(f'<span data-state="{state}">{escape(symbol + feature["short"])}</span>')
    return (f'<span class="mech-content-strip" role="img" aria-labelledby="{description_id(vector)}">'
            + "".join(cells) + "</span>")


def static_descriptions(vectors) -> str:
    names = []
    for vector in sorted(set(vectors)):
        text = ". ".join(f'{feature["label"]}: {STATES[mark][2]}'
                         for feature, mark in zip(PROFILE["features"], vector, strict=True))
        names.append(f'<span id="{description_id(vector)}" hidden>{escape(text)}</span>')
    return "".join(names)
