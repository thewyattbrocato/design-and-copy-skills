import unittest

from helpers import TempRoot, load_script, run_main, skill_md

mod = load_script("validate_skills")


class ValidateSkillsTest(unittest.TestCase):
    def run_root(self, t):
        return run_main(mod, t.root)

    def test_empty_skills_dir_passes(self):
        with TempRoot() as t:
            t.write("skills/.gitkeep", "")
            self.assertEqual(self.run_root(t)[0], 0)

    def test_missing_skills_dir_passes(self):
        with TempRoot() as t:
            self.assertEqual(self.run_root(t)[0], 0)

    def test_valid_skill_passes(self):
        with TempRoot() as t:
            body = "# Demo\n\nSee [spacing](references/spacing.md).\n\n## When Not To Use\n\nNo.\n"
            t.write("skills/demo/SKILL.md", skill_md(body=body))
            t.write("skills/demo/references/spacing.md", "# Spacing\n\nBack to [skill](../SKILL.md).\n")
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)

    def test_unquoted_description_with_colon_space_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md", skill_md(description="Use when asked: what to do next."))
            code, out = self.run_root(t)
            self.assertEqual(code, 1, out)
            self.assertIn("'description' is unquoted and contains a colon followed by a space", out)

    def test_description_with_colon_space_passes_when_folded_or_quoted(self):
        folded = "---\nname: demo\ndescription: >-\n  Use when asked: what to do next.\n---\n\n# Demo\n\n## When not to use\n\nNever.\n"
        for text in (folded, skill_md(description="'Use when asked: what to do next.'"),
                     skill_md(description="Use when asked, then do it (a:b is fine).")):
            with TempRoot() as t:
                t.write("skills/demo/SKILL.md", text)
                code, out = self.run_root(t)
                self.assertEqual(code, 0, out)

    def test_withdrawn_skill_is_validated_and_counted_separately(self):
        with TempRoot() as t:
            t.write("withdrawn/demo/SKILL.md", skill_md(body="# Demo\n\n## When Not To Use\n\nNo.\n"))
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)
            self.assertIn("validated 0 skills and 1 withdrawn", out)
            t.write("withdrawn/demo/SKILL.md", "no frontmatter\n")
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("withdrawn/demo:", out)

    def test_copy_skill_is_validated_and_counted(self):
        with TempRoot() as t:
            t.write("copy-skills/draft/SKILL.md", skill_md("draft"))
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)
            self.assertIn("validated 0 skills and 1 copy", out)
            t.write("copy-skills/draft/SKILL.md", "no frontmatter\n")
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("copy-skills/draft:", out)

    def test_empty_copy_skills_dir_passes(self):
        with TempRoot() as t:
            t.write("copy-skills/README.md", "# Copy\n")
            t.write("skills/demo/SKILL.md", skill_md())
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)
            self.assertIn("validated 1 skills, 0 problems", out)

    def test_same_name_in_two_roots_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md", skill_md())
            t.write("copy-skills/demo/SKILL.md", skill_md())
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("copy-skills/demo: skill name 'demo' is already used by skills/demo", out)
            t.write("copy-skills/demo/SKILL.md", skill_md("other"))
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("name 'other' does not match directory 'demo'", out)

    def test_name_must_match_directory_in_every_root(self):
        for sub in ("skills", "copy-skills", "withdrawn"):
            with TempRoot() as t:
                t.write(f"{sub}/folder/SKILL.md", skill_md("different"))
                code, out = self.run_root(t)
                self.assertEqual(code, 1, sub)
                self.assertIn(f"{sub}/folder: name 'different' does not match directory 'folder'", out)

    def test_folded_description_passes(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md",
                    "---\nname: demo\ndescription: >\n  First part\n  second part.\n---\n# D\n## When not to use\n")
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)

    def test_missing_section_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md", skill_md(body="# Demo\n\nText.\n"))
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("When not to use", out)

    def test_bad_link_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md",
                    skill_md(body="# Demo\n\n[x](references/nope.md)\n\n## When not to use\n"))
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("broken link: references/nope.md", out)

    def test_name_mismatch_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md", skill_md(name="other"))
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("does not match directory", out)

    def test_non_kebab_and_long_name_fail(self):
        with TempRoot() as t:
            t.write("skills/Bad_Name/SKILL.md", skill_md(name="Bad_Name"))
            long = "a" * 65
            t.write(f"skills/{long}/SKILL.md", skill_md(name=long))
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("not kebab-case", out)
            self.assertIn("max 64", out)

    def test_description_problems_fail(self):
        with TempRoot() as t:
            t.write("skills/empty/SKILL.md", skill_md(name="empty", description=""))
            t.write("skills/long/SKILL.md", skill_md(name="long", description="x" * 1025))
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("'description' is missing or empty", out)
            self.assertIn("max 1024", out)

    def test_body_over_500_lines_fails(self):
        with TempRoot() as t:
            body = "# Demo\n## When not to use\n" + "line\n" * 500
            t.write("skills/demo/SKILL.md", skill_md(body=body))
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("max 500", out)

    def test_unlinked_reference_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md", skill_md())
            t.write("skills/demo/references/orphan.md", "# Orphan\n")
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("references/orphan.md is not linked", out)

    def test_broken_link_in_reference_fails(self):
        with TempRoot() as t:
            body = "# D\n[r](references/a.md)\n## When not to use\n"
            t.write("skills/demo/SKILL.md", skill_md(body=body))
            t.write("skills/demo/references/a.md", "[gone](missing.md)\n")
            code, out = self.run_root(t)
            self.assertEqual(code, 1)
            self.assertIn("references/a.md:1: broken link: missing.md", out)

    def test_missing_frontmatter_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md", "# Demo\n## When not to use\n")
            self.assertEqual(self.run_root(t)[0], 1)

    def test_missing_skill_md_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/notes.md", "x")
            self.assertEqual(self.run_root(t)[0], 1)

    def test_dangling_neighbor_slug_in_description_fails(self):
        with TempRoot() as t:
            desc = "Use when testing. Not for auditing finished renders (generated-media-review)."
            t.write("skills/demo/SKILL.md", skill_md(description=desc))
            code, out = self.run_root(t)
            self.assertEqual(code, 1, out)
            self.assertIn("description references unknown neighbor skill 'generated-media-review'", out)

    def test_dangling_neighbor_slug_in_when_not_to_use_fails(self):
        with TempRoot() as t:
            body = (
                "# Demo\n\n## When not to use\n\n"
                "- Prompt syntax: `image-prompt-direction`, if installed.\n"
                "- Another workflow: use `missing-helper` instead.\n"
            )
            t.write("skills/demo/SKILL.md", skill_md(body=body))
            code, out = self.run_root(t)
            self.assertEqual(code, 1, out)
            self.assertIn("references unknown neighbor skill 'image-prompt-direction'", out)
            self.assertIn("references unknown neighbor skill 'missing-helper'", out)

    def test_live_neighbor_slug_passes_across_live_roots_and_ignores_non_slug_text(self):
        with TempRoot() as t:
            desc = "Use for pages (fast-loading views). Not for copy (copy-neighbor) or grids (layout-grid)."
            body = (
                "# Demo\n\n## When not to use\n\n"
                "- CSS `aspect-ratio` / `object-fit`: `layout-grid`, if installed.\n"
                "- Copy work: `copy-neighbor`, if installed.\n"
            )
            t.write("skills/demo/SKILL.md", skill_md(description=desc, body=body))
            t.write("skills/layout-grid/SKILL.md", skill_md("layout-grid"))
            t.write("copy-skills/copy-neighbor/SKILL.md", skill_md("copy-neighbor"))
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)

    def test_live_skill_referencing_withdrawn_skill_fails(self):
        with TempRoot() as t:
            t.write("skills/demo/SKILL.md", skill_md(description="Use when demoing. Not for old stuff (retired-skill)."))
            t.write("withdrawn/retired-skill/SKILL.md", skill_md("retired-skill"))
            code, out = self.run_root(t)
            self.assertEqual(code, 1, out)
            self.assertIn("description references unknown neighbor skill 'retired-skill'", out)

    def test_deferred_neighbor_slug_allowlist_is_scoped_to_one_pair(self):
        with TempRoot() as t:
            desc = "Use for lighting. Not for AI prompt syntax (image-prompt-direction)."
            body = "# I\n\n## When not to use\n\n- Prompt syntax: `image-prompt-direction`, if installed.\n"
            t.write("skills/image-composition-and-lighting/SKILL.md",
                    skill_md("image-composition-and-lighting", description=desc, body=body))
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)
            t.write("skills/image-composition-and-lighting/SKILL.md",
                    skill_md("image-composition-and-lighting",
                             description="Use for lighting. Not for other stuff (some-other-missing).", body=body))
            code, out = self.run_root(t)
            self.assertEqual(code, 1, out)
            self.assertIn("description references unknown neighbor skill 'some-other-missing'", out)

    def test_dangling_and_or_slug_and_mixed_group_in_description_fail(self):
        with TempRoot() as t:
            t.write("skills/editing-and-cutting/SKILL.md", skill_md("editing-and-cutting"))
            desc = (
                "Use when testing. Not for missing flows (video-continuity-and-missing), "
                "stale choices (missing-or-stale), mixed lists (editing-and-cutting, missing-comma), "
                "conjunction lists (editing-and-cutting and missing-and), "
                "or Oxford lists (editing-and-cutting, or missing-oxford)."
            )
            t.write("skills/demo/SKILL.md", skill_md(description=desc))
            code, out = self.run_root(t)
            self.assertEqual(code, 1, out)
            for missing in ("video-continuity-and-missing", "missing-or-stale", "missing-comma",
                            "missing-and", "missing-oxford"):
                self.assertIn(f"description references unknown neighbor skill '{missing}'", out)
            self.assertNotIn("editing-and-cutting", out)

    def test_single_word_slug_and_parenthesized_backtick_in_when_not_to_use_are_checked(self):
        with TempRoot() as t:
            desc = "Use when testing. Not for type setting (typesetting)."
            body = (
                "# Demo\n\n## When not to use\n\n"
                "- Static type rules: `typesetting`.\n"
                "- Settings behavior (`missing-behavior`).\n"
            )
            t.write("skills/demo/SKILL.md", skill_md(description=desc, body=body))
            code, out = self.run_root(t)
            self.assertEqual(code, 1, out)
            self.assertIn("description references unknown neighbor skill 'typesetting'", out)
            self.assertIn("SKILL.md:10: references unknown neighbor skill 'typesetting'", out)
            self.assertIn("SKILL.md:11: references unknown neighbor skill 'missing-behavior'", out)

            t.write("skills/typesetting/SKILL.md", skill_md("typesetting"))
            t.write("skills/missing-behavior/SKILL.md", skill_md("missing-behavior"))
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)

    def test_aria_attributes_in_when_not_to_use_are_not_flagged_as_skills(self):
        with TempRoot() as t:
            body = (
                "# Demo\n\n## When not to use\n\n"
                "- Read-only tables: use `data-tables`. Keep a visible caption (never just `aria-label` or `aria-hidden`).\n"
            )
            t.write("skills/demo/SKILL.md", skill_md(body=body))
            t.write("skills/data-tables/SKILL.md", skill_md("data-tables"))
            code, out = self.run_root(t)
            self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
