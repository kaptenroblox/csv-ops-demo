# CSV Ops sales kit

Prepared for the project owner. Repository access was confirmed on 28 November 2026; see [publication status](publishing.md) for upload and CI verification. No outreach, post, order, or payment has been made by preparing this kit. Do not describe the repository or request form as live until publication and access have been verified.

The following copy is ready to use once the repository is accessible and the owner chooses an appropriate posting channel. Follow that channel's rules; do not place unsolicited promotional comments in other projects' issues.

## English post

**Repeated CSV checks before your weekly operations report?**

CSV Ops is a local Python demo that checks agreed CSV rules and produces accepted rows, quarantined rows with source-line references and reasons, plus HTML and JSON quality reports. It supports required fields, configured duplicate keys, numeric/date rules, and opt-in trimming. Your original input is preserved, and the core workflow needs no AI API or dataset upload.

The MIT demo is free to use. I am testing a **US$250 fixed-scope implementation pilot** for one CSV schema: agreed validation rules, a repeatable local workflow, setup documentation, and one correction round against agreed acceptance criteria. Additional formats, integrations, hosting, and ongoing support require a separate quote. No subscription starts automatically.

This is data-quality tooling, not a financial audit. Scope, data handling, delivery timing, and acceptance are agreed before paid work starts. No time-saving, revenue, or sales outcome is guaranteed.

Interested? Describe your recurring problem, column names, approximate row count, and 2–3 invented example records in a pilot request. **Use synthetic examples only; never post customer data, real orders, credentials, or confidential files.**

**Pilot request:** [Request a CSV Ops pilot](https://github.com/kaptenroblox/csv-ops-demo/issues/new?template=pilot-request.yml).

## Versi singkat Indonesia

**Sering memeriksa CSV sebelum membuat laporan operasional mingguan?** CSV Ops memeriksa aturan kolom, nilai kosong, kunci duplikasi yang disepakati, angka, dan tanggal; hasilnya CSV lolos, CSV yang perlu diperiksa beserta alasan dan nomor baris sumber, serta laporan HTML/JSON. Pemrosesan inti berjalan lokal tanpa API AI atau upload dataset, dan input asli dipertahankan.

Demo MIT gratis. Harga uji pilot implementasi **US$250** mencakup satu schema, aturan yang disepakati, dokumentasi, dan satu putaran koreksi terhadap kriteria penerimaan. Integrasi, format tambahan, hosting, serta pemeliharaan ditawarkan terpisah. Belum ada bukti pelanggan atau transaksi; harga ini hipotesis yang diuji. Tidak ada langganan otomatis atau jaminan penghematan waktu maupun penghasilan.

**Permintaan pilot:** [Ajukan pilot](https://github.com/kaptenroblox/csv-ops-demo/issues/new?template=pilot-request.yml) dengan masalah, nama kolom, perkiraan volume, dan contoh sintetis. Jangan unggah data pelanggan, pesanan nyata, kredensial, atau berkas rahasia.

## Discovery questions

Ask these before estimating delivery or accepting real data:

1. What repeats in your CSV workflow, how often, and what goes wrong today?
2. What does one row represent: an order, an order line, a product, or something else? Which combination of columns should be unique?
3. Which columns are mandatory, and what are the exact date, decimal, quantity, and empty-value rules?
4. Which encoding and delimiter does the exporter use? Do formats change between batches?
5. Approximately how many rows and columns are in a typical and maximum batch? Can the workflow run locally in Python?
6. What synthetic input and expected output would demonstrate success? Which errors should halt processing rather than quarantine records?
7. Who reviews the exceptions and approves the final result? What current processing time could be measured during a pilot?
8. Do you have authority to process the source data, and can discovery use synthetic examples? If real data later becomes necessary, who agrees on private transfer, access, retention, and deletion?
9. Is a one-schema US$250 implementation pilot within your budget if the agreed scope fits? What would prevent you from proceeding?

Answers establish fit, not a purchase. Record objections accurately; do not count a positive comment as paid demand.

## Paid pilot agreement and acceptance

Before work starts, the owner and buyer must agree in writing on the single schema, rules, maximum tested volume, execution environment, synthetic acceptance fixtures, delivery timing, payment terms, and any private data handling. There is no checkout or payment link in this kit. An issue request is not an order.

Use [the offer](offer.md), [acceptance criteria](acceptance.md), and [privacy notes](privacy.md) for the complete scope. The buyer accepts delivery after the agreed fixtures classify correctly; input rows reconcile to accepted plus quarantined rows; quarantined rows carry source references and reasons; input preservation, documented export controls, and repeatability pass; and the running instructions work in the agreed environment.

One correction round covers mismatches against those agreed criteria. New schemas, rules, integrations, deployment, and recurring service require a separate scope. Accepted CSV records retain relative input order and original columns, with configured transformations; source-line metadata is provided only for quarantined records. Passing rules does not prove business or financial truth.

## Responses to common objections

| Objection | Suggested response |
|---|---|
| “I can clean this in Excel or OpenRefine for free.” | “That may already meet your needs. The free MIT demo is also available. The pilot fee covers configuring and testing your recurring rules and handing over a repeatable workflow. We should proceed only if that work is useful to you.” |
| “Why pay US$250 for free software?” | “The demo license is free. The proposed fee covers the agreed configuration, testing, documentation, and one correction round. It does not buy exclusive rights to the public demo.” |
| “Will this fix all of our data?” | “It checks the agreed rules and separates records that need review. It does not guess missing values or decide business truth. We can test your expected outcomes using synthetic fixtures before agreeing on scope.” |
| “Order IDs repeat in our exports.” | “An order may contain several legitimate lines. We first agree on row meaning and a composite key, such as order ID plus line ID. Repetition alone is not enough to delete a record.” |
| “Can we upload our orders here?” | “Please use synthetic examples in public issues. If real data becomes necessary later, authorization, a private transfer channel, access, retention, and deletion must be agreed first.” |
| “Can you connect our store or guarantee a deadline?” | “Direct integrations are outside this pilot. Timing is agreed after format, volume, environment, and acceptance are understood. A separate integration scope can be assessed.” |
| “How much time or revenue will this save?” | “There is no verified saving or revenue claim yet. A pilot can compare your existing process with the agreed workflow and record measured results.” |
| “Can AI manage everything without us?” | “AI can assist implementation and testing. A person still owns the business, data authorization, payment arrangements, acceptance, and operating decisions.” |

## Owner checklist before posting

- Verify the intended repository and CTA work without exposing private data.
- Run the documented demo and tests for the published revision; use only synthetic screenshots and reports.
- Keep the pilot price and scope consistent with offer.md. Add no invented customer logos, testimonials, results, or revenue claims.
- Choose a permitted posting channel. Sending or publishing this text is a separate external action and has not occurred.
- Confirm an owner can receive and respond to requests before presenting the pilot as available. Do not imply automated checkout, 24/7 support, or unattended operations.

Internal budget status remains **Rp0 spent against a Rp2.000.000 cap** for this preparation. The cap is not a spending target or a claim that future third-party services are free.
