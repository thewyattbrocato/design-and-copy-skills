import json
import unittest

from helpers import TempRoot, load_script, run_main, tiny_png

mod = load_script("make_share_images")
pngstamp = load_script("pngstamp")
RULE = "Chosen as the task with the largest judged difference."
README = "\n\n".join(f"<!-- share-images:{b}:start -->\nstale\n<!-- share-images:{b}:end -->"
                     for b in ("banner", "families", "cards")) + "\n"
ALT = "# Alt\n\n<!-- share-images:alt:start -->\n<!-- share-images:alt:end -->\n"


def skill_md(name):
    return f"---\nname: {name}\ndescription: Use when testing {name}. Not for anything else.\n---\n\nBody.\n"


def results(wins, losses, ties, mean_with, mean_without, tasks=10, gap=1.0):
    loaded = {"with_wins": wins, "without_wins": losses, "ties": ties, "tasks_with_loaded_sample": tasks,
              "loaded_samples": 3 * tasks, "total_samples": 30, "mean_rubric_with": mean_with,
              "mean_rubric_without": mean_without, "mean_advantage": round(mean_with - mean_without, 3)}
    verdict = {"task_id": "t1", "winner": "with", "samples": [{"winner": "with", "loaded": True}],
               "loaded_winner": "with", "loaded_rubric_scores": {"with": 3 + gap, "without": 3}}
    return json.dumps({"summary": {"protocol": 2, "judge": "claude:opus", "samples": 3, "with_wins": wins,
                                   "without_wins": losses, "ties": ties, "loaded": loaded,
                                   "gate": {"decision": "pass", "passed": True}}, "verdicts": [verdict]})


class ShareImagesTest(unittest.TestCase):
    def setUp(self):
        self.t = TempRoot().__enter__()
        self.addCleanup(self.t.__exit__, None, None, None)
        self.addCleanup(setattr, mod, "UNARCHIVED_FAILED", mod.UNARCHIVED_FAILED)
        mod.UNARCHIVED_FAILED = ()
        self.t.write("README.md", README)
        self.t.write("docs/img/ALT.md", ALT)
        self.skill("skills", "alpha", results(6, 1, 3, 4.5, 4.0))
        self.skill("skills", "beta", results(4, 3, 0, 4.1, 4.05, tasks=7))
        self.skill("copy-skills", "gamma", results(5, 0, 1, 4.6, 4.0, tasks=7))
        self.t.write("withdrawn/delta-pulled-evidence/heldout/tasks.json", "[]")
        self.t.write("withdrawn/alpha-pulled-evidence/heldout/tasks.json", "[]")
        self.gallery("alpha", "design", "Without answer line.", "With answer line.")
        self.gallery("gamma", "copy", "Old **bold** line here.", "New line here.")
        self.families([
            {"slug": "one", "name": "One", "kind": "design", "changes": "Changes one.", "skills": ["alpha", "beta"],
             "example": "alpha", "lines": {"without": ["Without answer line."], "with": ["With answer line."]}},
            {"slug": "two", "name": "Two", "kind": "copy", "changes": "Changes two.", "skills": ["gamma"],
             "example": "gamma", "lines": {"without": ["Old bold line"], "with": ["New line here."]}}])

    def skill(self, folder, name, res):
        self.t.write(f"{folder}/{name}/SKILL.md", skill_md(name))
        self.t.write(f"evals/{name}/heldout/results.json", res)
        self.t.write(f"evals/{name}/heldout/tasks.json", json.dumps([{"id": "t1", "prompt": "Do it."}]))

    def gallery(self, name, kind, without, with_):
        d = f"docs/before-after/{name}"
        self.t.write(f"{d}/meta.json", json.dumps({
            "skill": name, "kind": kind, "suite": "heldout", "task_id": "t1", "prompt": "Do it.",
            "pick_rule": RULE, "without_file": "without.md", "with_file": "with.md"}))
        self.t.write(f"{d}/without.md", without)
        self.t.write(f"{d}/with.md", with_)
        self.t.write(f"evals/{name}/heldout/runs/t1/without.md", without)
        self.t.write(f"evals/{name}/heldout/runs/t1/with.md", with_)

    def families(self, fams):
        self.t.write("docs/launch/families.json", json.dumps({"families": fams}))

    def outputs(self):
        return mod.outputs(self.t.root)

    def stamp_pngs(self):
        """Stand-in PNG copies stamped as --png would stamp them, without rendering."""
        files, _ = self.outputs()
        for rel, png, _ in mod.png_copies(files):
            path = self.t.root / png
            path.write_bytes(tiny_png())
            pngstamp.stamp(path, pngstamp.source_digest(files[rel], (self.t.root / rel).parent))

    def test_counts_come_from_the_skill_folders_and_results(self):
        files, blocks = self.outputs()
        self.assertIn("3 skills for AI coding agents.", files["docs/launch/hero.svg"])
        self.assertIn("2 design", files["docs/launch/hero.svg"])
        self.assertIn("1 copywriting", files["docs/launch/hero.svg"])
        gate = files["docs/launch/test-gate.svg"]
        self.assertIn("15 wins, 4 losses, 4 ties", gate)
        self.assertIn("23 held-out tasks where the skill loaded.", gate)
        self.assertIn("2 plain passes", gate)
        self.assertIn("1 marginal pass, labelled", gate)

    def test_only_pulled_skills_that_never_shipped_are_counted_as_not_in_the_library(self):
        gate = self.outputs()[0]["docs/launch/test-gate.svg"]
        self.assertIn("One more skill did not pass and is not in the library.", gate)
        self.assertNotIn("alpha", gate)

    def test_map_marks_marginal_passes_in_words_for_the_alt_text(self):
        files, blocks = self.outputs()
        self.assertIn("One (design, 2): alpha, beta (marginal).", files["docs/launch/skill-families.svg"])
        self.assertIn("3 skills in 2 families", files["docs/launch/skill-families.svg"])
        self.assertTrue(any("docs/launch/skill-families.svg" in ln for ln in blocks["families"]))

    def test_every_listed_skill_needs_exactly_one_family(self):
        self.families([{"slug": "one", "name": "One", "kind": "design", "changes": "x", "skills": ["alpha"],
                        "example": "alpha", "lines": {"without": ["Without answer line."], "with": ["With answer line."]}},
                       {"slug": "two", "name": "Two", "kind": "copy", "changes": "x", "skills": ["gamma"],
                        "example": "gamma", "lines": {"without": ["Old bold line"], "with": ["New line here."]}}])
        with self.assertRaisesRegex(ValueError, "no family for beta"):
            self.outputs()

    def test_a_family_mixing_design_and_copy_skills_is_an_error(self):
        self.families([{"slug": "one", "name": "One", "kind": "design", "changes": "x",
                        "skills": ["alpha", "beta", "gamma"], "example": "alpha",
                        "lines": {"without": ["Without answer line."], "with": ["With answer line."]}}])
        with self.assertRaisesRegex(ValueError, "copy skill"):
            self.outputs()

    def test_quoted_lines_must_be_in_the_stored_answer(self):
        data = json.loads((self.t.root / "docs/launch/families.json").read_text())
        data["families"][1]["lines"]["with"] = ["A line the model never wrote."]
        self.families(data["families"])
        with self.assertRaisesRegex(ValueError, "not in"):
            self.outputs()

    def test_cards_carry_the_example_numbers_and_escape_text(self):
        files, blocks = self.outputs()
        card = files["docs/launch/families/two.html"]
        self.assertIn("Example: gamma, held-out task t1, sample 1.", card)
        self.assertIn("Judged difference +1.00", card)
        self.assertIn("won 5, lost 0 and tied 1", card)
        self.assertIn("<p>New line here.</p>", card)
        self.assertTrue(blocks["alt"][0].startswith("| File | Alt text |"))

    def test_main_writes_then_check_passes_and_detects_drift(self):
        self.assertEqual(run_main(mod, self.t.root)[0], 0)
        readme = (self.t.root / "README.md").read_text()
        self.assertIn('<img src="docs/img/banner.svg" alt="', readme)
        self.assertIn("docs/launch/families/one.png", readme)
        self.assertIn("docs/launch/families/one.png", (self.t.root / "docs/img/ALT.md").read_text())
        self.assertEqual(mod.main(["--root", str(self.t.root), "--check"]), 1)  # no PNG copies yet
        self.stamp_pngs()
        self.assertEqual(mod.main(["--root", str(self.t.root), "--check"]), 0)
        self.skill("copy-skills", "epsilon", results(5, 0, 1, 4.6, 4.0))
        self.assertEqual(mod.main(["--root", str(self.t.root), "--check"]), 2)

    def test_every_svg_and_card_but_the_banner_has_a_png_copy(self):
        files, _ = self.outputs()
        pngs = [png for _, png, _ in mod.png_copies(files)]
        self.assertIn("docs/launch/hero.png", pngs)
        self.assertIn("docs/launch/families/one.png", pngs)
        self.assertNotIn("docs/img/banner.png", pngs)
        self.assertEqual(dict((png, size) for _, png, size in mod.png_copies(files))["docs/launch/hero.png"], (1600, 900))

    def test_check_fails_on_a_png_left_behind_by_a_source_change(self):
        run_main(mod, self.t.root)
        self.stamp_pngs()
        self.assertEqual(mod.main(["--root", str(self.t.root), "--check"]), 0)
        pngstamp.stamp(self.t.root / "docs/launch/hero.png", "0" * 64)
        self.assertEqual(mod.stale_pngs(self.t.root, self.outputs()[0]),
                         ["docs/launch/hero.png was rendered from a different source"])
        self.assertEqual(mod.main(["--root", str(self.t.root), "--check"]), 1)

    def test_a_card_png_goes_stale_when_its_screenshot_changes(self):
        run_main(mod, self.t.root)
        files, _ = self.outputs()
        self.t.write("docs/launch/families/shot.png", "old")
        files["docs/launch/families/one.html"] += '<img src="shot.png">'
        rel = "docs/launch/families/one.html"
        path = self.t.root / "docs/launch/families/one.png"
        path.write_bytes(tiny_png())
        pngstamp.stamp(path, pngstamp.source_digest(files[rel], path.parent))
        self.assertIsNone(pngstamp.stale(path, files[rel], path.parent))
        self.t.write("docs/launch/families/shot.png", "new")
        self.assertEqual(pngstamp.stale(path, files[rel], path.parent), "was rendered from a different source")

    def test_missing_markers_are_an_error(self):
        self.t.write("README.md", "# Demo\n")
        self.assertEqual(mod.main(["--root", str(self.t.root), "--check"]), 2)

    def test_test_gate_keeps_numbers_separated_when_losses_segment_is_narrow(self):
        import re
        f = {"totals": {"wins": 219, "losses": 42, "ties": 61, "tasks": 322, "skills": ["a", "b"], "marginal": set()},
             "pulled": []}
        svg = mod.test_gate(f)
        xs = [int(m) for m in re.findall(r'<text class="w" x="(\d+)" y="366" font-size="150"', svg)]
        self.assertEqual(len(xs), 3)
        self.assertGreaterEqual(xs[2] - xs[1], 250)
        self.assertLessEqual(xs[2] + 180, 1520)
        # Tiny ties segment should still keep ties inside the right edge without colliding with losses.
        f_tiny_ties = {"totals": {"wins": 280, "losses": 38, "ties": 4, "tasks": 322, "skills": ["a"], "marginal": set()},
                       "pulled": []}
        svg2 = mod.test_gate(f_tiny_ties)
        xs2 = [int(m) for m in re.findall(r'<text class="w" x="(\d+)" y="366" font-size="150"', svg2)]
        self.assertGreaterEqual(xs2[2] - xs2[1], 250)
        self.assertLessEqual(xs2[2] + 90, 1520)

    def test_family_map_leaves_clearance_above_legend_for_eight_skill_column(self):
        import re
        fams = [{"name": f"Fam {i}", "kind": "design" if i < 4 else "copy",
                 "skills": [f"s{i}-{j}" for j in range(8 if i == 6 else 4)]} for i in range(8)]
        f = {"families": fams, "design": [s for x in fams[:4] for s in x["skills"]],
             "copy": [s for x in fams[4:] for s in x["skills"]], "totals": {"marginal": set()}}
        svg, _ = mod.family_map(f)
        ys = [int(m) for m in re.findall(r'<text class="f" x="\d+" y="(\d+)" font-size="21">', svg)]
        self.assertLessEqual(max(ys), 800)

    def test_family_map_leaves_clearance_above_legend_for_eleven_skill_column(self):
        import re
        fams = [{"name": f"Fam {i}", "kind": "design" if i < 4 else "copy",
                 "skills": [f"s{i}-{j}" for j in range(7 if i == 3 else (11 if i == 6 else 5))]} for i in range(8)]
        f = {"families": fams, "design": [s for x in fams[:4] for s in x["skills"]],
             "copy": [s for x in fams[4:] for s in x["skills"]], "totals": {"marginal": set()}}
        svg, _ = mod.family_map(f)
        ys = [int(m) for m in re.findall(r'<text class="f" x="\d+" y="(\d+)" font-size="\d+">', svg)]
        self.assertLessEqual(max(ys), 800)
        headers = [int(m) for m in re.findall(r'<text class="w" x="\d+" y="(\d+)" font-size="27"', svg)]
        row0_bottom = max(y for y in ys if y < headers[4])
        self.assertLessEqual(row0_bottom + 36, headers[4])

    def test_family_map_grows_canvas_when_columns_exceed_900px(self):
        import xml.etree.ElementTree as ET
        fams = [{"name": f"Fam {i}", "kind": "design" if i < 4 else "copy",
                 "skills": [f"s{i}-{j}" for j in range(20 if i == 0 else (16 if i == 6 else 6))]} for i in range(8)]
        f = {"families": fams, "design": [s for x in fams[:4] for s in x["skills"]],
             "copy": [s for x in fams[4:] for s in x["skills"]], "totals": {"marginal": set()}}
        svg, _ = mod.family_map(f)
        root = ET.fromstring(svg)
        ns = {"s": "http://www.w3.org/2000/svg"}
        height = int(root.get("height"))
        self.assertEqual(root.get("viewBox"), f"0 0 1600 {height}")
        self.assertGreater(height, 900)
        skill_ys = [int(e.get("y")) for e in root.iterfind(".//s:text[@class='f']", ns)]
        legend_ys = [int(e.get("y")) for e in root.iterfind(".//s:text[@class='m']", ns) if "pass" in (e.text or "")]
        headers = [int(e.get("y")) for e in root.iterfind(".//s:text[@class='w']", ns) if e.get("font-size") == "27"]
        self.assertEqual(len(skill_ys), 72)
        self.assertLessEqual(max(skill_ys) + 40, min(legend_ys))
        self.assertLessEqual(max(legend_ys) + 30, height)
        row0_bottom = max(y for y in skill_ys if y < headers[4])
        self.assertLessEqual(row0_bottom + 36, headers[4])
        col0_ys = sorted(int(e.get("y")) for e in root.iterfind(".//s:text[@class='f']", ns) if int(e.get("x")) < 400 and int(e.get("y")) < headers[4])
        self.assertGreaterEqual(min(b - a for a, b in zip(col0_ys, col0_ys[1:])), 20)

    def test_test_gate_keeps_marginal_legend_inside_right_margin(self):
        import xml.etree.ElementTree as ET
        f = {"totals": {"wins": 481, "losses": 94, "ties": 124, "tasks": 699,
                        "skills": [f"s{i}" for i in range(77)], "marginal": {f"s{i}" for i in range(15)}},
             "pulled": []}
        svg = mod.test_gate(f)
        root = ET.fromstring(svg)
        ns = {"s": "http://www.w3.org/2000/svg"}
        marg = next(e for e in root.iterfind(".//s:text[@class='m']", ns) if "marginal" in (e.text or ""))
        self.assertEqual(marg.get("text-anchor"), "end")
        self.assertLessEqual(int(float(marg.get("x"))), 1520)

    def test_test_gate_flags_unrecorded_auto_judge(self):
        def auto_results(wins, losses, ties, same_model_judge=False):
            data = json.loads(results(wins, losses, ties, 4.5, 4.0))
            data["summary"].update(judge="agy:auto", same_model_judge=same_model_judge)
            return json.dumps(data)

        self.t.write("evals/alpha/heldout/results.json", auto_results(6, 1, 3))
        self.assertEqual(mod.totals(self.t.root)["unverified_judges"], ["agy:auto"])
        svg_one = self.outputs()[0]["docs/launch/test-gate.svg"]
        self.assertIn("Judged blind in both orders; 1 skill used agy:auto (model not recorded).", svg_one)
        self.assertIn("Below: judged blind in both orders; 1 skill used agy:auto (model not recorded).", svg_one)
        self.assertNotIn("A different model judged each pair", svg_one)
        self.assertNotIn("a different model judged each pair", svg_one)

        self.t.write("evals/beta/heldout/results.json", auto_results(4, 3, 0))
        self.t.write("evals/gamma/heldout/results.json", auto_results(5, 0, 1, same_model_judge=True))
        got_totals = mod.totals(self.t.root)
        self.assertEqual(got_totals["unverified_judges"], ["agy:auto", "agy:auto", "agy:auto"])
        self.assertEqual(got_totals["same_model_judges"], 1)
        svg_three = self.outputs()[0]["docs/launch/test-gate.svg"]
        self.assertIn("Judged blind in both orders; 3 skills used agy:auto (model not recorded);", svg_three)
        self.assertIn("1 skill used the same model.", svg_three)
        self.assertIn("Below: judged blind in both orders; 3 skills used agy:auto (model not recorded); 1 skill used the same model.", svg_three)
        self.assertNotIn("A different model judged each pair", svg_three)
        self.assertNotIn("a different model judged each pair", svg_three)

    def test_test_gate_flags_same_model_judge_without_auto(self):
        data = json.loads(results(6, 1, 3, 4.5, 4.0))
        data["summary"].update(judge="claude:sonnet", same_model_judge=True)
        self.t.write("evals/alpha/heldout/results.json", json.dumps(data))
        self.assertEqual(mod.totals(self.t.root)["same_model_judges"], 1)
        svg = self.outputs()[0]["docs/launch/test-gate.svg"]
        self.assertIn("Judged blind in both orders; 1 skill used the same model.", svg)
        self.assertIn("Below: judged blind in both orders; 1 skill used the same model.", svg)
        self.assertNotIn("A different model judged each pair", svg)
        self.assertNotIn("a different model judged each pair", svg)

    def test_mark_strips_keep_distinct_gaps_at_77_skills(self):
        import xml.etree.ElementTree as ET
        f = {
            "design": [f"d{i}" for i in range(55)],
            "copy": [f"c{i}" for i in range(22)],
            "totals": {"wins": 481, "losses": 94, "ties": 124, "tasks": 699,
                       "skills": [f"s{i}" for i in range(77)], "marginal": {f"s{i}" for i in range(15)}},
            "pulled": [],
        }
        ns = {"s": "http://www.w3.org/2000/svg"}
        for name, svg, limit_x in (
            ("banner", mod.banner(f), 1234),
            ("hero", mod.hero(f), 1500),
            ("test_gate", mod.test_gate(f), 1520),
        ):
            root = ET.fromstring(svg)
            groups = root.findall(".//s:g[@aria-hidden='true']", ns)
            rects = groups[-1].findall("s:rect", ns)
            self.assertEqual(len(rects), 77, name)
            bounds = []
            for r in rects:
                sw = float(r.get("stroke-width") or 0)
                left = float(r.get("x")) - sw / 2
                right = float(r.get("x")) + float(r.get("width")) + sw / 2
                self.assertGreater(right - left, 0, name)
                bounds.append((left, right))
            for (l1, r1), (l2, r2) in zip(bounds, bounds[1:]):
                self.assertGreater(l2 - r1, 2.0, f"{name}: gap too small ({l2 - r1:.2f}px)")
            self.assertLessEqual(bounds[-1][1], limit_x, name)


class RepoPulledTest(unittest.TestCase):
    def test_repo_pulled_counts_all_seven_failed_skills_not_in_the_library(self):
        from pathlib import Path
        repo = Path(__file__).resolve().parent.parent
        live = mod.live_skills(repo)
        got = mod.pulled(repo, live)
        self.assertEqual(got, [
            "accessible-components",
            "dashboard-design",
            "email-design",
            "honest-claims",
            "image-series-consistency",
            "product-onboarding-and-activation",
            "video-captions",
        ])
        self.assertNotIn("video-and-motion-sound", got)


if __name__ == "__main__":
    unittest.main()
