# email-design, held-out set: failed

Evidence only. The skill was built, tested on this blind held-out set and withdrawn without shipping.

- Generator `claude-sonnet-5-6` (`--model sonnet`), judge `claude:opus`, installed mode, 3 samples per arm, 10 tasks, seed 0, 2026-12-25.
- Loaded-only result: with 3 wins, without 4 losses, 3 ties over 10 tasks; mean rubric 4.540 with, 4.553 without (-0.013). Skill loaded in 30 of 30 with-skill samples.
- Baseline `claude-sonnet-5-6` already scored 4.553/5 on HTML email layout, Outlook MSO conditionals, VML buttons, Gmail clipping and accessibility; on two build tasks (`em-h02-security-reset-build`, `em-h03-guard-personal-note-build`) the skill's `@media (prefers-color-scheme: dark)` overrides caused dark-mode renders that the judge penalized against conventional light transactional/personal email renders, and on technical audits (`em-h05`, `em-h09`) baseline matched or beat the skill.
