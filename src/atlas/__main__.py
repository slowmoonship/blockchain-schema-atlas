import argparse
import os
import re
import shutil
from datetime import date
from pathlib import Path
from tempfile import mkdtemp

from .acquire import collect, discover
from .analyze import analyze
from .changes import diff
from .common import ROOT, canonical, now, read, write
from .normalize import normalize
from .publish import make_catalog, make_report
from .validate import validate, verify_hashes

SNAPSHOTS = ROOT / "data/snapshots"


def snapshot(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?:-[a-z0-9]+)?", value):
        raise argparse.ArgumentTypeError("expected UTC YYYY-MM-DD or YYYY-MM-DD-label")
    try:
        date.fromisoformat(value[:10])
    except ValueError as exc:
        raise argparse.ArgumentTypeError("invalid snapshot date") from exc
    return value


def add_collection_options(parser):
    parser.add_argument("--project", default=os.getenv("ATLAS_BQ_PROJECT"),
                        help="既有作业项目，仅 INFORMATION_SCHEMA 抽检需要")
    parser.add_argument("--sql-samples", type=int, choices=range(11), default=0)


def collect_checked(root, args):
    if args.sql_samples and not args.project:
        raise SystemExit("--sql-samples requires --project or ATLAS_BQ_PROJECT")
    collect(root, args.project, args.sql_samples)


def checked_validation(root, out=ROOT):
    result = validate(root, out)
    failures = [c["check"] for c in result["quality"] if c["status"] == "FAIL"]
    print(canonical(dict(counts=result["counts"], failed_checks=failures, snapshot=root.name)))
    return not failures


def publish(root, stage):
    previous = ROOT / "manifests/latest.json"
    if previous.exists():
        previous_root = SNAPSHOTS / snapshot(read(previous)["snapshot"])
        old_manifest = previous_root / "manifest.json"
        if old_manifest.exists():
            old = read(old_manifest)["publication_files_sha256"]
            new = read(root / "manifest.json")["publication_files_sha256"]
            for name in set(old) - new.keys():
                p = ROOT / name
                if p.is_relative_to(ROOT) and ".." not in p.relative_to(ROOT).parts and p.parts[len(ROOT.parts)] in {"catalog", "diagrams", "reports"}:
                    p.unlink(missing_ok=True)
    for name in ("catalog", "reports", "diagrams"):
        shutil.copytree(stage / name, ROOT / name, dirs_exist_ok=True)
    mark_latest(root)


def mark_latest(root):
    write(ROOT / "manifests/latest.json", dict(snapshot=root.name,
          manifest=str((root / "manifest.json").relative_to(ROOT))))


def full(args):
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    destination = SNAPSHOTS / args.date
    lock = SNAPSHOTS / ".running"
    try:
        lock.mkdir()
    except FileExistsError:
        raise SystemExit("已有 run 正在执行，或上次进程退出后锁尚未确认")
    try:
        if destination.exists():
            raise SystemExit("快照已存在，请用带后缀的新 UTC 快照标识")
        stage = Path(mkdtemp(prefix=".building-", dir=SNAPSHOTS))
        try:
            working = stage / args.date
            discover(working)
            collect_checked(working, args)
            normalize(working)
            analyze(working)
            make_catalog(working, stage)
            make_report(working, stage)
            if not checked_validation(working, stage):
                raise RuntimeError("验收失败")
            for name in ("catalog", "reports", "diagrams"):
                shutil.copytree(stage / name, working / "publication" / name)
            working.rename(destination)
            publish(destination, stage)
        except (Exception, KeyboardInterrupt) as exc:
            failed_path = stage.with_name(".failed-" + stage.name.removeprefix(".building-"))
            stage.rename(failed_path)
            raise RuntimeError(f"运行未完成，中间文件保存在 {failed_path}") from exc
        else:
            shutil.rmtree(stage)
    finally:
        lock.rmdir()


def main():
    parser = argparse.ArgumentParser(prog="atlas", description="SlowMoonShip Blockchain Schema Atlas")
    commands = parser.add_subparsers(dest="command", required=True)
    for cmd in ("discover", "collect", "normalize", "validate", "analyze", "generate-report", "generate-catalog", "run"):
        command = commands.add_parser(cmd)
        command.add_argument("--date", type=snapshot, default=now()[:10])
        if cmd in {"run", "collect"}:
            add_collection_options(command)
        if cmd == "validate":
            command.add_argument("--verify-hashes", action="store_true")
    modeling = commands.add_parser("modeling", help="从封版快照离线生成 V0.2")
    modeling.add_argument("--verify", action="store_true", help="重算并核验导出及已渲染图表")
    d = commands.add_parser("diff")
    d.add_argument("before", type=snapshot)
    d.add_argument("after", type=snapshot)
    d.add_argument("--output")
    args = parser.parse_args()
    if args.command == "modeling":
        from .modeling.pipeline import run
        return run(verify=args.verify)
    if args.command == "diff":
        result = diff(SNAPSHOTS / args.before, SNAPSHOTS / args.after)
        if args.output:
            write(Path(args.output), result)
        else:
            print(canonical(result))
        return
    if args.command == "run":
        if args.sql_samples and not args.project:
            parser.error("--sql-samples requires --project or ATLAS_BQ_PROJECT")
        return full(args)
    root = SNAPSHOTS / args.date
    verifying = args.command == "validate" and args.verify_hashes
    if (root / "manifest.json").exists() and not verifying:
        raise SystemExit("已发布快照为只读；离线复算请复制 ODS 到新快照目录")
    if args.command in {"discover", "collect"} and (root / "ods/collection.json").exists():
        raise SystemExit("已完成采集的快照不能覆盖；请使用新的 UTC 快照标识")
    if args.command == "collect":
        return collect_checked(root, args)
    if args.command == "validate":
        if args.verify_hashes:
            failures = verify_hashes(root)
            print(canonical({"snapshot": root.name, "failed_checksums": failures}))
            if failures:
                raise SystemExit(1)
            return
        if not checked_validation(root):
            raise SystemExit(1)
        for name in ("catalog", "reports", "diagrams"):
            shutil.copytree(ROOT / name, root / "publication" / name)
        mark_latest(root)
        return
    operations = dict(discover=discover, normalize=normalize, analyze=analyze,
                      **{"generate-catalog": make_catalog, "generate-report": make_report})
    operations[args.command](root)


if __name__ == "__main__":
    main()
