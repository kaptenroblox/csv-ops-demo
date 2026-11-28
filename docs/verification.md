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

## Pending or outside this check

- Remote GitHub repository creation, publication, and GitHub Actions execution. The supplied CI matrix is a configuration, not evidence of passing tests on Python 3.11–3.13.
- Browser visual inspection: the browser connection failed and Computer Use stopped because current URL confidence was insufficient. No claim of visual browser verification is made.
- Large-file performance, multi-user operation, platform-specific import compatibility, real customer acceptance, conversion, and willingness to pay.
- Payment setup, contracts, customer data-processing agreements, and paid customer delivery.

New third-party expenditure for this work: **Rp0** against the **Rp2,000,000** cap. This excludes the user's existing subscriptions and device costs. No buyer has paid for this demo or pilot.
