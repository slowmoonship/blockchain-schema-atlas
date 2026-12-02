"""Render editable V0.3 release figures using the public evidence summary."""
from html import escape
import json
from pathlib import Path

import cairosvg

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/social/cross_platform"
STEEL = "#1e4d73"
INK = "#1b2430"
MUTED = "#535e6a"
BG = "#f3f0e8"
PAPER = "#fffcf8"
RULE = "#d1cbc1"


class Card:
    def __init__(self, title, subtitle):
        self.parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img">',
                      f"<title>{escape(title)}</title>"]
        self.rect(0, 0, 1600, 900, BG)
        self.text(64, 66, "SLOWMOONSHIP  /  BLOCKCHAIN SCHEMA ATLAS V0.3", 24, STEEL, True)
        self.text(64, 154, title, 66, INK, True)
        self.text(64, 218, subtitle, 33, MUTED)
        self.rect(64, 826, 1472, 1, RULE)
        self.text(64, 868, "RESEARCH RELEASE   ·   BITCOIN / ETHEREUM / SOLANA", 22, STEEL, True)

    def rect(self, x, y, width, height, color=PAPER, stroke="none"):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{color}" stroke="{stroke}"/>')

    def text(self, x, y, string, size, color=INK, bold=False):
        self.parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                          f'font-family="Liberation Sans, sans-serif" font-weight="{700 if bold else 400}">'
                          f'{escape(str(string))}</text>')

    def panels(self, groups):
        pitch = 1484 // len(groups)
        for index, (title, lines) in enumerate(groups):
            x = 64 + index * pitch
            self.rect(x, 284, pitch - 16, 432, PAPER, RULE)
            self.rect(x, 284, pitch - 16, 7, STEEL)
            self.text(x + 20, 356, title, 39 if len(groups) == 3 else 35, STEEL, True)
            for y, line in enumerate(lines):
                self.text(x + 20, 432 + y * 53, line, 32, MUTED)

    def save(self, name):
        path = OUT / f"{name}.svg"
        path.write_text("\n".join(self.parts + ["</svg>"]) + "\n", encoding="utf-8")
        cairosvg.svg2png(url=str(path), write_to=str(path.with_suffix(".png")))


def overview(summary):
    card = Card("Independent onchain data modeling", "Three architectures, from raw evidence to analytical products")
    counts = summary["model_counts"]
    values = [("Blockchains", summary["architecture_count"]), ("Models & products", counts["total"]),
              ("Analytical products", counts["analytical"]), ("SQL engines", 2),
              ("Observed differences", sum(row["differences"] for row in summary["parity"]))]
    for i, (label, value) in enumerate(values):
        x = 64 + (i % 3) * 495
        y = 285 + (i // 3) * 222
        card.rect(x, y, 478, 200, PAPER, RULE)
        card.text(x + 22, y + 102, value, 80, STEEL, True)
        card.text(x + 24, y + 163, label, 38, INK, True)
    card.text(1076, 591, f'{counts["real_sample_or_derived"]} have live or', 37, STEEL, True)
    card.text(1076, 641, "live-input evidence", 37, STEEL, True)
    card.text(64, 786, "Output equality applies to the evaluated synthetic and bounded real inputs.", 29, MUTED)
    return card


def architecture():
    card = Card("From source to analytical facts", "The independent execution path")
    card.panels([
        ("BigQuery", ["Public source", "Field projection", "Historical samples"]),
        ("Native Models", ["Chain identities", "Receipts and UTXOs", "Instructions and slots"]),
        ("Common Models", ["Explicit grain", "Exact amounts", "Evidence scope"]),
        ("Products", ["Network activity", "Transaction fees", "Asset movement"]),
    ])
    for x in (432, 803, 1174):
        card.text(x - 8, 550, "›", 40, STEEL, True)
    card.text(64, 786, "DuckDB reproduces all three products from public synthetic inputs.", 29, MUTED)
    return card


def chains():
    card = Card("Three chains, distinct evidence", "Native roles survive the common model")
    card.panels([
        ("Bitcoin UTXO", ["Inputs consume outpoints", "Outputs create evidence", "Fees use input − output"]),
        ("Ethereum Execution", ["Receipts record status", "Gas and effective price", "Successful external value"]),
        ("Solana", ["Slots and signatures", "Instructions and balances", "Changes name the account"]),
    ])
    card.text(64, 786, "SOL instruction evidence is RPC-only. ETH Blob Fee is outside the verified scope.", 29, MUTED)
    return card


def parity(summary):
    card = Card("BigQuery and DuckDB agree", "Executed row and field comparison under identical inputs")
    for x, label in zip((64, 570, 920, 1285), ("PRODUCT", "SYNTHETIC", "LIVE INPUT", "DIFFERENCES"), strict=True):
        card.text(x, 330, label, 31, STEEL, True)
    names = ("Network Activity", "Transaction Fees", "Native Asset Movement")
    synthetic, real = summary["parity"][:3], summary["parity"][3:]
    for i, (name, left, right) in enumerate(zip(names, synthetic, real, strict=True)):
        y = 382 + i * 105
        card.rect(64, y, 1472, 91, PAPER, RULE)
        for x, value in zip((86, 588, 942, 1320),
                            (name, left["duckdb_rows"], right["duckdb_rows"], left["differences"] + right["differences"]),
                            strict=True):
            card.text(x, y + 58, value, 37, INK, True)
    billed = summary["bigquery"]["billed_bytes"] // 1024**2
    card.text(64, 776, f'{summary["bigquery"]["completed"]} BigQuery jobs   ·   {billed} MiB reported billed bytes   ·   Unbound Sandbox', 32, STEEL, True)
    return card


def main():
    evidence = ROOT / "data/cross_platform/evidence/review_summary.json"
    summary = json.loads(evidence.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    for name, card in {
        "01-cross-platform-overview": overview(summary),
        "02-independent-data-architecture": architecture(),
        "03-three-blockchain-models": chains(),
        "04-sql-portability": parity(summary),
    }.items():
        card.save(name)


if __name__ == "__main__":
    main()
