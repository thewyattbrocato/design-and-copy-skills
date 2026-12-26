import unittest

from helpers import TempRoot, load_script, run_main

mod = load_script("check_links")


class CheckLinksTest(unittest.TestCase):
    def test_valid_links_pass(self):
        with TempRoot() as t:
            t.write("README.md", "# Top\n\n## Intro\n\n[docs](docs/a.md) ![img](docs/pic.png) [web](https://example.com) [top](#top)\n")
            t.write("docs/a.md", "[back](../README.md#intro)\n")
            t.write("docs/pic.png", "x")
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 0, out)

    def test_broken_fragment_anchors_fail(self):
        with TempRoot() as t:
            t.write("README.md", "# Real Heading\n\n```sh\n# fake-in-fence\n```\n\n[ok](#real-heading) [bad](#missing) [fence](#fake-in-fence)\n")
            t.write("docs/a.md", "[bad-cross](../README.md#nope)\n")
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 1)
            self.assertIn("README.md:7: broken link: #missing", out)
            self.assertIn("README.md:7: broken link: #fake-in-fence", out)
            self.assertIn("docs/a.md:1: broken link: ../README.md#nope", out)
            self.assertNotIn("#real-heading", out)

    def test_duplicate_and_html_anchors_resolve(self):
        with TempRoot() as t:
            t.write(
                "README.md",
                "# Setup & Run\n\n## Notes\n\n## Notes\n\n<a id=\"custom-id\"></a>\n\n"
                "[a](#setup--run) [b](#notes) [c](#notes-1) [d](#custom-id)\n",
            )
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 0, out)
            t.write("docs/a.md", "[too-many](../README.md#notes-2)\n")
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 1)
            self.assertIn("docs/a.md:1: broken link: ../README.md#notes-2", out)

    def test_broken_link_and_image_fail(self):
        with TempRoot() as t:
            t.write("README.md", "[a](nope.md)\n\n![b](img/missing.png)\n")
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 1)
            self.assertIn("README.md:1: broken link: nope.md", out)
            self.assertIn("README.md:3: broken link: img/missing.png", out)

    def test_skills_are_scanned(self):
        with TempRoot() as t:
            t.write("skills/x/SKILL.md", "[bad](references/none.md)\n")
            self.assertEqual(run_main(mod, t.root)[0], 1)

    def test_copy_skills_are_scanned(self):
        with TempRoot() as t:
            t.write("copy-skills/x/SKILL.md", "[bad](references/none.md)\n")
            self.assertEqual(run_main(mod, t.root)[0], 1)
            t.write("copy-skills/x/SKILL.md", "[ok](../README.md)\n")
            t.write("copy-skills/README.md", "# Copy\n")
            self.assertEqual(run_main(mod, t.root)[0], 0)

    def test_withdrawn_skills_are_scanned(self):
        with TempRoot() as t:
            t.write("withdrawn/x/SKILL.md", "[bad](references/none.md)\n")
            self.assertEqual(run_main(mod, t.root)[0], 1)

    def test_withdrawn_evidence_folders_are_not_scanned(self):
        with TempRoot() as t:
            t.write("withdrawn/x-v1-evidence/runs/t1/with.md", "[ignored](missing.md)\n")
            self.assertEqual(run_main(mod, t.root)[0], 0)

    def test_withdrawn_evidence_notes_are_scanned(self):
        with TempRoot() as t:
            t.write("withdrawn/x-v1-evidence/NOTES.md", "[bad](missing.md)\n")
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 1)
            self.assertIn("withdrawn/x-v1-evidence/NOTES.md:1: broken link: missing.md", out)
            t.write("withdrawn/x-v1-evidence/NOTES.md", "# Notes\n\n[ok](#notes)\n")
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 0, out)

    def test_top_level_and_evals_docs_are_scanned_but_run_folders_are_not(self):
        with TempRoot() as t:
            t.write("CONTRIBUTING.md", "[bad](nope.md)\n")
            t.write("evals/README.md", "[bad](SCHEMA.md)\n")
            t.write("evals/demo/runs/t1/with.md", "[ignored](missing.md)\n")
            code, out = run_main(mod, t.root)
            self.assertEqual(code, 1)
            self.assertIn("CONTRIBUTING.md:1: broken link: nope.md", out)
            self.assertIn("evals/README.md:1: broken link: SCHEMA.md", out)
            self.assertNotIn("runs/t1", out)

    def test_links_in_code_are_ignored(self):
        with TempRoot() as t:
            t.write("README.md", "`[a](nope.md)`\n\n```\n[b](nope.md)\n```\n")
            self.assertEqual(run_main(mod, t.root)[0], 0)

    def test_empty_repo_passes(self):
        with TempRoot() as t:
            self.assertEqual(run_main(mod, t.root)[0], 0)


if __name__ == "__main__":
    unittest.main()
