**One-liner** (`description` in `package.json`)

```
Sort translation JSON keys, flag duplicates, and find keys missing from other languages.
```

**README**

````markdown
# Lingotidy

Lingotidy sorts the keys in your translation JSON files and flags:

- **Duplicate keys** in a file
- **Missing keys** that exist in one language but not in another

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

Before publishing, add how to run it (command names or on-save), how it finds which files belong together, and any settings. I didn't have those details, and developers will look for them. If it doesn't handle nested objects or some file layouts, say that too.
