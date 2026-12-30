**One-liner** (`description` in `package.json`)

```
Sort keys in translation JSON files and flag duplicate keys and keys missing from other languages.
```

**README**

````markdown
# Lingotidy

Sorts keys in translation JSON files and flags duplicate keys and keys missing from other languages.

## What it does

- **Sorts keys** in your translation files.
- **Flags duplicate keys**, where JSON parsers would typically keep only one value without telling you.
- **Flags missing keys** that exist in one language but not in another.

## Example

`en.json`

```json
{
  "save": "Save",
  "cancel": "Cancel",
  "save": "Save changes"
}
```

`fr.json`

```json
{
  "save": "Enregistrer"
}
```

Lingotidy flags `save` as a duplicate in `en.json` and `cancel` as missing from `fr.json`. Sorting puts `cancel` before `save`.
````

Before publishing, add these to the README, since I didn't have the details and didn't want to guess:

- **Usage:** how to run it (command name, on save, or both) and any settings.
- **File layout:** how it matches languages (e.g. `en.json`/`fr.json` or `locales/en/*.json`).
- **Limits:** whether it handles nested keys, and what sorting does with duplicates. If sorting can drop a value, say so clearly.
