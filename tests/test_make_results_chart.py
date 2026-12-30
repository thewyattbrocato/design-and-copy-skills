import contextlib
import io
import json
import re
import unittest
import xml.etree.ElementTree as ET

from helpers import TempRoot, load_script, skill_md, tiny_png

mod = load_script("make_results_chart")
pngstamp = load_script("pngstamp")
SVG = "docs/img/results.svg"
BLOCK = "<!-- results-chart:alt:start -->\nstale\n<!-- results-chart:alt:end -->\n"


def protocol1(mean_with, mean_without, loaded=(("with", True), ("with", True), ("without", True), ("tie", False))):
    verdicts = [{"task_id": f"t{i}", "winner": w, "judge_notes": "n", "rubric_scores": {"with": 4, "without": 4},
                 "with_skill_invoked": inv} for i, (w, inv) in enumerate(loaded)]
    summary = {"with_wins": 2, "without_wins": 1, "ties": 1, "model": "sonnet", "judge": "claude:opus",
               "gate": {"passed": True, "mean_rubric_with": mean_with, "mean_rubric_without": mean_without}}
    return json.dumps({"verdicts": verdicts, "summary": summary})


def protocol2(wins, losses, ties, mean_with, mean_without, tasks=8, decision="pass"):
    verdicts = [{"task_id": f"t{i}", "winner": "tie", "judge_notes": "n", "rubric_scores": {"with": 4, "without": 4}}
                for i in range(tasks)]
    loaded = {"with_wins": wins, "without_wins": losses, "ties": ties, "tasks_with_loaded_sample": tasks,
              "loaded_samples": tasks * 3, "total_samples": tasks * 3, "mean_rubric_with": mean_with,
              "mean_rubric_without": mean_without}
    summary = {"protocol": 2, "samples": 3, "with_wins": wins, "without_wins": losses, "ties": ties, "model": "sonnet",
               "judge": "claude:opus", "gate": {"decision": decision}, "loaded": loaded}
    return json.dumps({"verdicts": verdicts, "summary": summary})


def main(*argv):
    with contextlib.redirect_stdout(io.StringIO()):
        return mod.main(list(argv))


class ResultsChartTest(unittest.TestCase):
    def setUp(self):
        self.t = TempRoot().__enter__()
        self.addCleanup(self.t.__exit__, None, None, None)
        for name in ("alpha", "beta", "gamma", "delta"):
            self.t.write(f"skills/{name}/SKILL.md", skill_md(name, f"Use when making {name}. Not for others."))
        self.t.write("evals/alpha/heldout/results.json", protocol2(6, 1, 1, 4.8, 4.2))      # +0.60, solid
        self.t.write("evals/beta/heldout/results.json", protocol2(4, 3, 1, 4.3, 4.2))       # +0.10, marginal
        self.t.write("evals/gamma/heldout/results.json", protocol1(4.5, 4.2))               # +0.30, protocol 1
        # delta has no held-out result
        self.t.write("README.md", "# Demo\n\n" + BLOCK + "\nTail.\n")
        self.t.write("docs/img/ALT.md", "# Alt\n\n" + BLOCK)

    def stats(self):
        return mod.stats(self.t.root)

    def svg(self):
        rows, pending = self.stats()
        return mod.draw(rows, pending)

    def test_rows_are_ordered_by_rubric_difference_and_carry_loaded_only_counts(self):
        rows, pending = self.stats()
        self.assertEqual([r["name"] for r in rows], ["alpha", "gamma", "beta"])
        self.assertEqual(pending, ["delta"])
        alpha, gamma, beta = rows
        self.assertAlmostEqual(alpha["diff"], 0.6)
        self.assertEqual((alpha["wins"], alpha["losses"], alpha["ties"], alpha["tasks"]), (6, 1, 1, 8))
        # protocol 1: the tally is recomputed from the samples where the skill loaded (3 of 4 here)
        self.assertEqual((gamma["wins"], gamma["losses"], gamma["ties"], gamma["tasks"]), (2, 1, 0, 3))
        self.assertTrue(gamma["all_pairs"] and not alpha["all_pairs"])

    def test_marginal_flag_comes_from_the_results_table_rule(self):
        marginal = {r["name"]: r["marginal"] for r in self.stats()[0]}
        self.assertEqual(marginal, {"alpha": False, "gamma": True, "beta": True})  # gamma: three loaded tasks

    def test_the_svg_is_well_formed_and_every_skill_has_a_row_and_a_value(self):
        text = self.svg()
        root = ET.fromstring(text)
        ns = {"s": "http://www.w3.org/2000/svg"}
        self.assertEqual(root.find("s:title", ns).text, "Held-out results for every listed skill, loaded runs only")
        labels = [e.text for e in root.iterfind(".//s:text[@class='name']", ns)]
        self.assertEqual(labels, ["alpha", "gamma", "beta"])
        values = [e.text for e in root.iterfind(".//s:text[@class='val']", ns)]
        self.assertEqual(values, ["+0.60", "+0.30\u2020", "+0.10"])

    def test_bars_start_at_the_zero_line_and_scale_with_the_difference(self):
        root = ET.fromstring(self.svg())
        ns = {"s": "http://www.w3.org/2000/svg"}
        zero = float(root.find(".//s:line[@class='zero']", ns).get("x1"))
        bars = [e for e in root.iterfind(".//s:rect", ns) if e.get("class", "").startswith(("bar-", "hollow-"))]
        self.assertEqual(len(bars), 3)
        for bar in bars:
            self.assertAlmostEqual(float(bar.get("x")), zero, delta=0.1)
        widths = [float(b.get("width")) for b in bars]
        self.assertAlmostEqual(widths[0] / widths[1], 2.0, places=1)   # +0.60 against +0.30
        self.assertAlmostEqual(widths[1] / widths[2], 3.0, places=1)   # +0.30 against +0.10

    def test_a_negative_difference_is_drawn_to_the_left_of_zero(self):
        self.t.write("evals/delta/heldout/results.json", protocol2(4, 3, 1, 4.1, 4.3))
        rows, pending = self.stats()
        root = ET.fromstring(mod.draw(rows, pending))
        ns = {"s": "http://www.w3.org/2000/svg"}
        zero = float(root.find(".//s:line[@class='zero']", ns).get("x1"))
        last = [e for e in root.iterfind(".//s:rect", ns) if e.get("class", "").startswith(("bar-", "hollow-"))][-1]
        self.assertEqual(rows[-1]["name"], "delta")
        self.assertLess(float(last.get("x")) + float(last.get("width")), zero + 0.1)
        self.assertIn("loss", last.get("class"))
        self.assertIn("−0.20", self.svg_text(rows, pending))

    def svg_text(self, rows, pending):
        return mod.draw(rows, pending)

    def test_marginal_bars_are_hollow_and_tagged_in_words(self):
        text = self.svg()
        self.assertEqual(len(re.findall(r'class="hollow-gain"', text)), 2)
        self.assertEqual(len(re.findall(r'class="bar-gain"', text)), 1)
        self.assertEqual(text.count(">marginal<"), 2)

    def test_notes_state_the_loaded_only_basis_and_the_protocol_one_caveat(self):
        text = self.svg()
        self.assertIn("Loaded-only: counts only runs where the skill actually loaded; "
                      "task counts vary by skill; judge Opus, generator Sonnet.", text)
        self.assertIn("† One answer per side", text)
        self.assertIn("No held-out result yet: delta.", text)
        self.assertIn("gamma</text>", text)

    def test_ten_tasks_per_skill_is_written_out_when_every_suite_has_ten(self):
        for name in ("alpha", "beta"):
            self.t.write(f"evals/{name}/heldout/results.json", protocol2(5, 2, 3, 4.5, 4.0, tasks=10))
        self.t.write("evals/gamma/heldout/results.json", protocol2(5, 2, 3, 4.5, 4.0, tasks=10))
        self.assertIn("ten tasks per skill", self.svg())

    def test_dark_scheme_block_is_present_and_light_only_removes_it(self):
        text = self.svg()
        self.assertIn("@media (prefers-color-scheme:dark)", text)
        self.assertNotIn("prefers-color-scheme", mod.light_only(text))
        ET.fromstring(mod.light_only(text))

    def test_output_is_deterministic(self):
        self.assertEqual(self.svg(), self.svg())

    def stamp_png(self, svg_text=None):
        """A stand-in PNG copy stamped as --png would stamp it, without rendering."""
        png = self.t.root / mod.DEFAULT_PNG
        png.parent.mkdir(parents=True, exist_ok=True)
        png.write_bytes(tiny_png())
        text = (self.t.root / SVG).read_text(encoding="utf-8") if svg_text is None else svg_text
        pngstamp.stamp(png, pngstamp.source_digest(text, png.parent))

    def test_check_mode_follows_the_committed_file(self):
        out = self.t.root / SVG
        self.assertEqual(main("--root", str(self.t.root), "--check"), 1)      # nothing committed yet
        self.assertEqual(main("--root", str(self.t.root)), 0)
        self.assertTrue(out.is_file())
        self.assertEqual(main("--root", str(self.t.root), "--check"), 1)      # the PNG copy is missing
        self.stamp_png()
        self.assertEqual(main("--root", str(self.t.root), "--check"), 0)
        self.t.write("evals/alpha/heldout/results.json", protocol2(6, 1, 1, 4.9, 4.2))  # a result changes
        self.assertEqual(main("--root", str(self.t.root), "--check"), 1)
        out.write_text("hand edited", encoding="utf-8")
        self.assertEqual(main("--root", str(self.t.root), "--check"), 1)
        main("--root", str(self.t.root))
        self.assertEqual(main("--root", str(self.t.root), "--check"), 1)      # the SVG is current, its PNG is not
        self.stamp_png()
        self.assertEqual(main("--root", str(self.t.root), "--check"), 0)

    def test_check_fails_on_a_png_rendered_from_an_older_svg(self):
        main("--root", str(self.t.root))
        self.stamp_png(svg_text="<svg>an older chart</svg>")
        self.assertEqual(main("--root", str(self.t.root), "--check"), 1)
        self.stamp_png()
        self.assertEqual(main("--root", str(self.t.root), "--check"), 0)

    def test_alt_text_states_the_counts_and_the_skills_that_are_not_higher(self):
        self.t.write("evals/beta/heldout/results.json", protocol2(4, 3, 1, 4.1, 4.2))  # -0.10, marginal
        text = mod.alt_text(*self.stats())
        self.assertIn("2 of the 3 skills scored higher with the skill than without, and one is not higher "
                      '(beta at -0.10, drawn as a hollow loss bar tagged "marginal")', text)
        self.assertIn("every skill won more tasks than it lost", text)
        self.assertIn("The 2 marginal passes", text)
        self.assertIn("No held-out result yet: delta.", text)

    def test_main_writes_the_alt_blocks_and_check_follows_them(self):
        main("--root", str(self.t.root))
        self.stamp_png()
        readme = (self.t.root / "README.md").read_text()
        self.assertIn("![Horizontal bar chart of the held-out results", readme)
        self.assertIn("](docs/img/results.svg)", readme)
        self.assertIn("Tail.", readme)
        self.assertIn("| `docs/img/results.svg` (2x copy: `docs/img/results.png`) |",
                      (self.t.root / "docs/img/ALT.md").read_text())
        self.assertEqual(main("--root", str(self.t.root), "--check"), 0)
        self.t.write("docs/img/ALT.md", "# Alt\n\n" + BLOCK)
        self.assertEqual(main("--root", str(self.t.root), "--check"), 1)
        self.t.write("docs/img/ALT.md", "# Alt without markers\n")
        self.assertEqual(main("--root", str(self.t.root), "--check"), 2)

    def test_check_mode_does_not_write(self):
        main("--root", str(self.t.root), "--check")
        self.assertFalse((self.t.root / SVG).exists())

    def test_mixed_generator_model_ids_are_disclosed_in_footnote_and_alt_text(self):
        def with_model_id(raw, mid):
            d = json.loads(raw)
            d["summary"]["model_id"] = mid
            return json.dumps(d)
        self.t.write("evals/alpha/heldout/results.json", with_model_id(protocol2(6, 1, 1, 4.8, 4.2), "claude-sonnet-5-5"))
        self.t.write("evals/beta/heldout/results.json", with_model_id(protocol2(4, 3, 1, 4.3, 4.2), "claude-sonnet-5-5"))
        self.t.write("evals/gamma/heldout/results.json", with_model_id(protocol2(5, 1, 2, 4.6, 4.2), "claude-sonnet-5-6"))
        rows, pending = self.stats()
        svg = mod.draw(rows, pending)
        self.assertIn("Generator versions: claude-sonnet-5-5 (2 skills); claude-sonnet-5-6 (1: gamma).", svg)
        self.assertIn("Generator versions: claude-sonnet-5-5 (2 skills); claude-sonnet-5-6 (1: gamma).",
                      mod.alt_text(rows, pending))
        # When every row uses the same model_id, no extra mixed-version note is emitted.
        self.t.write("evals/gamma/heldout/results.json", with_model_id(protocol2(5, 1, 2, 4.6, 4.2), "claude-sonnet-5-5"))
        rows_same, pending_same = self.stats()
        self.assertNotIn("Generator versions:", mod.draw(rows_same, pending_same))

    def test_antigravity_tested_rows_are_tagged_and_disclosed(self):
        d = json.loads(protocol2(6, 1, 1, 4.8, 4.2))
        d["summary"].update(model="agy:gemini-flash-next", model_id="gemini-flash-next", judge="agy:gpt-6.3-astra-medium")
        self.t.write("evals/alpha/heldout/results.json", json.dumps(d))
        rows, pending = self.stats()
        svg = mod.draw(rows, pending)
        self.assertIn(">Antigravity-tested<", svg)
        self.assertIn("Antigravity-tested (alpha; generator agy:gemini-flash-next, judge agy:gpt-6.3-astra-medium)", svg)
        self.assertIn("Antigravity-tested (alpha; generator agy:gemini-flash-next, judge agy:gpt-6.3-astra-medium)",
                      mod.alt_text(rows, pending))
        note_lines = re.findall(r'<text class="note"[^>]*>([^<]+)</text>', svg)
        self.assertTrue(all(len(ln) <= 128 for ln in note_lines), note_lines)

    def test_multiple_antigravity_pairs_are_grouped_with_their_own_generator_and_judge(self):
        d1 = json.loads(protocol2(6, 1, 1, 4.9, 3.9))
        d1["summary"].update(model="agy:gemini-flash-next", model_id="agy:gemini-flash-next", judge="agy:gpt-6.3-astra-medium")
        d2 = json.loads(protocol2(6, 1, 1, 4.7, 4.2))
        d2["summary"].update(model="gemini-4-neon-medium", model_id="gemini-4-neon-medium", judge="agy:gpt-6.2-sol-medium")
        self.t.write("evals/alpha/heldout/results.json", json.dumps(d1))
        self.t.write("evals/beta/heldout/results.json", json.dumps(d2))
        rows, pending = self.stats()
        svg = mod.draw(rows, pending)
        alt = mod.alt_text(rows, pending)
        note_lines = re.findall(r'<text class="note"[^>]*>([^<]+)</text>', svg)
        self.assertTrue(all(len(ln) <= 128 for ln in note_lines), note_lines)
        for text in (" ".join(note_lines), alt):
            self.assertIn("alpha (generator agy:gemini-flash-next, judge agy:gpt-6.3-astra-medium)", text)
            self.assertIn("beta (generator gemini-4-neon-medium, judge agy:gpt-6.2-sol-medium)", text)
            self.assertIn("not directly compared across judges", text)

    def test_auto_judge_discloses_unrecorded_underlying_model(self):
        d = json.loads(protocol2(6, 1, 1, 4.8, 4.2))
        d["summary"].update(model="agy:gemini-flash-next", model_id="gemini-flash-next", judge="agy:auto")
        self.t.write("evals/alpha/heldout/results.json", json.dumps(d))
        rows, pending = self.stats()
        svg = mod.draw(rows, pending)
        alt = mod.alt_text(rows, pending)
        note_lines = re.findall(r'<text class="note"[^>]*>([^<]+)</text>', svg)
        self.assertTrue(all(len(ln) <= 128 for ln in note_lines), note_lines)
        for text in (" ".join(note_lines), alt):
            self.assertIn("judge agy:auto (underlying model not recorded)", text)

    def test_pre_upgrade_rows_are_tagged_and_disclosed(self):
        self.t.write("evals/pre-upgrade-heldout.json", json.dumps({"skills": ["alpha", "beta"]}))
        rows, pending = self.stats()
        self.assertEqual({r["name"]: r["pre_upgrade"] for r in rows}, {"alpha": True, "beta": True, "gamma": False})
        svg = mod.draw(rows, pending)
        alt = mod.alt_text(rows, pending)
        self.assertIn(">pre-upgrade<", svg)
        self.assertIn(">marginal, pre-upgrade<", svg)
        note_lines = re.findall(r'<text class="note"[^>]*>([^<]+)</text>', svg)
        self.assertTrue(all(len(ln) <= 128 for ln in note_lines), note_lines)
        for text in (" ".join(note_lines), alt):
            self.assertIn("Pre-upgrade (2 skills: alpha, beta):", text)
            self.assertIn("pre-upgrade Claude version (not rerun)", text)
            self.assertIn("2026-12-27 to 2026-12-29 upgrades were gated by Antigravity-only A/B testing", text)
            self.assertIn("unconfirmed on Claude", text)

    def test_unverified_agy_isolation_rows_are_tagged_and_disclosed(self):
        d = json.loads(protocol2(6, 1, 1, 4.8, 4.2))
        d["summary"].update(model="agy:gemini-flash-next", model_id="gemini-flash-next", judge="agy:gpt-6.3-astra-medium")
        self.t.write("evals/alpha/heldout/results.json", json.dumps(d))
        self.t.write("evals/alpha/heldout/runs/t0/without.meta.json", json.dumps({"skills_invoked": ["honest-claims"]}))
        self.t.write("evals/gamma/heldout/runs/t0/without.meta.json", json.dumps({"skills_invoked": ["dataviz"]}))
        rows, pending = self.stats()
        self.assertEqual({r["name"]: r["unverified_isolation"] for r in rows},
                         {"alpha": True, "beta": False, "gamma": False})
        svg = mod.draw(rows, pending)
        alt = mod.alt_text(rows, pending)
        self.assertIn(">Antigravity-tested, unverified<", svg)
        note_lines = re.findall(r'<text class="note"[^>]*>([^<]+)</text>', svg)
        self.assertTrue(all(len(ln) <= 128 for ln in note_lines), note_lines)
        for text in (" ".join(note_lines), alt):
            self.assertIn("Unverified (1 skill: alpha): the run recorded the no-skill arm reading other installed skills.", text)
            self.assertIn("Earlier Antigravity runs generally predate the isolation fix, so they rely on their recorded skills_invoked only.", text)
        d2 = json.loads(protocol2(6, 1, 1, 4.7, 4.2))
        d2["summary"].update(model="agy:gemini-flash-next", model_id="gemini-flash-next", judge="agy:gpt-6.3-astra-medium")
        self.t.write("evals/beta/heldout/results.json", json.dumps(d2))
        self.t.write("evals/beta/heldout/runs/t0/without.meta.json", json.dumps({"skills_invoked": ["editing-and-cutting"]}))
        rows2, pending2 = self.stats()
        svg2 = mod.draw(rows2, pending2)
        alt2 = mod.alt_text(rows2, pending2)
        note_lines2 = re.findall(r'<text class="note"[^>]*>([^<]+)</text>', svg2)
        self.assertTrue(all(len(ln) <= 128 for ln in note_lines2), note_lines2)
        for text in (" ".join(note_lines2), alt2):
            self.assertIn("Unverified (2 skills: alpha, beta): these runs recorded the no-skill arm reading other installed skills.", text)

    def test_generator_versions_note_strips_runner_prefix(self):
        d1 = json.loads(protocol2(6, 1, 1, 4.9, 3.9))
        d1["summary"].update(model="agy:gemini-flash-next", model_id="agy:gemini-flash-next", judge="agy:gpt-6.3-astra-medium")
        d2 = json.loads(protocol2(6, 1, 1, 4.7, 4.2))
        d2["summary"].update(model="agy:gemini-flash-next", model_id="gemini-flash-next", judge="agy:gpt-6.3-astra-medium")
        d3 = json.loads(protocol2(6, 1, 1, 4.6, 4.1))
        d3["summary"].update(model="sonnet", model_id="claude-sonnet-5-5", judge="claude:opus")
        self.t.write("evals/alpha/heldout/results.json", json.dumps(d1))
        self.t.write("evals/beta/heldout/results.json", json.dumps(d2))
        self.t.write("evals/gamma/heldout/results.json", json.dumps(d3))
        rows, pending = self.stats()
        note = mod.generator_versions_note(rows)
        self.assertIn("gemini-flash-next (2 skills)", note)
        self.assertNotIn("agy:gemini-flash-next", note)

    def test_many_distinct_judges_and_long_tokens_wrap_within_128_chars(self):
        judges = [
            "agy:auto", "agy:Gemini Pro Next", "agy:gemini-4-neon-2-medium", "agy:gemini-4-neon-high",
            "agy:gemini-4-neon-medium", "agy:gemini-helium-high", "agy:gemini-helium-medium",
            "agy:gemini-pro-next", "agy:gpt-6.2-sol-medium", "agy:gpt-6.3-astra-medium", "claude:opus",
        ]
        for i, judge in enumerate(judges):
            name = f"s{i:02d}"
            self.t.write(f"skills/{name}/SKILL.md", skill_md(name, f"Use when testing {name}. Not for others."))
            d = json.loads(protocol2(7, 2, 1, 4.6, 4.1, tasks=10))
            d["summary"].update(judge=judge, model="agy:gemini-flash-next")
            self.t.write(f"evals/{name}/heldout/results.json", json.dumps(d))
        rows, pending = self.stats()
        svg = mod.draw(rows, pending)
        root = ET.fromstring(svg)
        ns = {"s": "http://www.w3.org/2000/svg"}
        note_lines = [e.text or "" for e in root.iterfind(".//s:text[@class='note']", ns)]
        self.assertTrue(all(len(ln) <= 128 for ln in note_lines), note_lines)
        joined = " ".join(note_lines)
        for judge in judges:
            self.assertIn(judge.split(":")[-1].capitalize(), joined)
        long_tok = "/".join(f"model-{i:02d}-variant" for i in range(15))
        wrapped = mod.wrap_note(f"judge {long_tok}.", 128)
        self.assertTrue(all(len(ln) <= 128 for ln in wrapped), wrapped)
        self.assertEqual(wrapped[0], "judge")
        self.assertEqual("".join(wrapped[1:]), f"{long_tok}.")
        self.assertGreater(len(wrapped), 2)
        for sep in ("/", ",", "-"):
            edge_tok = "a" * 128 + sep + "b"
            chunks = mod.wrap_note(edge_tok, 128)
            self.assertTrue(all(len(c) <= 128 for c in chunks), (sep, [len(c) for c in chunks]))
            self.assertEqual("".join(chunks), edge_tok)


if __name__ == "__main__":
    unittest.main()
