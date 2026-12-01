#!/usr/bin/env python3
"""Render the five public Dune cards from the aggregate and reviewed captions."""

import json
import math
import sys
from pathlib import Path

import cairo

WIDTH, HEIGHT = 1600, 900
BG = (0.953, 0.941, 0.910)
INK = (0.106, 0.141, 0.188)
MUTED = (0.357, 0.392, 0.435)
STEEL = (0.118, 0.302, 0.451)
PAPER = (1.0, 0.988, 0.973)
RULE = (0.816, 0.796, 0.753)


def surface():
    image = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
    context = cairo.Context(image)
    context.set_source_rgb(*BG)
    context.paint()
    return image, context


def text(context, value, x, y, size, bold=False, color=INK):
    context.select_font_face("Liberation Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    context.set_font_size(size)
    context.set_source_rgb(*color)
    context.move_to(x, y)
    context.show_text(value)


def panel(context, x, y, w, h):
    context.set_source_rgb(*PAPER)
    context.rectangle(x, y, w, h)
    context.fill()
    context.set_source_rgb(*RULE)
    context.set_line_width(1)
    context.rectangle(x + 0.5, y + 0.5, w - 1, h - 1)
    context.stroke()


def card(context, x, y, w, h, value, label):
    panel(context, x, y, w, h)
    text(context, value, x + 22, y + 52, 34, True, STEEL)
    text(context, label, x + 22, y + 86, 16, False, MUTED)


def footer(context, stats):
    context.set_source_rgb(*RULE)
    context.rectangle(56, 842, WIDTH - 112, 1)
    context.fill()
    text(context, "SlowMoonShip", 56, 874, 16, True, STEEL)
    text(context, f"Snapshot 2026-12-01   Spellbook {stats['spellbook_commit'][:12]}   Dune Analytics AS", 220, 874, 16, False, MUTED)


def comma(value):
    return f"{value:,}"


def overview(stats):
    image, context = surface()
    text(context, "DUNE SCHEMA ATLAS", 56, 78, 18, True, STEEL)
    text(context, "Discoverable Dune structures", 56, 132, 48, True)
    text(context, "Documentation and source analysis", 56, 176, 22, False, MUTED)
    values = [
        (comma(stats["discovered_chain_identifiers"]), "Discovered chain identifiers"),
        (comma(stats["identified_blockchains"]), "Identified blockchains"),
        (comma(stats["identified_networks"]), "Identified networks"),
        (comma(stats["documented_relations"]), "Documented relations"),
        (comma(stats["sql_model_files"]), "SQL model files"),
        (comma(stats["field_records"]), "Field records"),
        (comma(stats["static_dependency_edges"]), "Static dependency records"),
        (comma(stats["production_verified_tables"]), "Production-verified tables"),
    ]
    for index, (value, label) in enumerate(values):
        column, row = divmod(index, 4)
        card(context, 56 + column * 760, 230 + row * 140, 720, 120, value, label)
    footer(context, stats)
    return image


def architecture(stats):
    image, context = surface()
    text(context, "How the layers relate", 56, 86, 42, True)
    text(context, "From chain execution to cross-chain business facts", 56, 128, 20, False, MUTED)
    blocks = [
        ("Raw", "Blocks, transactions, logs, traces"),
        ("Decoded", "ABI-decoded events and calls"),
        ("Curated", "Trades, transfers and other facts"),
        ("Spellbook", f"{comma(stats['sql_model_files'])} SQL model files"),
    ]
    for index, (title, body) in enumerate(blocks):
        x = 56 + index * 372
        panel(context, x, 200, 352, 220)
        text(context, title, x + 22, 260, 28, True, STEEL)
        text(context, body, x + 22, 310, 16, False, INK)
    panel(context, 56, 470, 1488, 300)
    text(context, "A sector table unions chain models. Chain models union protocol base tables.", 80, 540, 24, True)
    text(context, "Protocol macros read decoded sources. Prices and many transfers arrive as sources.", 80, 590, 22, False, MUTED)
    text(context, f"Production-verified tables: {stats['production_verified_tables']}. Exposure flags identify candidates.", 80, 650, 22, False, MUTED)
    footer(context, stats)
    return image


def lineage(stats):
    image, context = surface()
    text(context, "Static dependency analysis", 56, 86, 42, True)
    text(context, "Conceptual example using fictional entities", 56, 128, 20, False, MUTED)

    nodes = [
        (56, 210, "Decoded events", "Declared input"),
        (56, 490, "Reference feed", "Declared external input"),
        (592, 350, "Chain activity model", "Aligned business facts"),
        (1128, 350, "Sector view", "Cross-chain facts"),
    ]
    for x, y, title, description in nodes:
        panel(context, x, y, 416, 140)
        text(context, title, x + 24, y + 55, 28, True, STEEL)
        text(context, description, x + 24, y + 102, 20, False, MUTED)

    for start_x, start_y, end_x, end_y in [(472, 280, 592, 385), (472, 560, 592, 455), (1008, 420, 1128, 420)]:
        context.set_source_rgb(*STEEL)
        context.set_line_width(3)
        context.move_to(start_x, start_y)
        context.line_to(end_x, end_y)
        context.stroke()
        context.move_to(end_x, end_y)
        length = math.hypot(end_x - start_x, end_y - start_y)
        dx, dy = (end_x - start_x) / length, (end_y - start_y) / length
        base_x, base_y = end_x - 16 * dx, end_y - 16 * dy
        context.line_to(base_x - 6 * dy, base_y + 6 * dx)
        context.line_to(base_x + 6 * dy, base_y - 6 * dx)
        context.close_path()
        context.fill()

    panel(context, 56, 680, 1488, 116)
    text(context, "Static evidence identifies declared relationships.", 80, 728, 24, True)
    text(context, "Deployment, refresh order and foreign keys require separate evidence.", 80, 769, 21, False, MUTED)
    footer(context, stats)
    return image


def access(stats):
    image, context = surface()
    text(context, "Dune research access", 56, 86, 42, True)
    text(context, "Access conditions verified 2026-12-01 against official documentation.", 56, 128, 20, False, MUTED)
    left = [("Readable", "Docs pages and the Spellbook git tree"), ("BSL 1.1", "Spellbook stays under a business source license"),
            ("Keyed", "Data API requires authentication and a trial or paid plan"), ("View-only", f"Free plan can browse dashboards and queries. Production-verified tables: {stats['production_verified_tables']}")]
    for index, (title, body) in enumerate(left):
        y = 190 + index * 150
        panel(context, 56, y, 1488, 130)
        text(context, title, 80, y + 50, 28, True, STEEL)
        text(context, body, 280, y + 50, 22, False, INK)
    footer(context, stats)
    return image


def comparison(stats):
    image, context = surface()
    text(context, "INDEPENDENT RESEARCH ACCESS", 56, 72, 18, True, STEEL)
    text(context, "BigQuery vs Dune", 56, 124, 48, True)
    text(context, "Verified 2026-12-01. Access conditions only. No shared cost unit.", 56, 168, 20, False, MUTED)
    panel(context, 56, 210, 720, 590)
    panel(context, 824, 210, 720, 590)
    text(context, "BigQuery", 80, 258, 28, True, STEEL)
    bq = [
        "Sandbox queries public data without a card.",
        "Free compute: 1 TiB processed per month.",
        "Sandbox storage: 10 GiB, 60-day table expiry.",
        "V0.1 of this atlas ran 4 SQL jobs.",
        "Those jobs processed 40 MiB.",
        "Table metadata came from the BigQuery API.",
    ]
    dune = [
        "Free plan after trial: browse, 0 query credits.",
        "No free SQL execution and no free API.",
        "Trial: 7 days, 2,500 credits, card hold.",
        "Analyst $75/mo, 4,000 credits.",
        "Plus $399/mo, 25,000 credits.",
        "Spellbook is readable under BSL 1.1.",
    ]
    for index, line in enumerate(bq):
        text(context, line, 80, 320 + index * 64, 20)
    text(context, "Dune", 848, 258, 28, True, STEEL)
    for index, line in enumerate(dune):
        text(context, line, 848, 320 + index * 64, 20)
    footer(context, stats)
    return image


def main():
    stats = json.loads(Path(sys.argv[1]).read_text())
    destination = Path(sys.argv[2])
    destination.mkdir(parents=True, exist_ok=True)
    images = {
        "01-dune-overview.png": overview(stats),
        "02-dune-architecture.png": architecture(stats),
        "03-spellbook-lineage.png": lineage(stats),
        "04-open-data-access.png": access(stats),
        "05-bigquery-dune-access.png": comparison(stats),
    }
    for name, image in images.items():
        image.write_to_png(str(destination / name))


if __name__ == "__main__":
    main()
