"""GATE-001 Item 3 — config-loading tests ONLY (architect scope).

YAML parses; effective-dated rows are well-formed and dated; the lock's
binding duals are carried and labelled; every value row carries its
source row ID and tag. NO market assertions — structural checks only.
No network.
"""
import datetime
import pathlib

import yaml

CONFIGS = pathlib.Path(__file__).resolve().parents[1] / "configs"

DATE_KEYS = (
    "effective_from",
    "effective_until",
    "effective_from_default",
    "effective_until_default",
    "alternative_effective_from",
    "live_since",
)


def _load(name):
    with open(CONFIGS / name, encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def _walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from _walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from _walk(value)


def test_all_three_configs_parse_as_mappings():
    for name in ("market_rules.yaml", "costs.yaml", "sources.yaml"):
        assert isinstance(_load(name), dict), name


def test_every_date_field_is_a_well_formed_iso_date():
    for name in ("market_rules.yaml", "costs.yaml"):
        for row in _walk(_load(name)):
            for key in DATE_KEYS:
                if key in row and row[key] is not None:
                    datetime.date.fromisoformat(str(row[key])[:10])


def test_market_rules_bands_are_dated_per_session_layers():
    rules = _load("market_rules.yaml")
    dated = [b for b in rules["bands"] if "effective_from" in b]
    assert dated, "no effective-dated band row"
    layers = dated[0]["layers"]
    for layer in ("opening_session", "continuous", "day_cap", "pre_market_entry"):
        assert layer in layers, layer
        assert "anchor" in layers[layer], layer
    assert dated[0]["composition_residual"] == "UNRESOLVED"


def test_costs_commission_carries_both_labelled_duals():
    costs = _load("costs.yaml")
    hits = 0
    for row in _walk(costs):
        variants = row.get("variants")
        if isinstance(variants, dict) and "exact_derived" in variants:
            assert "published_rounded" in variants
            assert row.get("variant_note")
            hits += 1
    assert hits >= 1


def test_costs_cgt_carries_both_boundary_dates():
    costs = _load("costs.yaml")
    window3 = [w for w in costs["cgt"]["resident_individuals_listed"]["windows"]
               if "effective_from_default" in w]
    assert window3, "the default-boundary window is missing"
    assert "alternative_effective_from" in window3[0]


def test_costs_cash_dividend_carries_both_forms():
    costs = _load("costs.yaml")
    variants = costs["corporate_actions"]["cash_dividend_treatment"]["variants"]
    assert "none" in variants and "subtract" in variants


def test_value_rows_carry_source_row_and_tag():
    for name in ("market_rules.yaml", "costs.yaml"):
        seen = 0
        for row in _walk(_load(name)):
            if "source_row" in row:
                assert str(row["source_row"]).strip(), name
                assert str(row["tag"]).strip(), name
                seen += 1
        assert seen >= 10, f"{name}: too few sourced rows ({seen})"


def test_sources_register_declared_sources_with_unique_ids():
    sources = _load("sources.yaml")["sources"]
    ids = [s["id"] for s in sources]
    assert len(ids) == len(set(ids)), "duplicate source ids"
    for required in ("D14", "D15", "D16"):
        assert required in ids, required


def test_cgt_every_window_short_term_rate_exceeds_long_term():
    """POLICY-DEPENDENT (GATE-001-close ORDER 2): short_term > long_term holds
    for the three CURRENT windows as tax POLICY, not mathematics. If a future
    regime inverts the direction, this test failing is a SIGNAL to review the
    policy — never adjust the rates to satisfy the test.
    """
    # GATE-001-cgtfix ORDER 3: the DIRECTION invariant the original landing
    # violated — the primary text (B25/A64) puts the HIGHER rate on holdings
    # of 365 days or fewer, so short_term must exceed long_term in every
    # window. No earlier test asserted the semantic direction.
    costs = _load("costs.yaml")
    windows = costs["cgt"]["resident_individuals_listed"]["windows"]
    assert windows, "no CGT windows"
    for window in windows:
        rates = window["rates_pct"]
        assert rates["short_term"] > rates["long_term"], str(window)
