#!/usr/bin/env python3
"""Render the public cover, preview rasters, and social cards from published figures."""

import sys
import tempfile
from pathlib import Path

import cairo
import gi

gi.require_version("GdkPixbuf", "2.0")
gi.require_version("Rsvg", "2.0")
from gi.repository import GdkPixbuf, Rsvg

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from atlas.public_stats import comma, highlights, statistics

WIDTH, HEIGHT = 1600, 900
BG = (0.953, 0.941, 0.910)
INK = (0.106, 0.141, 0.188)
MUTED = (0.357, 0.392, 0.435)
STEEL = (0.118, 0.302, 0.451)
STEEL_SOFT = (0.839, 0.886, 0.925)
PAPER = (1.0, 0.988, 0.973)
RULE = (0.816, 0.796, 0.753)
RUST = (0.545, 0.286, 0.188)

STATUS_COLOR = {
    "NATIVE": STEEL,
    "DERIVABLE": (0.494, 0.627, 0.722),
    "NOT_APPLICABLE": (0.769, 0.722, 0.643),
    "UNVERIFIABLE": (0.894, 0.867, 0.824),
    "NOT_DISCOVERED": (0.973, 0.961, 0.937),
}


def surface():
    image = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
    context = cairo.Context(image)
    context.set_source_rgb(*BG)
    context.paint()
    return image, context


def font(context, size, bold=False):
    context.select_font_face(
        "Liberation Sans",
        cairo.FONT_SLANT_NORMAL,
        cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL,
    )
    context.set_font_size(size)


def text(context, value, x, y, size, bold=False, color=INK):
    font(context, size, bold)
    context.set_source_rgb(*color)
    context.move_to(x, y)
    context.show_text(value)


def wrap(context, value, size, width, bold=False):
    font(context, size, bold)
    lines, current = [], ""
    for word in value.split():
        trial = word if not current else f"{current} {word}"
        if context.text_extents(trial).x_advance <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paragraph(context, value, x, y, size, width, leading, color=INK, bold=False):
    for line in wrap(context, value, size, width, bold):
        text(context, line, x, y, size, bold, color)
        y += leading
    return y


def footer(context, stats):
    context.set_source_rgb(*RULE)
    context.rectangle(56, 842, WIDTH - 112, 1)
    context.fill()
    text(context, "SlowMoonShip", 56, 874, 16, True, STEEL)
    text(
        context,
        f"v0.1.0   metadata snapshot {stats['snapshot_date']}   not transaction history",
        220,
        874,
        16,
        False,
        MUTED,
    )


def panel(context, x, y, w, h):
    context.set_source_rgb(*PAPER)
    context.rectangle(x, y, w, h)
    context.fill()
    context.set_source_rgb(*RULE)
    context.set_line_width(1)
    context.rectangle(x + 0.5, y + 0.5, w - 1, h - 1)
    context.stroke()


def pixbuf(path, box_w, box_h):
    handle = Rsvg.Handle.new_from_file(str(path))
    image = handle.get_pixbuf()
    scale = min(box_w / image.get_width(), box_h / image.get_height())
    width = max(1, int(image.get_width() * scale))
    height = max(1, int(image.get_height() * scale))
    return image.scale_simple(width, height, GdkPixbuf.InterpType.BILINEAR)


def paint_pixbuf(context, image, x, y):
    with tempfile.NamedTemporaryFile(suffix=".png") as handle:
        image.savev(handle.name, "png", [], [])
        picture = cairo.ImageSurface.create_from_png(handle.name)
    context.set_source_surface(picture, x, y)
    context.paint()


def fit_svg(context, path, x, y, box_w, box_h):
    image = pixbuf(path, box_w, box_h)
    left = x + (box_w - image.get_width()) / 2
    top = y + (box_h - image.get_height()) / 2
    context.set_source_rgb(1, 1, 1)
    context.rectangle(x, y, box_w, box_h)
    context.fill()
    paint_pixbuf(context, image, left, top)


def write_raster(path, box_w):
    handle = Rsvg.Handle.new_from_file(str(path))
    image = handle.get_pixbuf()
    scale = box_w / image.get_width()
    scaled = image.scale_simple(
        max(1, int(image.get_width() * scale)),
        max(1, int(image.get_height() * scale)),
        GdkPixbuf.InterpType.BILINEAR,
    )
    canvas = cairo.ImageSurface(cairo.FORMAT_ARGB32, scaled.get_width(), scaled.get_height())
    context = cairo.Context(canvas)
    context.set_source_rgb(1, 1, 1)
    context.paint()
    paint_pixbuf(context, scaled, 0, 0)
    return canvas


def stat_card(context, x, y, w, h, value, label):
    panel(context, x, y, w, h)
    text(context, value, x + 22, y + 48, 32, True, STEEL)
    text(context, label, x + 22, y + 80, 16, False, MUTED)


def cover(stats):
    image, context = surface()
    text(context, "BLOCKCHAIN SCHEMA ATLAS", 56, 78, 18, True, STEEL)
    text(context, "Blockchain Schema Atlas", 56, 132, 54, True)
    text(context, "Exploring the architecture of onchain data", 56, 176, 24, False, MUTED)
    text(
        context,
        f"Public release v0.1.0  ·  snapshot {stats['snapshot_date']}  ·  {stats['registered_blockchains']} registered chains, {stats['modeled_blockchains']} modeled",
        56,
        214,
        18,
        False,
        MUTED,
    )
    cards = [
        (comma(stats["registered_blockchains"]), "Registered chains"),
        (comma(stats["modeled_blockchains"]), "Modeled chains"),
        (comma(stats["table_entries"]), "Tables and views"),
        (comma(stats["strict_schemas"]), "Strict schemas"),
    ]
    for index, (value, label) in enumerate(cards):
        stat_card(context, 56 + index * 372, 250, 352, 108, value, label)
    diagrams = [
        ("bitcoin.svg", "Bitcoin · UTXO"),
        ("ethereum.svg", "Ethereum · execution"),
        ("solana.svg", "Solana · instructions"),
        ("sui.svg", "Sui · objects"),
    ]
    for index, (name, label) in enumerate(diagrams):
        x = 56 + index * 372
        panel(context, x, 390, 352, 400)
        text(context, label, x + 18, 422, 16, True)
        fit_svg(context, ROOT / "diagrams" / "modeling" / name, x + 16, 442, 320, 320)
    footer(context, stats)
    image.write_to_png(str(ROOT / "assets" / "cover.png"))


def overview(stats, facts):
    image, context = surface()
    text(context, "Blockchain Schema Atlas", 56, 72, 42, True)
    text(context, "Exploring the architecture of onchain data", 56, 108, 20, False, MUTED)
    cards = [
        (comma(stats["registered_blockchains"]), "Registered blockchains"),
        (comma(stats["modeled_blockchains"]), "Modeled blockchains"),
        (comma(stats["dataset_identifiers"]), "Dataset identifiers"),
        (comma(stats["accessible_datasets"]), "Accessible datasets"),
        (comma(stats["table_entries"]), "Tables and views"),
        (comma(stats["logical_objects"]), "Logical objects"),
        (comma(stats["field_paths"]), "Field paths"),
        (comma(stats["strict_schemas"]), "Strict schemas"),
        (comma(stats["design_patterns"]), "Design patterns"),
        (comma(stats["pattern_examples"]), "Pattern examples"),
    ]
    for index, (value, label) in enumerate(cards):
        column, row = divmod(index, 5)
        stat_card(context, 56 + column * 430, 140 + row * 124, 410, 112, value, label)
    panel(context, 930, 140, 614, 620)
    text(context, "Schema similarity", 954, 176, 18, True)
    fit_svg(context, ROOT / "diagrams" / "schema_similarity.svg", 954, 196, 566, 520)
    note = (
        f"{facts['identical_pair_count']} dataset pairs score 1.000 on table names, field types, nesting, and physical design. "
        f"{stats['registered_blockchains'] - stats['modeled_blockchains']} registered chains have no table metadata."
    )
    paragraph(context, note, 56, 792, 16, 1480, 22, MUTED)
    footer(context, stats)
    image.write_to_png(str(ROOT / "assets" / "social" / "01-overview.png"))


def coverage(stats):
    import csv

    image, context = surface()
    text(context, "Cross-chain table coverage", 48, 58, 36, True)
    text(context, "Google BigQuery public datasets, snapshot 2026-11-26", 48, 88, 16, False, MUTED)
    matrix = {}
    concepts, chains = [], []
    with (ROOT / "data/snapshots/2026-11-26-review/dws/dws_cross_chain_table_matrix.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            matrix[(row["blockchain"], row["concept"])] = row["status"]
            if row["concept"] not in concepts:
                concepts.append(row["concept"])
            if row["blockchain"] not in chains:
                chains.append(row["blockchain"])
    names = {
        row["blockchain"]: row["display_name"]
        for row in csv.DictReader((ROOT / "data/snapshots/2026-11-26-review/dwd/dwd_blockchains.csv").open(newline=""))
    }
    left, top = 156, 168
    cell_w, cell_h = 50, 17
    for index, concept in enumerate(concepts):
        font(context, 11, False)
        context.set_source_rgb(*MUTED)
        context.save()
        context.translate(left + index * cell_w + 12, top - 8)
        context.rotate(-0.9)
        context.move_to(0, 0)
        context.show_text(concept)
        context.restore()
    for r_index, chain in enumerate(chains):
        y = top + r_index * cell_h
        text(context, names.get(chain, chain), 16, y + 13, 11, False, INK)
        for c_index, concept in enumerate(concepts):
            status = matrix[(chain, concept)]
            context.set_source_rgb(*STATUS_COLOR[status])
            context.rectangle(left + c_index * cell_w, y, cell_w - 3, cell_h - 2)
            context.fill()
    legend = [
        ("NATIVE", "Table or view present"),
        ("DERIVABLE", "Present only as nested fields"),
        ("NOT_APPLICABLE", "Concept does not fit the schema"),
        ("UNVERIFIABLE", "No complete dataset for this chain"),
        ("NOT_DISCOVERED", "Readable schema has no match"),
    ]
    y = 210
    text(context, "How to read a cell", 1148, 168, 16, True)
    for status, label in legend:
        context.set_source_rgb(*STATUS_COLOR[status])
        context.rectangle(1148, y, 16, 16)
        context.fill()
        paragraph(context, label, 1174, y + 13, 13, 370, 16, INK)
        y += 52
    paragraph(
        context,
        "Pale rows are registered chains whose datasets could not be read. Registration is not coverage.",
        1148,
        y + 12,
        14,
        390,
        20,
        MUTED,
    )
    footer(context, stats)
    image.write_to_png(str(ROOT / "assets" / "social" / "02-coverage.png"))


def similarity(stats, facts):
    image, context = surface()
    text(context, "Schema similarity", 56, 64, 36, True)
    text(context, "Dataset pairs from the sealed similarity table", 56, 96, 16, False, MUTED)
    panel(context, 56, 124, 860, 690)
    fit_svg(context, ROOT / "diagrams" / "schema_similarity.svg", 76, 144, 820, 650)
    groups = facts["analytics_groups"]
    shared = ", ".join(groups[0])
    like = ", ".join(facts["bitcoin_like"])
    blocks = [
        (
            f"{facts['identical_pair_count']} exact publication pairs",
            "These pairs score 1.000 on table names, field types, nesting, and physical design.",
        ),
        (
            "Bitcoin-like warehouse schemas",
            f"{like} match one another. Bitcoin against Zcash does not: nesting {facts['bitcoin_zcash_nesting']}, physical design {facts['bitcoin_zcash_physical_design']}.",
        ),
        (
            "Shared Analytics template",
            f"{shared} match across chains. The Ethereum Goerli analytics dataset also matches Fantom Opera. That second pair is not every Ethereum publication.",
        ),
        (
            "Same chain, two publishers",
            f"Polygon crypto_polygon against goog_blockchain_polygon_mainnet_us scores {facts['polygon_table_names']} on table names and {facts['polygon_field_types']} on field types.",
        ),
    ]
    y = 150
    for title, body in blocks:
        text(context, title, 960, y, 18, True, STEEL)
        y = paragraph(context, body, 960, y + 28, 16, 560, 24)
        y += 28
    footer(context, stats)
    image.write_to_png(str(ROOT / "assets" / "social" / "03-similarity.png"))


def models(stats):
    image, context = surface()
    text(context, "Four ways to organize chain data", 56, 64, 36, True)
    text(context, "Selected warehouse models from the published diagrams", 56, 98, 16, False, MUTED)
    cards = [
        ("bitcoin.svg", "Bitcoin", "UTXO outputs, nested inside the transaction and exposed again as inputs and outputs."),
        ("ethereum.svg", "Ethereum", "Execution is split across transactions, receipts, logs, traces, and decoded events."),
        ("solana.svg", "Solana", "A transaction is an ordered list of instructions, with accounts and balance changes."),
        ("sui.svg", "Sui", "Objects are stored with identity, version, and ownership, separate from the transaction."),
    ]
    for index, (name, title, body) in enumerate(cards):
        column, row = index % 2, index // 2
        x, y = 56 + column * 756, 128 + row * 340
        panel(context, x, y, 732, 320)
        text(context, title, x + 24, y + 36, 22, True)
        paragraph(context, body, x + 24, y + 64, 15, 684, 22, MUTED)
        fit_svg(context, ROOT / "diagrams" / "modeling" / name, x + 24, y + 112, 684, 184)
    footer(context, stats)
    image.write_to_png(str(ROOT / "assets" / "social" / "04-data-models.png"))


def previews():
    preview = ROOT / "assets" / "preview"
    charts = {
        "coverage.png": ROOT / "diagrams" / "core_table_matrix.svg",
        "similarity.png": ROOT / "diagrams" / "schema_similarity.svg",
    }
    for name, path in charts.items():
        write_raster(path, 1200).write_to_png(str(preview / name))
    for chain in ("bitcoin", "ethereum", "solana", "sui", "aptos", "stellar"):
        write_raster(ROOT / "diagrams" / "modeling" / f"{chain}.svg", 1400).write_to_png(str(preview / f"{chain}.png"))


def main():
    stats = statistics(ROOT)
    facts = highlights(ROOT)
    for directory in (ROOT / "assets" / "social", ROOT / "assets" / "preview"):
        directory.mkdir(parents=True, exist_ok=True)
    cover(stats)
    overview(stats, facts)
    coverage(stats)
    similarity(stats, facts)
    models(stats)
    previews()
    print("rendered", stats["snapshot"])


if __name__ == "__main__":
    main()
