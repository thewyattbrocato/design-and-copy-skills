**One-liner**

> Sort keys in translation JSON files and flag duplicate keys and keys missing across languages.

**README description**

# Lingotidy

Keeps translation JSON files sorted and consistent.

- **Sorts keys** in your translation files
- **Flags duplicate keys**, which JSON parsers usually resolve by silently keeping the last value
- **Flags missing keys** that exist in one language file but not in another

I left out commands, settings, nested-key handling, file layout (such as `en.json` or `locales/en/common.json`) and sort-on-save because I don't know how Lingotidy handles them. Send me those details and I can add a short Usage section, which devs will likely look for.
