**One-liner** (`description` in `package.json`)

```text
Sort keys in translation JSON files and flag duplicate keys and keys missing from other languages.
```

**README**

````markdown
# Lingotidy

Keeps translation JSON files sorted and shows where they've drifted apart.

- **Sort keys** in translation files.
- **Flag duplicate keys.** Most JSON parsers silently keep only the last value, so an earlier translation can vanish unnoticed.
- **Flag missing keys** that exist in one language but not in another.

## Example

`en.json`

```json
{
  "save": "Save",
  "cancel": "Cancel",
  "save": "Save changes"
}
```

`de.json`

```json
{
  "cancel": "Abbrechen"
}
```

Lingotidy flags `save` twice over: it's duplicated in `en.json` and missing from `de.json`. Sorting puts `cancel` ahead of the `save` entries.
````

Before publishing, add the parts I didn't have facts for:

- **Usage:** command names, and whether it sorts on save or only on demand.
- **Setup:** how it finds translation files and tells which language each one is.
- **Limits:** whether it handles nested keys, and what sort order it uses. I assumed alphabetical in the example.
