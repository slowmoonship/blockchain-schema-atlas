import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from atlas.public_stats import comma, highlights, phrases, statistics

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN = (
    b"/home/alex",
    b"gserviceaccount",
    b"userByEmail",
    b"ya29.",
    b"BEGIN PRIVATE KEY",
    b"BEGIN RSA PRIVATE KEY",
    b"vikunja",
    b"application_default_credentials",
)


class PublicFigures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stats = statistics(ROOT)
        cls.facts = highlights(ROOT)
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.chinese = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")

    def test_sealed_counts_match_the_published_tables(self):
        stats = self.stats
        self.assertEqual(stats["registered_blockchains"], 37)
        self.assertEqual(stats["modeled_blockchains"], 30)
        self.assertEqual(stats["dataset_identifiers"], 104)
        self.assertEqual(stats["accessible_datasets"], 53)
        self.assertEqual(stats["unavailable_datasets"], 49)
        self.assertEqual(stats["metadata_only_datasets"], 2)
        self.assertEqual(stats["table_entries"], 523)
        self.assertEqual(stats["logical_objects"], 506)
        self.assertEqual(stats["field_paths"], 11911)
        self.assertEqual(stats["strict_schemas"], 316)
        self.assertEqual(stats["data_models"], 30)
        self.assertEqual(stats["design_patterns"], 12)
        self.assertEqual(stats["pattern_examples"], 19)
        self.assertEqual(
            stats["accessible_datasets"] + stats["unavailable_datasets"] + stats["metadata_only_datasets"],
            stats["dataset_identifiers"],
        )
        self.assertEqual(len(stats["unmodeled_blockchains"]), stats["registered_blockchains"] - stats["modeled_blockchains"])
        self.assertLess(stats["logical_objects"], stats["table_entries"])

    def test_readmes_quote_the_computed_figures(self):
        for sentence in phrases(self.stats).values():
            self.assertIn(sentence, self.readme)
        for name in self.stats["unmodeled_blockchains"]:
            self.assertIn(name, self.readme)
            self.assertIn(name, self.chinese)
        self.assertIn(comma(self.stats["field_paths"]), self.chinese)
        self.assertIn(str(self.stats["dataset_identifiers"]), self.chinese)
        self.assertIn(str(self.stats["accessible_datasets"]), self.chinese)
        self.assertIn(str(self.facts["identical_pair_count"]), self.readme)
        self.assertIn(self.facts["polygon_table_names"], self.readme)
        self.assertIn(self.facts["polygon_field_types"], self.readme)
        self.assertIn(self.facts["bitcoin_zcash_nesting"], self.readme)
        self.assertIn(self.facts["bitcoin_zcash_physical_design"], self.readme)
        for group in self.facts["analytics_groups"]:
            for name in group:
                self.assertIn(name, self.readme)
        disclaimer = (
            "This project is an independent research initiative and is not affiliated with "
            "or endorsed by Google Cloud or the blockchain projects included in the atlas."
        )
        self.assertIn(disclaimer, self.readme)
        self.assertIn(disclaimer, self.chinese)
        self.assertIn(disclaimer, (ROOT / "DATA_SOURCES.md").read_text(encoding="utf-8"))

    def test_data_sources_name_every_accessible_provider(self):
        text = (ROOT / "DATA_SOURCES.md").read_text(encoding="utf-8")
        for provider in self.stats["accessible_providers"]:
            self.assertIn(provider, text)


def is_local_build_path(path):
    relative = path.relative_to(ROOT)
    return relative.parts[:2] in {
        ("web", "node_modules"), ("web", "dist"), ("web", "test-results"),
        ("web", "playwright-report"),
    } or relative.parts[:3] == ("web", "public", "generated")


class PublicBoundary(unittest.TestCase):
    def test_withheld_raw_payloads_are_absent(self):
        root = ROOT / "data"
        self.assertFalse((root / "snapshots" / "2026-11-26").exists())
        self.assertFalse((root / "snapshots" / "2026-11-26-review" / "publication").exists())
        self.assertEqual(list(root.rglob("get.json")), [])
        self.assertEqual(list((root / "snapshots").rglob("*.gz")), [])

    def test_no_credentials_local_paths_or_service_accounts(self):
        hits = []
        for path in ROOT.rglob("*"):
            if not path.is_file() or is_local_build_path(path) or {".git", "__pycache__", ".venv"}.intersection(path.parts):
                continue
            if path.suffix == ".png":
                continue
            relative = str(path.relative_to(ROOT))
            if relative in {"tests/test_public_release.py", ".gitignore"}:
                continue
            blob = path.read_bytes()
            for pattern in FORBIDDEN:
                if pattern in blob:
                    hits.append((relative, pattern.decode()))
        self.assertEqual(hits, [])

    def test_relative_markdown_links_resolve(self):
        missing = []
        for path in ROOT.rglob("*.md"):
            if is_local_build_path(path) or {".git", ".venv"}.intersection(path.parts):
                continue
            for link in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith(("http://", "https://", "mailto:")):
                    continue
                target = unquote(urlsplit(link).path)
                if not target:
                    continue
                if not (path.parent / target).resolve().exists():
                    missing.append(f"{path.relative_to(ROOT)} -> {link}")
        self.assertEqual(missing, [])

    def test_social_cards_exist(self):
        for name in ("01-overview.png", "02-coverage.png", "03-similarity.png", "04-data-models.png"):
            path = ROOT / "assets" / "social" / name
            self.assertTrue(path.is_file(), name)
            self.assertGreater(path.stat().st_size, 20_000)
        self.assertTrue((ROOT / "assets" / "cover.png").is_file())


if __name__ == "__main__":
    unittest.main()
