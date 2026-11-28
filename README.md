# CSV Ops

**Turn a recurring CSV export into accepted records, a review queue, and an operational quality report.**

A local, configurable Python demo for agencies and e-commerce operations teams. No account, AI API, or dataset upload is required. The supplied data is entirely synthetic. The program uses deterministic validation rules rather than asking a language model to guess missing values.

**Status:** technical demo, version 0.1.0. The underlying problem is supported by public evidence; customer demand, willingness to pay, and revenue for this offer have not yet been validated. See [market evidence](docs/market-validation.md).

## See the result

Open [the sample HTML report](demo_output/report.html), or inspect [accepted records](demo_output/cleaned.csv), [quarantined records](demo_output/rejected.csv), and [report JSON](demo_output/report.json). Download the HTML with the other three files into the same directory to use its relative links; GitHub's code view does not render the report as a web app.

The sample contains **13 records: 6 accepted, 7 quarantined**. Two different line items under the same order remain valid. Both occurrences of a conflicting composite key are quarantined for review. No record is silently discarded.

## Run it locally

Requires **Python 3.11 or newer**. No packages to install. Download this project, extract it, and open a terminal in its directory.

```powershell
python csv_ops.py --input sample_data/orders.csv --schema sample_data/schema.json --output runs/first-demo
```

Open `runs/first-demo/report.html` in your browser. For another run, use a new output directory. Replacing existing result files requires an explicit `--force`; input and schema are protected from replacement even with that flag. Do not run two processes into the same output directory.

```powershell
python -m unittest discover -s tests -v
```

## What it checks

- Required values, numeric formats and bounds, integers, and ISO calendar dates.
- Whitespace trimming only for fields where the schema enables it.
- Configurable composite duplicate keys: every nonempty conflicting key is quarantined, including its first occurrence.
- UTF-8 with optional BOM; comma, semicolon, tab, or pipe header detection. Explicit delimiter selection is available.
- Missing, empty, duplicate or reserved headers, malformed records, and unsupported schema rules produce a structural error rather than a partial success result.
- Extra columns are retained; all columns declared in the schema must be present in the header, even if their values are optional.

This is a quality preflight for a generic order-line export. It is **not a Shopify/WooCommerce importer**, financial reconciliation, or certification. The sample's `amount` is validated as supplied; it is not inferred to be revenue or summed across currencies.

## Configure a workflow

```json
{
  "fields": {
    "order_id": {"type": "string", "required": true, "trim": true},
    "line_id": {"type": "string", "required": true, "trim": true},
    "amount": {"type": "decimal", "required": true, "min": "0"}
  },
  "unique_key": ["order_id", "line_id"],
  "delimiter": ","
}
```

Supported types are `string` (default), `decimal`, `integer`, and `date` (`YYYY-MM-DD`). Numeric formats use a decimal point, permit scientific notation, and do not accept currency symbols or thousands separators. Identifiers remain strings, including leading zeroes. `required` and `trim` default to false. `min` and `max` apply to numeric types. An empty `unique_key` disables duplicate-key checking. The CLI `--delimiter` overrides the schema.

Choose keys from the actual meaning of a record: `order_id` alone is usually insufficient for order-line data. Missing key components are not matched as duplicates; mark key fields required when needed.

## Outputs and audit limits

| File | Content |
| --- | --- |
| `cleaned.csv` | Accepted records in source order with configured trimming and spreadsheet-export protection |
| `rejected.csv` | Original field values subject to spreadsheet-export protection, plus `__source_row` and `__reasons` |
| `report.json` | Counts, reason totals, transformation counts, input/schema hashes and policies |
| `report.html` | Local quality report and links to the three other files |

`__source_row` is the physical source line where a record ends; multiline records can span lines. Accepted exports do not have a per-row source-number column. One rejected record can have several reasons, so the reason total can exceed the number of rejected records. Rejected rows retain their original whitespace; accepted rows use configured trimming. The source file is never edited.

Formula-like text beginning with `=`, `+`, `-`, or `@` after leading whitespace, and leading tab/newline/control cases covered by the exporter, receives an apostrophe in CSV exports, including headers. Strict numeric values such as `-12.50` are preserved. This changes export cell values; use the original input for exact recovery. This is a spreadsheet-viewing precaution, not a guarantee across every spreadsheet's import/re-save behavior. HTML content is escaped. Outputs can still contain sensitive input data.

The implementation reads files into memory. It has not been benchmarked for large datasets, reviewed for regulated processing, or deployed as a multi-user service. Use only local, authorized input. See [privacy](docs/privacy.md) and [acceptance criteria](docs/acceptance.md).

## Buy implementation and support

**Pilot price hypothesis: US$250 for one agreed CSV format and local workflow.** Includes configured rules, output/report setup, instructions, and one correction round against agreed acceptance criteria. The free MIT demo is usable without a purchase; the service fee pays for customization and delivery.

[Request a CSV operations pilot](https://github.com/kaptenroblox/csv-ops-demo/issues/new?template=pilot-request.yml). Provide synthetic examples only. No real customer records, credentials, or confidential files. A request is not an order or contract. Scope, timing, data handling, and payment terms must be agreed before paid work starts. There is no active checkout and no automatic subscription.

See the [full offer in Indonesian and English](docs/offer.md). Additional schemas, integrations, hosting, and maintenance are quoted separately. There are no customer testimonials or measured time-saving claims yet.

Repository owners can use the [sales kit](docs/sales-kit.md) for a concise pilot description, discovery questions, and qualification checklist.

For an appropriate direct inquiry, see the [payment and invoice flow](docs/payment-flow.md). Marketplace-sourced buyers stay within their platform's communication and payment rules. The [first-buyer plan](docs/first-buyer-plan.md) explains the permitted acquisition channels. No public payment link or checkout is active.

## Untuk pengguna Indonesia

CSV Ops memeriksa kualitas ekspor CSV secara lokal, memisahkan baris yang lolos dan yang perlu ditinjau, lalu membuat laporan operasional. Demo memakai data sintetis. Kolom kosong tidak ditebak dan baris duplikat dikarantina, bukan otomatis dihapus. Lihat [penawaran pilot](docs/offer.md), [validasi pasar](docs/market-validation.md), dan [privasi](docs/privacy.md).

## Development and license

Python standard library only. [GitHub Actions](https://github.com/kaptenroblox/csv-ops-demo/actions/workflows/test.yml) tests Python 3.11–3.14; check the latest run for the published revision. See [contribution instructions](CONTRIBUTING.md). The public demo is available under the [MIT license](LICENSE). Custom-work rights and support obligations require a separate agreement.
