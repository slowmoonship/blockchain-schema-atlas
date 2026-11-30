import gzip
import re
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from threading import Lock, local
from urllib.parse import parse_qs, quote, unquote, urlparse

import google.auth
import requests
from google.auth.transport.requests import AuthorizedSession
from google.cloud import bigquery

from .common import CONFIG, now, read, write

API = "https://bigquery.googleapis.com/bigquery/v2"
MIB = 1024**2
RUN_BUDGET = 1024 * MIB
DATASET = r"[A-Za-z0-9_]+"
PROJECT = r"[a-z0-9-]+"
PUBLIC_NAME = re.compile(r"(?:^crypto_|blockchain|^web3_|(?:^|\.)crypto_|^0g_|^mantra_|^base_mainnet)")


class Metadata:
    def __init__(self):
        self.credentials, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/bigquery.readonly",
                                                          "https://www.googleapis.com/auth/cloud-platform"])
        self.per_thread = local()
        self.calls = Counter()
        self.errors = []
        self.lock = Lock()

    def error(self, operation, target, reason, status=None):
        with self.lock:
            self.errors.append(dict(operation=operation, target=target, reason=reason,
                                    http_status=status, collected_at=now()))

    def get(self, operation, path, target, params=None, endpoint=API):
        if not hasattr(self.per_thread, "session"):
            self.per_thread.session = AuthorizedSession(self.credentials, max_refresh_attempts=0)
        for attempt in range(3):
            with self.lock:
                self.calls[operation] += 1
            try:
                resp = self.per_thread.session.get(endpoint + path, params=params, timeout=20, allow_redirects=False)
                if resp.ok:
                    body = resp.json()
                    if isinstance(body, dict):
                        return body
                    self.error(operation, target, "malformed_response", resp.status_code)
                    return None
                code = resp.status_code
                try:
                    error = resp.json().get("error", {})
                except (ValueError, AttributeError):
                    error = {}
                reason = ",".join(x.get("reason", "") for x in error.get("errors", []))
                reason = reason or f"HTTP_{code}"
                if code == 400 and "is unlinked" in error.get("message", ""):
                    reason = "linked_dataset_unlinked"
                if code not in {429, 500, 502, 503, 504}:
                    break
            except (requests.RequestException, google.auth.exceptions.GoogleAuthError, ValueError) as exc:
                code, reason = None, type(exc).__name__
            if attempt < 2:
                self.error(operation + "_retry", target, reason, code)
                from time import sleep
                sleep(2 ** attempt)
        self.error(operation, target, reason, code)
        return None

    def pages(self, operation, path, target, key, root, hidden=False):
        items, token, seen, index = [], None, set(), 0
        while True:
            params = {"maxResults": 200 if key == "datasets" else 1000}
            if hidden:
                params["all"] = "true"
            if token:
                params["pageToken"] = token
            result = self.get(operation, path, target, params)
            if result is None:
                return items, False
            index += 1
            write(root / f"{index:04}.json", result)
            ref_key = "datasetReference" if key == "datasets" else "tableReference"
            expected_kind = "bigquery#" + ("datasetList" if key == "datasets" else "tableList")
            page = result.get(key, [])
            token = result.get("nextPageToken")
            if (result.get("kind") != expected_kind or not isinstance(page, list)
                or any(not valid_list_item(v, ref_key, target) for v in page)
                or (token is not None and not isinstance(token, str))):
                self.error(operation, target, "malformed_list_page")
                return items, False
            items.extend(page)
            if not token:
                return items, True
            if token in seen:
                self.error(operation, target, "repeated_page_token")
                return items, False
            seen.add(token)


def valid_list_item(item, ref_key, target):
    if not isinstance(item, dict) or not isinstance(item.get(ref_key), dict):
        return False
    ref = item[ref_key]
    project, dataset = ref.get("projectId"), ref.get("datasetId")
    if not isinstance(project, str) or not isinstance(dataset, str) or not re.fullmatch(PROJECT, project):
        return False
    if ref_key == "datasetReference":
        return bool(re.fullmatch(rf"(?:{PROJECT}\.)?{DATASET}", dataset))
    name = ref.get("tableId")
    return (f"{project}.{dataset}" == target and isinstance(name, str) and bool(name)
            and not any(c in name for c in ("/", "\\", ".", chr(0))))


def source_ids(text, label):
    decoded = unquote(unescape(text))
    projects = r"bigquery-public-data|goog-blockchain|base-data-pdp|lakehouse-public-data|nodely-data-pub|crypto-stellar|classix-etc-data|web3-publicgoods"
    result = set()
    if label != "community":
        for project, dataset in re.findall(rf"\b({projects})[.:]({DATASET})(?![-\w])", decoded):
            if project != "bigquery-public-data" or PUBLIC_NAME.search(dataset):
                result.add(f"{project}.{dataset}")
        for project, dataset in re.findall(rf"!1s({projects})!2s({DATASET})(?![-\w])", decoded):
            if project != "bigquery-public-data" or PUBLIC_NAME.search(dataset) or label == "supported":
                result.add(f"{project}.{dataset}")
        for dataset in re.findall(r"/marketplace/product/bigquery-public-data/(crypto-[a-z0-9-]+)", decoded):
            result.add(f"bigquery-public-data.{dataset.replace('-', '_')}")
    else:
        for link in re.findall(r"https://console\.cloud\.google\.com/bigquery\?[^)\s]+", decoded):
            query = parse_qs(urlparse(link).query)
            if "p" in query and "d" in query:
                result.add(query["p"][0] + "." + query["d"][0])
    return sorted(result)


def discover(root):
    config = read(CONFIG / "discovery.json")
    ods = root / "ods/discovery"
    ods.mkdir(parents=True, exist_ok=True)
    api = Metadata()
    candidates = defaultdict(set)
    source_log = {}
    registries = {}
    historical_names = set(config["historic"])

    def fetch(item):
        name, url = item
        entry = dict(url=url, collected_at=now(), dataset_ids=[])
        try:
            response = requests.get(url, timeout=25)
            entry.update(http_status=response.status_code, resolved_url=response.url)
            (ods / f"{name}.gz").write_bytes(gzip.compress(response.content, mtime=0))
            response.raise_for_status()
            entry["dataset_ids"] = source_ids(response.text, name)
            if name == "locations":
                entry["legacy_listings"] = sorted(set(re.findall(
                    r'https://console\.cloud\.google\.com/(?:bigquery/)?(?:analytics-hub|bigquery/sharing)[^"<> ]+',
                    unescape(response.text))))
        except requests.RequestException as exc:
            api.error("fetch_source", name, type(exc).__name__, entry.get("http_status"))
        return name, entry

    def list_project(project):
        items, complete = api.pages("list_datasets", f"/projects/{project}/datasets", project,
                                    "datasets", ods / "projects" / project)
        return project, items, complete

    with ThreadPoolExecutor(max_workers=8) as pool:
        for key, entry in pool.map(fetch, config["sources"].items()):
            source_log[key] = entry
            for identifier in entry["dataset_ids"]:
                candidates[identifier].add(key)
        projects = set(config["projects"]) | {x.split(".")[0] for x in candidates}
        for project, entries, complete in pool.map(list_project, sorted(projects)):
            found = set()
            for entry in entries:
                ref = entry["datasetReference"]
                owner, name = ref["projectId"], ref["datasetId"]
                if "." in name:  # BigQuery Explorer can return cross-project links.
                    owner, name = name.rsplit(".", 1)
                identifier = f"{owner}.{name}"
                found.add(identifier)
                if (PUBLIC_NAME.search(name) or project in {"base-data-pdp", "hedera-etl", "xrpledgerdata", "nodely-data-pub", "crypto-stellar", "classix-etc-data"}
                        or (project == "goog-blockchain" and any(name.startswith(x) for x in historical_names))):
                    candidates[identifier].add("api:" + project)
            registries[project] = dict(complete=complete, visible_count=len(found),
                                       candidates=sorted(found & candidates.keys()))
    sharing = {}
    listing_resources = dict(config.get("sharing_listings", {}))
    for link in source_log.get("locations", {}).get("legacy_listings", []):
        if "/projects/" in link:
            resource = "projects/" + link.split("/projects/", 1)[1]
            listing_resources["locations:" + resource.rsplit("/", 1)[-1]] = resource
    for key, resource in sorted(listing_resources.items()):
        raw = api.get("get_sharing_listing", "/" + resource, key,
                      endpoint="https://analyticshub.googleapis.com/v1")
        if raw is not None:
            backing = raw.get("bigqueryDataset", {}).get("dataset")
            sharing[key] = {"name": raw.get("name"), "bigquery_dataset": backing,
                            "collected_at": now()}
            match = re.fullmatch(rf"projects/({PROJECT})/datasets/({DATASET})", backing or "")
            if match:
                candidates[".".join(match.groups())].add(key.split(":")[0] + ":sharing_api")
    for identifier, (source, _) in config["candidates"].items():
        candidates[identifier].add(source + ":curated")
    for stem in config["historic"]:
        for region in ("us", "eu"):
            candidates[f"goog-blockchain.{stem}_{region}"].add("locations:historical_identifier_probe")

    write(ods / "registry.json", dict(candidates=dict((k, sorted(v)) for k, v in candidates.items()),
                                       sources=source_log, project_listing=registries, sharing_listings=sharing,
                                       network_announcements=config["announcements"], calls=dict(api.calls),
                                       errors=sorted(api.errors, key=lambda e: (e["operation"], e["target"])),
                                       collected_at=now()))


def checks_sql(root, project, options):
    result = dict(enabled=options > 0, max_query_bytes=100 * MIB, max_total_bytes=RUN_BUDGET,
                  dry_runs=0, submitted=0, total_bytes_billed=0, total_bytes_processed=0,
                  billed_totals_complete=True, billing_currency_amount=None, checks=[])
    if not 0 <= options <= 10:
        raise ValueError("expected zero to ten metadata SQL samples")
    status = read(root / "ods/collection.json")
    if not options:
        return result
    client = bigquery.Client(project=project)
    priority = ["bigquery-public-data.crypto_bitcoin", "bigquery-public-data.goog_blockchain_ethereum_mainnet_us",
                "bigquery-public-data.crypto_solana_mainnet_us", "bigquery-public-data.crypto_multiversx_mainnet_eu"]
    complete = [k for k, v in status["datasets"].items() if v["list_complete"] and v["get_dataset"]]
    targets = sorted(complete, key=lambda k: (priority.index(k) if k in priority else len(priority), k))
    for fq in targets[:options]:
        submitted = False
        remaining = RUN_BUDGET - result["total_bytes_billed"]
        cap = min(100 * MIB, remaining)
        if cap <= 0 or not result["billed_totals_complete"]:
            break
        if not re.fullmatch(rf"{PROJECT}\.{DATASET}", fq):
            raise ValueError("invalid dataset identifier")
        raw = read(root / "ods/datasets" / fq / "get.json")
        location = raw.get("location")
        check = dict(dataset=fq, location=location, cap=cap, collected_at=now())
        result["checks"].append(check)
        query = f"SELECT table_name, table_type, ddl FROM `{fq}.INFORMATION_SCHEMA.TABLES` ORDER BY table_name"
        check["query"] = query
        if not location:
            check["error"] = "unknown_location"
            continue
        job = None
        try:
            cfg = bigquery.QueryJobConfig(dry_run=True, use_query_cache=False, maximum_bytes_billed=cap)
            result["dry_runs"] += 1
            dry = client.query(query, job_config=cfg, retry=None, job_retry=None, location=location, timeout=20)
            check["dry_run_bytes"] = dry.total_bytes_processed
            if dry.total_bytes_processed is None or dry.total_bytes_processed > cap:
                check["error"] = "dry_run_estimate_missing_or_over_cap"
                continue
            cfg.dry_run = False
            result["submitted"] += 1
            submitted = True
            check["submission_state"] = "pending"
            # If interrupted, the journal must show a job could have been accepted.
            write(root / "ods/sql/usage.json", {**result, "billed_totals_complete": False})
            job = client.query(query, job_config=cfg, retry=None, job_retry=None, location=location, timeout=20)
            records = [dict(r) for r in job.result(timeout=45, retry=None, job_retry=None)]
            write(root / "ods/sql" / f"{fq}.json", records)
            listed = set(status["datasets"][fq]["listed_ids"])
            sql_ids = {r["table_name"] for r in records}
            check.update(api_only=sorted(listed - sql_ids), sql_only=sorted(sql_ids - listed),
                         rows=len(records))
        except Exception as exc:
            check["error"] = type(exc).__name__
        finally:
            if submitted:
                check["submission_state"] = "observed" if job is not None else "unknown"
            if job is not None:
                check.update(job_id=job.job_id, total_bytes_billed=job.total_bytes_billed,
                             total_bytes_processed=job.total_bytes_processed)
                if job.total_bytes_billed is None:
                    result["billed_totals_complete"] = False
                else:
                    result["total_bytes_billed"] += job.total_bytes_billed
                result["total_bytes_processed"] += job.total_bytes_processed or 0
            elif submitted:
                result["billed_totals_complete"] = False
            write(root / "ods/sql/usage.json", result)
    return result


def collect(root, billing_project, sql_samples, workers=8, resume=False):
    registry = read(root / "ods/discovery/registry.json")
    api = Metadata()
    path = root / "ods/collection.json"
    previous = read(path) if resume and path.exists() else {}
    previous_rows = previous.get("datasets", {})

    def dataset(fq):
        if fq in previous_rows:
            return fq, previous_rows[fq]
        project, name = fq.split(".")
        path = f"/projects/{project}/datasets/{name}"
        ods = root / "ods/datasets" / fq
        raw = api.get("get_dataset", path, fq)
        if raw is not None:
            ref = raw.get("datasetReference") or {}
            if (ref.get("projectId"), ref.get("datasetId")) == (project, name):
                write(ods / "get.json", raw)
            else:
                api.error("get_dataset", fq, "unexpected_dataset_reference")
                raw = None
        listed, complete = api.pages("list_tables", path + "/tables", fq, "tables", ods / "list")
        return fq, dict(get_dataset=raw is not None, list_complete=complete, collected_at=now(),
                        listed_ids=sorted({t["tableReference"]["tableId"] for t in listed}))

    def table(item):
        fq, name = item
        project, ds = fq.split(".")
        path = f"/projects/{project}/datasets/{ds}/tables/{quote(name, safe='')}"
        result = api.get("get_table", path, fq + "." + name, {"view": "FULL"})
        if result is not None:
            ref = result.get("tableReference") or {}
            if (ref.get("projectId"), ref.get("datasetId"), ref.get("tableId")) == (project, ds, name):
                write(root / "ods/tables" / fq / f"{name}.json", result)
            else:
                api.error("get_table", fq + "." + name, "unexpected_table_reference")
                result = None
        return fq, name, result is not None, now()

    with ThreadPoolExecutor(max_workers=workers) as pool:
        datasets = dict(pool.map(dataset, sorted(registry["candidates"])))
        work = [(ds, name) for ds, row in datasets.items() for name in row["listed_ids"] if ds not in previous_rows]
        for fq, name, success, observed in pool.map(table, work):
            if success:
                datasets[fq].setdefault("table_collected_at", {})[name] = observed
            datasets[fq].setdefault("collected_ids" if success else "failed_ids", []).append(name)

    errors = registry["errors"] + api.errors + [e for e in previous.get("errors", [])
                if e["operation"] in {"get_dataset", "list_tables", "get_table"}]
    counts = Counter(registry["calls"]) + api.calls
    if previous:
        counts += Counter(previous["metadata_api_calls"])
    status = dict(collected_at=now(), datasets=datasets, errors=sorted(errors, key=lambda e: (e["operation"], e["target"])),
                  metadata_api_calls=dict(counts))
    write(path, status)
    status["sql"] = previous.get("sql") or checks_sql(root, billing_project, sql_samples)
    if previous.get("auxiliary_probes"):
        status["auxiliary_probes"] = previous["auxiliary_probes"]
    for check in status["sql"]["checks"]:
        for key in ("error", "api_only", "sql_only"):
            if check.get(key):
                status["errors"].append(dict(operation="information_schema", target=check["dataset"],
                                             reason=key + ":" + str(check[key]), collected_at=check["collected_at"]))
    write(path, status)
