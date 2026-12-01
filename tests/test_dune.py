import json
import struct
import unittest
from pathlib import Path

from atlas.dune.jinja_static import StaticTemplate, literal_list_macros
from atlas.dune.sql_static import analyze_sql

ROOT = Path(__file__).resolve().parents[1]


class StaticParserTests(unittest.TestCase):
    def test_literal_loop_records_refs_and_sources_without_executing_templates(self):
        macros = literal_list_macros("{% macro names() %}{{ return(['alpha', 'beta']) }}{% endmacro %}")
        template = StaticTemplate(macros)
        self.assertTrue(template.parse("""
            {% for network in names() %}
            select * from {{ ref(network ~ '_activity') }}
            join {{ source(network ~ '_decoded', 'sample_events') }} using (event_id)
            {% endfor %}
        """))
        self.assertEqual([item["name"] for item in template.refs], ["alpha_activity", "beta_activity"])
        self.assertEqual([item["source"] for item in template.sources], ["alpha_decoded", "beta_decoded"])
        self.assertEqual(template.errors, [])

    def test_unresolved_dependencies_remain_unresolved(self):
        template = StaticTemplate()
        self.assertTrue(template.parse("{{ ref(target.name ~ '_activity') }}"))
        self.assertEqual(template.refs[0]["resolution"], "UNRESOLVED")

    def test_fragment_parse_stays_separate_from_full_parse(self):
        result = analyze_sql("select * from sample.one\nselect * from sample.two\n")
        self.assertEqual(result["full_status"], "failed")
        self.assertEqual(result["fragment_status"], "ok")
        self.assertEqual([table["name"] for table in result["tables"]], ["one", "two"])

    def test_incremental_predicate_keeps_full_parse_failure(self):
        result = analyze_sql("""select * from sample.events
        {% if not is_incremental() %} where x > 1 {% endif %}
        {% if is_incremental() %} where x > 2 {% endif %}
        """)
        self.assertEqual(result["full_status"], "failed")
        self.assertEqual(result["failure_class"], "incremental_predicate")


class DunePublicationTests(unittest.TestCase):
    def test_summary_contains_only_reviewed_aggregate_values(self):
        summary = json.loads((ROOT / "data/dune/summary.json").read_text(encoding="utf-8"))
        self.assertEqual(
            {key: value for key, value in summary.items() if key not in {"release", "snapshot_utc", "spellbook_commit"}},
            {
                "discovered_chain_identifiers": 98,
                "identified_blockchains": 79,
                "identified_networks": 81,
                "documented_relations": 837,
                "documented_relations_with_column_definitions": 160,
                "sql_model_files": 7449,
                "source_declarations": 10247,
                "macros": 531,
                "field_records": 79538,
                "static_dependency_edges": 22913,
                "path_based_business_categories": 12,
                "production_verified_tables": 0,
            },
        )
        self.assertEqual(summary["snapshot_utc"], "2026-12-01T08:16:04Z")

    def test_social_cards_have_expected_dimensions(self):
        directory = ROOT / "assets/social/dune"
        self.assertEqual(
            {path.name for path in directory.iterdir()},
            {
                "01-dune-overview.png",
                "02-dune-architecture.png",
                "03-spellbook-lineage.png",
                "04-open-data-access.png",
                "05-bigquery-dune-access.png",
            },
        )
        for path in directory.iterdir():
            with self.subTest(path=path.name), path.open("rb") as image:
                header = image.read(24)
                self.assertEqual(header[:16], b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
                self.assertEqual(struct.unpack(">II", header[16:24]), (1600, 900))
