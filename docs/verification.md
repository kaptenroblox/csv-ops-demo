# Verification record

Checked 28 November 2026 (WIB), on Windows with Python 3.14.

## Completed

- 11 automated unit tests passed, including malformed schema, invalid calendar dates and decimals, valid negative numeric exports, composite duplicate quarantine, legitimate order-line preservation, formula protection, HTML escaping, header collision detection, explicit empty delimiter rejection, malformed CSV, and no-overwrite behavior.
- The documented CLI completed on the supplied synthetic input.
- A fresh run produced byte-identical outputs to all four committed sample outputs.
- Record accounting was checked independently: 13 input = 6 accepted + 7 quarantined; output CSV record counts match the JSON report.
- Input and schema SHA256 values match their original bytes.
- Relative Markdown links and HTML report links resolve locally. The sample HTML has no script, iframe, or inline event-handler tags.
- Sales/privacy documentation and core implementation received a separate agent review. Two discovered defects were fixed and covered by regression tests before packaging.

## Remote publication verification

- Complete 23-file package published to `kaptenroblox/csv-ops-demo`; all paths and Git blob hashes were compared with local files at commit `9421856ecdc54913b294718fd64e5cbfe7a8a31e` before the CI runtime update. No missing, extra, or unexpected differing file was found.
- [First GitHub Actions run](https://github.com/kaptenroblox/csv-ops-demo/actions/runs/46093843950): all four jobs succeeded on Python 3.11, 3.12, 3.13 and 3.14, including regression tests and the documented sample CLI.
- GitHub rendered the README and the pilot request form. Required fields and the synthetic-data warning were verified without submitting an issue.
- Checkout/setup-python are updated to v6 for Node 24; inspect [the latest CI run](https://github.com/kaptenroblox/csv-ops-demo/actions/workflows/test.yml) for its exact revision.

## Pending or outside this check

- Visual layout inspection of the generated local HTML report remains outside this check. GitHub README and form rendering were verified separately.
- Large-file performance, multi-user operation, platform-specific import compatibility, real customer acceptance, conversion, and willingness to pay.
- Payment setup, contracts, customer data-processing agreements, and paid customer delivery.

New third-party expenditure for this work: **Rp0** against the **Rp2,000,000** cap. This excludes the user's existing subscriptions and device costs. No buyer has paid for this demo or pilot.
