#!/usr/bin/env python3
"""Validate <root>/<name>/SKILL.md structure for every skill folder (skills/, copy-skills/, withdrawn/)."""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mdlinks import broken_links, relative_links, resolve  # noqa: E402
from roots import LIVE_ROOTS, SKILL_ROOTS, skill_dirs  # noqa: E402

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SLUG_PAT = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*"
SLUG = re.compile(SLUG_PAT)
MAX_NAME, MAX_DESCRIPTION, MAX_BODY_LINES = 64, 1024, 500
KEY = re.compile(r"^([A-Za-z_][\w-]*):\s*(.*)$")
HEADING = re.compile(r"^#{1,6}\s+(.*)$")
NOT_FOR_CLAUSE = re.compile(r"(?<=[.;:])\s+not for\s", re.IGNORECASE)
PAREN_GROUP = re.compile(r"\(([^)]+)\)")
GROUP_SEP = re.compile(r"[,;/]|\s+(?:and|or)\s+")
BACKTICK_SLUG = re.compile(rf"`({SLUG_PAT})`")
IF_INSTALLED_SLUG = re.compile(rf"`({SLUG_PAT})`(?=,?\s+if\s+(?:installed|available))", re.IGNORECASE)
USE_SLUG = re.compile(rf"\buse\s+`({SLUG_PAT})`", re.IGNORECASE)
# Backticked WAI-ARIA HTML attributes (e.g. `aria-label`, `aria-hidden`) in `When not to use` prose are not
# neighbor skill slugs.
NON_SKILL_BACKTICK_PREFIXES = ("aria-",)
# Deferred dangling neighbor slugs whose SKILL.md edits could not be re-evaluated yet because the original
# held-out model/judge hit quota limits (agy:gemini-4-neon-medium and agy:gpt-6.3-astra-medium, 429 on 2026-12-27).
# Remove each entry as soon as the slug is updated and its held-out suite is rerun under the same judge.
DEFERRED_NEIGHBOR_SLUGS = {
    ("image-composition-and-lighting", "image-prompt-direction"),
    # honest-claims was removed on 2026-12-30 (withdrawn/honest-claims-pulled-evidence/). These skills still name it;
    # editing them would invalidate held-out results that cannot all be rerun under their original judge.
    ("ad-copy", "honest-claims"),
    ("agent-interface-design", "honest-claims"),
    ("ai-interaction-design", "honest-claims"),
    ("app-store-and-marketplace-copy", "honest-claims"),
    ("editing-and-cutting", "honest-claims"),
    ("editorial-infographics", "honest-claims"),
    ("email-and-sequences", "honest-claims"),
    ("fair-persuasion", "honest-claims"),
    ("image-error-review", "honest-claims"),
    ("image-post-production-and-delivery", "honest-claims"),
    ("offers-and-value-propositions", "honest-claims"),
    ("privacy-terms-and-legal-copy", "honest-claims"),
    ("product-naming-and-nomenclature", "honest-claims"),
    ("sales-conversations", "honest-claims"),
    ("short-form-video-adaptation", "honest-claims"),
    ("sms-and-short-messaging-copy", "honest-claims"),
    ("video-and-demo-scripting", "honest-claims"),
    ("video-editing-and-pacing", "honest-claims"),
    ("video-shot-prompting", "honest-claims"),
}


def parse_frontmatter(text):
    """Return (fields, body_lines) or (None, error). Supports plain and folded/literal scalars."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing YAML frontmatter (file must start with '---')"
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, "frontmatter is not closed with '---'"
    fields, key = {}, None
    for raw in lines[1:end]:
        m = KEY.match(raw)
        if m and not raw.startswith((" ", "\t")):
            key, value = m.group(1), m.group(2).strip()
            if value in (">", ">-", ">+", "|", "|-", "|+"):
                value = ""
            fields[key] = value
        elif key and raw.strip():
            fields[key] = (fields[key] + " " + raw.strip()).strip()
    return fields, lines[end + 1:]


def plain_scalar_problems(text):
    """Front matter keys whose unquoted one-line value holds a colon and a space.

    YAML reads that as the start of a nested key, so strict parsers reject the file even though the
    line reader above accepts it. Quote the value or use the folded form (`key: >-`, then the text indented).
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), len(lines))
    problems = []
    for raw in lines[1:end]:
        m = KEY.match(raw)
        if m and not raw.startswith((" ", "\t")):
            value = m.group(2).strip()
            if value and value[0] not in "\"'>|" and ": " in value:
                problems.append(m.group(1))
    return problems


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def dangling_neighbor_slugs(text, live_names, skill_name=None):
    """Return error strings for neighbor skill slugs referenced in `text` that are not in `live_names`.

    Checks parenthesized slug lists in the description's `Not for ...` clause and routing slugs in the
    `When not to use` body section (backticked slugs after `: `, before `if installed/available`, after `use `, or inside parentheses)."""
    fields, body = parse_frontmatter(text)
    if fields is None:
        return []
    errors = []
    desc = unquote(fields.get("description", ""))
    m = NOT_FOR_CLAUSE.search(desc)
    if m:
        clause = desc[m.end():]
        seen = set()
        for grp in PAREN_GROUP.findall(clause):
            parts = [p.strip() for p in GROUP_SEP.split(grp) if p.strip()]
            if parts and all(SLUG.fullmatch(p) for p in parts):
                for tok in parts:
                    if tok not in live_names and (skill_name, tok) not in DEFERRED_NEIGHBOR_SLUGS and tok not in seen:
                        seen.add(tok)
                        errors.append(f"description references unknown neighbor skill '{tok}'")
    body_start = len(text.splitlines()) - len(body) + 1
    in_wntu = False
    for line_no, line in enumerate(body, body_start):
        hm = HEADING.match(line)
        if hm:
            in_wntu = "when not to use" in hm.group(1).lower()
            continue
        if not in_wntu:
            continue
        found = set()
        if ": " in line:
            found.update(BACKTICK_SLUG.findall(line.split(": ", 1)[1]))
        found.update(IF_INSTALLED_SLUG.findall(line))
        found.update(USE_SLUG.findall(line))
        for grp in PAREN_GROUP.findall(line):
            found.update(BACKTICK_SLUG.findall(grp))
        for tok in sorted(found):
            if tok.startswith(NON_SKILL_BACKTICK_PREFIXES):
                continue
            if tok not in live_names and (skill_name, tok) not in DEFERRED_NEIGHBOR_SLUGS:
                errors.append(f"SKILL.md:{line_no}: references unknown neighbor skill '{tok}'")
    return errors


def validate_skill(skill_dir, live_names=None):
    errors = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return ["SKILL.md is missing"]
    text = skill_md.read_text(encoding="utf-8")
    fields, rest = parse_frontmatter(text)
    if fields is None:
        return [rest]

    for key in plain_scalar_problems(text):
        errors.append(
            f"frontmatter '{key}' is unquoted and contains a colon followed by a space, which strict YAML "
            f"parsers reject; use the folded form ('{key}: >-' then the text indented two spaces)"
        )

    name = unquote(fields.get("name", ""))
    if not name:
        errors.append("frontmatter 'name' is missing or empty")
    else:
        if not KEBAB.match(name):
            errors.append(f"name '{name}' is not kebab-case")
        if len(name) > MAX_NAME:
            errors.append(f"name is {len(name)} chars (max {MAX_NAME})")
        if name != skill_dir.name:
            errors.append(f"name '{name}' does not match directory '{skill_dir.name}'")

    description = unquote(fields.get("description", ""))
    if not description:
        errors.append("frontmatter 'description' is missing or empty")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"description is {len(description)} chars (max {MAX_DESCRIPTION})")

    if len(rest) > MAX_BODY_LINES:
        errors.append(f"body is {len(rest)} lines (max {MAX_BODY_LINES})")
    if not any((m := HEADING.match(l)) and "when not to use" in m.group(1).lower() for l in rest):
        errors.append("no heading containing 'When not to use'")

    for line, target in broken_links(skill_md):
        errors.append(f"SKILL.md:{line}: broken link: {target}")
    refs = skill_dir / "references"
    linked = set()
    for _, target in relative_links(skill_md.read_text(encoding="utf-8")):
        linked.add(resolve(skill_md, target))
    if refs.is_dir():
        for ref in sorted(p for p in refs.rglob("*") if p.is_file()):
            rel = ref.relative_to(skill_dir)
            if ref.resolve() not in linked:
                errors.append(f"{rel} is not linked from SKILL.md")
            if ref.suffix == ".md":
                for line, target in broken_links(ref):
                    errors.append(f"{rel}:{line}: broken link: {target}")
    if live_names is not None:
        errors.extend(dangling_neighbor_slugs(text, live_names, skill_name=skill_dir.name))
    return errors


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = p.parse_args(argv)
    failed = 0
    counts = {sub: 0 for sub in SKILL_ROOTS}
    owners = {}
    found = skill_dirs(args.root)
    live_names = {d.name for sub, d in found if sub in LIVE_ROOTS}
    for sub, d in found:
        counts[sub] += 1
        for err in validate_skill(d, live_names=live_names if sub in LIVE_ROOTS else None):
            print(f"{sub}/{d.name}: {err}")
            failed += 1
        # validate_skill checks name == directory; here the same name must not appear in two folders.
        if d.name in owners:
            print(f"{sub}/{d.name}: skill name '{d.name}' is already used by {owners[d.name]}/{d.name}")
            failed += 1
        else:
            owners[d.name] = sub
    copy = f" and {counts['copy-skills']} copy" if counts["copy-skills"] else ""
    extra = f" and {counts['withdrawn']} withdrawn" if counts["withdrawn"] else ""
    print(f"validated {counts['skills']} skills{copy}{extra}, {failed} problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
