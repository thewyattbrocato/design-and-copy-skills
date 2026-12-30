**One-liner**

> Sort translation JSON keys and catch duplicate or missing keys across languages.

**Description**

# Lingotidy

Keeps translation JSON files sorted and consistent.

- **Sorts keys** in translation files, so diffs stay readable and merge conflicts are easier to resolve.
- **Flags duplicate keys**, which JSON parsers typically resolve by silently keeping the last value.
- **Flags missing keys** that exist in one language file but not in another.

I left out commands, settings, file layout and nested-key support because I don't know how Lingotidy handles them. If you send me those, I can add a short "Usage" section.
