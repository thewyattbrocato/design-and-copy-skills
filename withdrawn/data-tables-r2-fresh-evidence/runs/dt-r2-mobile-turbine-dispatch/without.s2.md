**Use collapsible rows, built as a real three-column table.** Each row shows Turbine ID, Priority and Power Loss, and expands to show the other fields. Techs can compare down a column, then open one turbine for details.

| Pattern | Fit for this task |
|---|---|
| **Collapsible rows** | Keeps comparison and full details on one screen |
| Sticky-column scroll | Keeps all data, but you'd pan sideways to read one turbine's details |
| Stacked cards | Good for reading one turbine, poor for comparing because few fit on screen |
| Hiding columns | Fails the "check full details" requirement unless you add a way back to them |

### Layout

```
Turbine ▲▼          Priority ▲▼   Loss (kW) ▲▼
──────────────────────────────────────────────
▸ T-014             Critical             1,250
  Unassigned
──────────────────────────────────────────────
▾ T-007             High                   980
  Crew en route
    Sector, Fault code, Wind speed,
    Assigned crew, ETA
```

I'd put **Dispatch Status** under the Turbine ID in the collapsed row, so nobody has to open a row to learn another crew already has it. Sort by priority, then power loss, by default.

### Markup

```html
<tr>
  <th scope="row">
    <button type="button" aria-expanded="false" aria-controls="d-t014">T-014</button>
    <span>Unassigned</span>
  </th>
  <td>Critical</td>
  <td>1,250</td>
</tr>
<tr id="d-t014" hidden>
  <td colspan="3">
    <dl>
      <dt>Site sector</dt><dd>…</dd>
      <!-- fault code, wind speed (m/s), crew, ETA -->
    </dl>
  </td>
</tr>
```

### What to get right

- **Table semantics:** don't apply `display: block`, `flex` or `grid` to table elements, since some browser and screen reader combinations then stop treating it as a table.
- **Expand control:** use a native `<button>`, not a click handler on the `<tr>`. Toggle `aria-expanded` and `hidden` together, and leave focus on the button. Don't rely on `aria-controls` to move users to the details, as support is limited. Place the detail row immediately after its parent.
- **Sorting:** put a button inside each sortable header, set `aria-sort` on the active `<th>` only, and keep expanded rows attached to their parents when sorting.
- **Priority:** always show the word. Color can reinforce it but can't be the only cue. Sort by severity rank, not alphabetically.
- **Touch targets:** WCAG 2.2 AA requires at least 24×24 CSS px (with a spacing exception). For gloved hands, aim for 48px.
- **Reflow and zoom:** 360px is your design width, but test at 320px and with enlarged text. Let labels wrap rather than truncate.
- **Live updates:** don't reorder rows under someone's finger or focus. Offer an "Updates available" button, announce it politely, and show when the data was last refreshed, especially if site signal is poor.
- **Sunlight:** use strong contrast and don't use light gray for secondary text.

### Test before shipping

Try VoiceOver on iOS Safari and TalkBack on Android Chrome, plus an external keyboard. Check that you can move by column and hear the headers, that expanded state is announced, that hidden details are skipped, and that focus stays visible and in place after expanding or sorting.
