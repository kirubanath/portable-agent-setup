"""Checks for export_usage.py on small made-up reports; no real usage is read."""
import copy
from datetime import date, datetime
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

import export_usage as usage


def claude_raw():
    rows = []
    for day, tokens in (("2026-10-02", 1000), ("2026-10-05", 4000)):
        model = {"modelName": "claude-opus-5-5", "inputTokens": 10, "outputTokens": 90, "cacheCreationTokens": 100,
                 "cacheReadTokens": tokens - 200, "cost": tokens / 1000}
        rows.append({"date": day, **{k: model[k] for k in ("inputTokens", "outputTokens", "cacheCreationTokens", "cacheReadTokens")},
                     "totalTokens": tokens, "totalCost": tokens / 1000, "modelBreakdowns": [model]})
    return {"daily": rows, "totals": {"totalTokens": 5000, "totalCost": 5.0}}


def codex_raw():
    rows = []
    for day, tokens in (("2026-10-01", 3000), ("2026-10-20", 30)):
        model = {"inputTokens": 10, "outputTokens": 10, "cacheReadTokens": tokens - 20, "reasoningOutputTokens": 5,
                 "totalTokens": tokens, "isFallback": day == "2026-10-01"}
        rows.append({"date": day, "inputTokens": 10, "outputTokens": 10, "cacheCreationTokens": 0, "cacheReadTokens": tokens - 20,
                     "reasoningOutputTokens": 5, "totalTokens": tokens, "costUSD": tokens / 100, "models": {"gpt-6.1-sol": model}})
    return {"daily": rows, "totals": {"totalTokens": 3030, "costUSD": 30.3}}


def built(until=None):
    zone = ZoneInfo("Asia/Kolkata")
    return usage.build(claude_raw(), codex_raw(), date(2026, 10, 1), date(2026, 10, 27), True, "Asia/Kolkata", until,
                       datetime(2026, 10, 27, 19, 0, tzinfo=zone))


class ExportTests(unittest.TestCase):
    def test_totals_and_combined(self):
        u = built()
        self.assertEqual(u["claudeCode"]["totalTokens"], 5000)
        self.assertEqual(u["codex"]["totalTokens"], 3030)
        self.assertEqual(u["combined"]["totalTokens"], 8030)
        self.assertEqual(u["combined"]["costUSD"], 35.3)
        self.assertEqual([d["date"] for d in u["combined"]["daily"]], ["2026-10-01", "2026-10-02", "2026-10-05", "2026-10-20"])
        self.assertEqual(len(u["claudeCode"]["datesWithoutUsage"]), 25)

    def test_codex_cut_records_what_is_left_out(self):
        u = built(date(2026, 10, 16))
        self.assertEqual(u["codex"]["totalTokens"], 3000)
        self.assertEqual(u["codex"]["endDate"], "2026-10-16")
        self.assertEqual(u["codex"]["leftOut"], {"after": "2026-10-16", "dates": ["2026-10-20"], "tokens": 30,
                                                 "costUSD": 0.3, "shareOfCodexTokens": 0.0099})
        self.assertEqual(u["combined"]["totalTokens"], 8000)

    def test_mismatched_reports_stop(self):
        for tool, raw, path in (("claude", claude_raw(), ("daily", 0, "totalTokens")), ("claude", claude_raw(), ("totals", "totalCost")),
                                ("codex", codex_raw(), ("daily", 1, "cacheReadTokens"))):
            broken = copy.deepcopy(raw)
            target = broken
            for key in path[:-1]:
                target = target[key]
            target[path[-1]] += 1
            with self.assertRaises(SystemExit):
                usage.normalize(tool, broken)

    def test_period_month_and_range(self):
        today = date(2026, 11, 3)
        self.assertEqual(usage.period("2026-10", None, None, today), (date(2026, 10, 1), date(2026, 10, 31), False, "2026-10"))
        self.assertEqual(usage.period(None, date(2026, 10, 27), None, today),
                         (date(2026, 10, 27), today, False, "2026-10-27_to_2026-11-03"))
        for bad in (("2026-10", date(2026, 10, 27), None), (None, None, date(2026, 11, 1)), (None, date(2026, 11, 4), None)):
            with self.assertRaises(SystemExit):
                usage.period(*bad, today)

    def test_model_names(self):
        self.assertEqual([usage.model_name(n) for n in ("claude-opus-5-5", "claude-haiku-4-5-20251001", "gpt-6-astra", "gpt-5.5")],
                         ["Opus 5.5", "Haiku 4.5", "GPT-6 Astra", "GPT-5.5"])

    def test_render_only_writes_all_files(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "claude-2026-10.json").write_text(json.dumps(claude_raw()))
            (out / "codex-2026-10.json").write_text(json.dumps(codex_raw()))
            with patch.object(usage, "ccusage", side_effect=AssertionError("render-only must not collect")), patch("builtins.print"):
                usage.main(["--month", "2026-10", "--codex-until", "2026-10-16", "--render-only", "--output-dir", tmp])
            summary = json.loads((out / "usage-2026-10.json").read_text())
            self.assertEqual(summary["combined"]["totalTokens"], 8000)
            for name in ("claude", "codex", "usage"):
                with Image.open(out / f"{name}-2026-10.png") as image:
                    self.assertEqual(image.size[0], 1600)
                    image.verify()

    def test_collect_calls_ccusage_per_tool(self):
        calls = []

        def fake(args, **kwargs):
            calls.append(args)
            raw = claude_raw() if args[1] == "claude" else codex_raw()
            return type("Done", (), {"returncode": 0, "stdout": json.dumps(raw)})()

        with tempfile.TemporaryDirectory() as tmp, patch.object(usage.subprocess, "run", side_effect=fake), patch("builtins.print"):
            usage.main(["--month", "2026-10", "--output-dir", tmp])
            self.assertTrue((Path(tmp) / "usage-2026-10.png").is_file())
        self.assertEqual([[Path(c[0]).name] + c[1:3] for c in calls], [["ccusage", "claude", "daily"], ["ccusage", "codex", "daily"]])
        self.assertIn("--breakdown", calls[0])
        self.assertEqual(calls[0][calls[0].index("--timezone") + 1], "Asia/Kolkata")


if __name__ == "__main__":
    unittest.main()
