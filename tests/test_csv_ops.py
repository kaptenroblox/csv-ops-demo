import csv
import json
import hashlib
from pathlib import Path
import tempfile
import unittest

from csv_ops import run_pipeline, ValidationError, safe_cell


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "input.csv"
        self.schema = self.root / "schema.json"
        self.out = self.root / "out"
        self.schema.write_text(json.dumps({"fields": {
            "id": {"required": True, "trim": True},
            "amount": {"type": "decimal", "required": True},
            "date": {"type": "date", "required": True},
            "note": {}
        }, "unique_key": ["id"]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def run_csv(self, content, **kwargs):
        self.source.write_text(content, encoding="utf-8-sig")
        return run_pipeline(self.source, self.schema, self.out, **kwargs)

    def test_quarantine_both_conflicting_keys_and_keep_original(self):
        original = "id,amount,date,note\n x ,10,2026-01-01,a\nx,20,2026-01-01,b\ny,-5,2026-01-02,c\n"
        report = self.run_csv(original)
        self.assertEqual((report["accepted_rows"], report["rejected_rows"]), (1, 2))
        self.assertEqual(report["reasons"], {"duplicate_key": 2})
        self.assertEqual(self.source.read_text(encoding="utf-8-sig"), original)
        self.assertEqual(report["input_sha256"], hashlib.sha256(self.source.read_bytes()).hexdigest())
        self.assertEqual(report["schema_sha256"], hashlib.sha256(self.schema.read_bytes()).hexdigest())
        with (self.out / "rejected.csv").open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows[0]["id"], " x ")
        self.assertEqual(rows[0]["__source_row"], "2")
        self.assertIn(",-5,", (self.out / "cleaned.csv").read_text(encoding="utf-8-sig"))

    def test_formula_export_and_html_escape(self):
        report = self.run_csv('id,amount,date,note\na,1,2026-01-01,=1+1\nb,NaN,2026-02-30,@evil\n')
        self.assertEqual(report["formula_protected_cells"], 2)
        self.assertEqual(report["rejected_rows"], 1)
        self.assertEqual(report["reasons"], {"amount:invalid_decimal": 1, "date:invalid_date": 1})
        from csv_ops import html_report
        report["input_file"] = "<script>alert(1)</script>"
        self.assertNotIn("<script>", html_report(report))
        self.assertIn("&lt;script&gt;", html_report(report))

    def test_sniff_semicolon_bom_and_quoted_multiline(self):
        report = self.run_csv('id;amount;date;note\na;10.25;2026-01-01;"hello\nworld"\n')
        self.assertEqual(report["delimiter"], ";")
        self.assertEqual(report["accepted_rows"], 1)

    def test_structural_errors_do_not_write_results(self):
        for content in ("id,id,date,note\na,1,2026-01-01,x\n", "id,,date,note\n", "id,amount,date,note\na,1\n", 'id,amount,date,note\na,1,2026-01-01,"unterminated\n'):
            with self.subTest(content=content):
                with self.assertRaises(ValidationError):
                    self.run_csv(content)
                self.assertFalse(self.out.exists())

    def test_no_overwrite_and_input_target_protection(self):
        content = "id,amount,date,note\na,1,2026-01-01,x\n"
        self.run_csv(content)
        with self.assertRaises(ValidationError):
            run_pipeline(self.source, self.schema, self.out)
        self.assertEqual(run_pipeline(self.source, self.schema, self.out, force=True)["accepted_rows"], 1)
        target = self.root / "cleaned.csv"
        target.write_text(content)
        with self.assertRaises(ValidationError):
            run_pipeline(target, self.schema, self.root, force=True)

    def test_required_blank_and_optional_blank(self):
        report = self.run_csv("id,amount,date,note\n ,1,2026-01-01,\nx,,2026-01-01,\ny,1,2026-01-01,\n")
        self.assertEqual((report["accepted_rows"], report["rejected_rows"]), (1, 2))

    def test_schema_errors_fail_closed(self):
        self.source.write_text("id,amount,date,note\na,1,2026-01-01,x\n")
        self.schema.write_text(json.dumps({"fields": {"id": {"trim": "false"}}}))
        with self.assertRaises(ValidationError):
            run_pipeline(self.source, self.schema, self.out)
        for invalid_type in ([], {}, 12, None):
            self.schema.write_text(json.dumps({"fields": {"id": {"type": invalid_type}}}))
            with self.subTest(invalid_type=invalid_type):
                with self.assertRaises(ValidationError):
                    run_pipeline(self.source, self.schema, self.out)

    def test_formula_controls_preserve_numeric_negatives(self):
        for value in ("=1+1", " +SUM(A1)", "@evil", "-cmd", "\t=1", "\r=1"):
            self.assertEqual(safe_cell(value), ("'" + value, 1))
        for value in ("-12.50", "-1e3", "+2", "hello"):
            self.assertEqual(safe_cell(value), (value, 0))

    def test_sample_composite_key_keeps_legitimate_order_line(self):
        project = Path(__file__).resolve().parents[1]
        report = run_pipeline(project / "sample_data/orders.csv", project / "sample_data/schema.json", self.out)
        self.assertEqual((report["input_rows"], report["accepted_rows"], report["rejected_rows"]), (13, 6, 7))
        self.assertEqual(report["reasons"]["duplicate_key"], 2)
        with (self.out / "cleaned.csv").open(encoding="utf-8-sig", newline="") as handle:
            orders = list(csv.DictReader(handle))
        self.assertEqual([row["line_id"] for row in orders if row["order_id"] == "ORD-001"], ["1", "2"])

    def test_formula_safe_header_collision_fails_before_writing(self):
        self.schema.write_text(json.dumps({"fields": {"=id": {}, "'=id": {}}}))
        with self.assertRaisesRegex(ValidationError, "collide after formula protection"):
            self.run_csv("=id,'=id\na,b\n")
        self.assertFalse(self.out.exists())

    def test_explicit_empty_delimiter_does_not_fall_back(self):
        with self.assertRaisesRegex(ValidationError, "Delimiter must be one character"):
            self.run_csv("id,amount,date,note\na,1,2026-01-01,x\n", delimiter="")
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
