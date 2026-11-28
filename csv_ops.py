"""Local, deterministic CSV validation. Python 3.11+; no network or dependencies.

run_pipeline(input_path, schema_path, output_dir, *, delimiter=None, force=False)
returns the JSON-compatible summary. Invalid rows are quarantined, never repaired.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from datetime import date
from decimal import Decimal, InvalidOperation
import html
import hashlib
import io
import json
from pathlib import Path
import re
import tempfile
import os
import sys

VERSION = "0.1.0"
OUTPUT_NAMES = ("cleaned.csv", "rejected.csv", "report.json", "report.html")
RESERVED = {"__source_row", "__reasons"}
NUMBER = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\Z", re.ASCII)


class ValidationError(ValueError):
    """A structural input, schema, or output error (no result should be used)."""


def load_schema(path, *, content=None):
    try:
        schema = json.loads(content.decode("utf-8-sig") if content is not None else Path(path).read_text(encoding="utf-8-sig"))
    except (ValueError, OSError, UnicodeError) as exc:
        raise ValidationError(f"Cannot read schema: {exc}") from exc
    if not isinstance(schema, dict) or set(schema) - {"fields", "unique_key", "delimiter"}:
        raise ValidationError("Schema must contain fields and optional unique_key/delimiter only")
    fields = schema.get("fields")
    if not isinstance(fields, dict) or not fields:
        raise ValidationError("Schema fields must be a nonempty object")
    for name, rule in fields.items():
        if not isinstance(name, str) or not name.strip() or name in RESERVED:
            raise ValidationError("Invalid schema column name")
        if not isinstance(rule, dict) or set(rule) - {"type", "required", "trim", "min", "max"}:
            raise ValidationError(f"Unknown rule for column {name}")
        if not isinstance(rule.get("type", "string"), str) or rule.get("type", "string") not in {"string", "decimal", "integer", "date"}:
            raise ValidationError(f"Unsupported type for {name}")
        for flag in ("required", "trim"):
            if flag in rule and not isinstance(rule[flag], bool):
                raise ValidationError(f"{name}.{flag} must be boolean")
        for bound in ("min", "max"):
            if bound in rule:
                if rule.get("type") not in {"decimal", "integer"}:
                    raise ValidationError(f"Numeric bound requires numeric type: {name}")
                try:
                    if isinstance(rule[bound], bool) or not Decimal(str(rule[bound])).is_finite():
                        raise ValueError()
                except (InvalidOperation, ValueError):
                    raise ValidationError(f"Invalid bound for {name}")
        if "min" in rule and "max" in rule and Decimal(str(rule["min"])) > Decimal(str(rule["max"])):
            raise ValidationError(f"Minimum exceeds maximum for {name}")
    key = schema.get("unique_key", [])
    if not isinstance(key, list) or any(not isinstance(k, str) or k not in fields for k in key) or len(set(key)) != len(key):
        raise ValidationError("unique_key must be a list of distinct schema columns")
    return schema


def safe_cell(value):
    """Prefix formula-like text with apostrophe, preserving strict numeric values.

    Applies to headers, cleaned and rejected exports. CSV is therefore a safe
    spreadsheet-viewing export, not a byte-for-byte roundtrip representation.
    JSON reports count altered cells; original source is never modified.
    """
    candidate = value.lstrip()
    risky = (candidate.startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")))
    if risky and not NUMBER.fullmatch(value):
        return "'" + value, 1
    return value, 0


def check_row(values, fields):
    reasons = []
    for name, rule in fields.items():
        value = values[name]
        if not value:
            if rule.get("required", False):
                reasons.append(f"{name}:required")
            continue
        kind = rule.get("type", "string")
        if kind in {"decimal", "integer"}:
            try:
                if not NUMBER.fullmatch(value):
                    raise InvalidOperation()
                number = Decimal(value)
                if not number.is_finite() or (kind == "integer" and number != number.to_integral_value()):
                    raise InvalidOperation()
                if "min" in rule and number < Decimal(str(rule["min"])):
                    reasons.append(f"{name}:below_min")
                if "max" in rule and number > Decimal(str(rule["max"])):
                    reasons.append(f"{name}:above_max")
            except InvalidOperation:
                reasons.append(f"{name}:invalid_{kind}")
        elif kind == "date":
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value, re.ASCII):
                    raise ValueError()
                date.fromisoformat(value)
            except ValueError:
                reasons.append(f"{name}:invalid_date")
    return reasons


def html_report(report):
    esc = lambda value: html.escape(str(value), quote=True)
    reasons = "".join(f"<tr><td>{esc(k)}</td><td>{v}</td></tr>" for k, v in report["reasons"].items())
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CSV Ops — Quality report</title><style>
body{{font:16px/1.6 system-ui,sans-serif;color:#152b3e;background:#f2f6f8;margin:0}}main{{max-width:960px;margin:auto;padding:40px 24px}}
.badge{{color:#08786b;font-weight:700}}h1{{font-size:36px;line-height:1.2}}.cards{{display:flex;gap:16px;flex-wrap:wrap}}.card{{background:white;border:1px solid #dce6ec;border-radius:12px;padding:20px;flex:1;min-width:150px}}.card b{{display:block;font-size:34px}}
table{{width:100%;border-collapse:collapse;background:white}}th,td{{text-align:left;border-bottom:1px solid #dce6ec;padding:12px}}code{{overflow-wrap:anywhere}}a{{color:#006c61}}.note{{padding:16px;background:#e2efed;border-radius:10px}}footer{{color:#526773;margin-top:32px}}
</style><main><div class="badge">CSV OPS / LOCAL PROCESSING</div><h1>Operational quality report</h1>
<p>Source: <code>{esc(report["input_file"])}</code> · Schema: <code>{esc(report["schema_file"])}</code></p>
<div class="cards"><div class="card">Input records<b>{report["input_rows"]}</b></div><div class="card">Accepted<b>{report["accepted_rows"]}</b></div><div class="card">Quarantined<b>{report["rejected_rows"]}</b></div></div>
<h2>Exceptions to review</h2><p>One record can have multiple reasons. No missing values were guessed.</p>
<table><thead><tr><th>Rule</th><th>Records affected</th></tr></thead><tbody>{reasons or '<tr><td>No exceptions</td><td>0</td></tr>'}</tbody></table>
<h2>Export controls</h2><div class="note">All records with duplicate nonempty keys are quarantined, including the first occurrence. Trimming occurs only where the schema enables it. Formula-like text receives a leading apostrophe in CSV exports; strict numeric negatives remain numeric.</div>
<p>Trimmed cells: <b>{report["trimmed_cells"]}</b> · Formula-protected cells across CSV exports: <b>{report["formula_protected_cells"]}</b></p>
<p><a href="cleaned.csv">Accepted CSV</a> · <a href="rejected.csv">Quarantined CSV</a> · <a href="report.json">Machine-readable report</a></p>
<footer>CSV Ops {VERSION} · Source input remains unchanged. This is a validation report, not an accounting reconciliation or certification.</footer></main></html>'''


def run_pipeline(input_path, schema_path, output_dir, *, delimiter=None, force=False):
    source, schema_path, destination = Path(input_path).resolve(), Path(schema_path).resolve(), Path(output_dir).resolve()
    try:
        schema_bytes = schema_path.read_bytes()
    except OSError as exc:
        raise ValidationError(f"Cannot read schema: {exc}") from exc
    schema = load_schema(schema_path, content=schema_bytes)
    targets = [destination / name for name in OUTPUT_NAMES]
    if any(p.resolve() in {source, schema_path} for p in targets):
        raise ValidationError("Output would overwrite source input or schema")
    if any(p.exists() and p.is_dir() for p in targets):
        raise ValidationError("An output file path is an existing directory")
    if not force and any(p.exists() for p in targets):
        raise ValidationError("Output files already exist; choose a new directory or pass --force")
    try:
        source_bytes = source.read_bytes()
        raw = source_bytes.decode("utf-8-sig")
    except (OSError, UnicodeError) as exc:
        raise ValidationError(f"Cannot read UTF-8 source: {exc}") from exc
    if not raw.strip():
        raise ValidationError("Input is empty")
    chosen = delimiter if delimiter is not None else schema.get("delimiter")
    if chosen is None:
        # A header is enough to distinguish supported separators; do not infer from dirty rows.
        try:
            chosen = csv.Sniffer().sniff(raw.splitlines()[0], delimiters=",;\t|").delimiter
        except csv.Error:
            chosen = ","
    if not isinstance(chosen, str) or len(chosen) != 1 or chosen in '\r\n"':
        raise ValidationError("Delimiter must be one character other than quote or newline")
    reader = csv.reader(io.StringIO(raw, newline=""), delimiter=chosen, strict=True)
    records = []
    trimmed = 0
    try:
        headers = next(reader)
        if any(not h.strip() for h in headers) or len(headers) != len(set(headers)) or RESERVED.intersection(headers):
            raise ValidationError("Headers must be nonempty, distinct, and not reserved (__source_row/__reasons)")
        exported_headers = [safe_cell(h)[0] for h in headers] + ["__source_row", "__reasons"]
        if len(exported_headers) != len(set(exported_headers)):
            raise ValidationError("Headers collide after formula protection in CSV exports")
        missing = set(schema["fields"]) - set(headers)
        if missing:
            raise ValidationError("Missing schema columns: " + ", ".join(sorted(missing)))
        for row in reader:
            line = reader.line_num
            if len(row) != len(headers):
                raise ValidationError(f"Malformed record ending at source line {line}: expected {len(headers)} fields, got {len(row)}")
            original = dict(zip(headers, row))
            values = original.copy()
            for name, rule in schema["fields"].items():
                if rule.get("trim", False):
                    values[name] = values[name].strip()
                    trimmed += values[name] != original[name]
            records.append((line, original, values, check_row(values, schema["fields"])))
    except (csv.Error, StopIteration) as exc:
        raise ValidationError(f"Malformed CSV near source line {reader.line_num}: {exc}") from exc
    keys = schema.get("unique_key", [])
    key_counts = Counter(tuple(v[k] for k in keys) for _, _, v, _ in records if keys and all(v[k] for k in keys))
    for _, _, values, reasons in records:
        if keys and all(values[k] for k in keys) and key_counts[tuple(values[k] for k in keys)] > 1:
            reasons.append("duplicate_key")
    reason_counts = Counter(reason for _, _, _, reasons in records for reason in reasons)
    report = {
        "version": VERSION, "input_file": source.name, "schema_file": schema_path.name,
        "input_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "schema_sha256": hashlib.sha256(schema_bytes).hexdigest(),
        "delimiter": chosen, "input_rows": len(records),
        "accepted_rows": sum(not reasons for _, _, _, reasons in records),
        "rejected_rows": sum(bool(reasons) for _, _, _, reasons in records),
        "trimmed_cells": trimmed, "formula_protected_cells": 0,
        "reasons": dict(sorted(reason_counts.items())),
        "source_row_policy": "Physical source line at end of CSV record; header is line 1.",
        "duplicate_policy": "Quarantine every record sharing a nonempty composite key, after configured trimming.",
        "formula_policy": "Prefix formula-like text with apostrophe in all CSV exports, including headers; preserve strict numeric values.",
        "outputs": list(OUTPUT_NAMES),
    }
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".csv-ops-", dir=destination) as staging:
        staging = Path(staging)
        for filename, rejected in (("cleaned.csv", False), ("rejected.csv", True)):
            with (staging / filename).open("w", encoding="utf-8-sig", newline="") as handle:
                writer = csv.writer(handle)
                def write(values):
                    protected = [safe_cell(v) for v in values]
                    report["formula_protected_cells"] += sum(n for _, n in protected)
                    writer.writerow([v for v, _ in protected])
                write(headers + (["__source_row", "__reasons"] if rejected else []))
                for line, original, values, reasons in records:
                    if bool(reasons) == rejected:
                        write([original[h] if rejected else values[h] for h in headers] + ([str(line), ";".join(reasons)] if rejected else []))
        (staging / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        (staging / "report.html").write_text(html_report(report), encoding="utf-8", newline="\n")
        for target in targets:
            if target.exists() and not force:
                raise ValidationError("Output appeared during processing; refusing overwrite")
        for target in targets:
            os.replace(staging / target.name, target)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate a UTF-8 CSV locally; quarantine invalid rows and write CSV/JSON/HTML reports.")
    parser.add_argument("--input", required=True, help="Source CSV (never modified)")
    parser.add_argument("--schema", required=True, help="JSON validation schema")
    parser.add_argument("--output", required=True, help="Destination directory")
    parser.add_argument("--delimiter", help="Single separator; otherwise schema or header sniffing")
    parser.add_argument("--force", action="store_true", help="Replace existing result files")
    args = parser.parse_args(argv)
    try:
        report = run_pipeline(args.input, args.schema, args.output, delimiter=args.delimiter, force=args.force)
    except (ValidationError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
