**Use collapsible rows.** Show a three-column table (Turbine, Priority, Power Loss) and let each row expand to show the rest. Techs can compare the two deciding values down the screen, then open one turbine for full details.

| Pattern | Fit for this job |
|---|---|
| **Collapsible rows** | Keeps comparison and full details, with no sideways scrolling |
| Horizontal scroll, sticky ID | Keeps everything, but a sticky ID plus Priority and Power Loss already nearly fills the screen, and the other six columns mean swiping |
| Stacked cards | With 9 fields each, you'd see only one or two turbines at a time, which makes comparing hard |
| Hiding columns only | Comparison works, but the full details are lost |

## Layout

Example values are made up.

| Turbine | Priority | Loss (kW) |
|---|---|---:|
| **▸ WT-014**<br>Unassigned | Critical | 1,850 |
| **▸ WT-007**<br>En route | High | 1,200 |
| **▸ WT-022**<br>Unassigned | High | 640 |

- **Show Dispatch Status under the Turbine ID.** Otherwise a tech could pick a turbine and drive out before learning another crew is already on the way.
- **Sort by Priority, then Power Loss (highest first)** by default.
- **Order the expanded details** as Fault Code, Site Sector, Wind Speed, Assigned Crew, ETA.
- **Fit 328px** (360 minus margins) with columns of about 152, 80 and 96px. Right-align Power Loss with tabular figures.

## Accessibility

```html
<table>
  <caption>Faulted turbines, sorted by priority, then power loss</caption>
  <thead>
    <tr>
      <th scope="col">Turbine</th>
      <th scope="col">Priority</th>
      <th scope="col">Loss (kW)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">
        <button type="button" aria-expanded="false" aria-controls="d-014">WT-014</button>
        <span>Unassigned</span>
      </th>
      <td>Critical</td>
      <td>1,850</td>
    </tr>
    <tr id="d-014" hidden>
      <td colspan="3">
        <dl>
          <dt>Fault code</dt><dd>…</dd>
          <!-- remaining fields -->
        </dl>
      </td>
    </tr>
  </tbody>
</table>
```

- **Use a real button** for expanding, at least 44px tall. A click handler on the `<tr>` alone can't be reached by keyboard, and `role="button"` on the row breaks table semantics.
- **Toggle `aria-expanded` and `hidden` together.** Hiding details with only zero height or opacity leaves them exposed to screen readers.
- **Keep focus on the button** after expanding, so the details come next in reading order.
- **Keep the table semantics.** Avoid `display: block` or `flex` on table elements, and don't add `role="grid"`.
- **Write Priority as a word**, with color and icons as extras. This also helps in glare.
- **If columns are sortable,** put a button in the header, set `aria-sort`, and announce the new order in a live region.
- **Preserve state on data refresh.** Keep the open row and focus, and don't reorder rows under someone's finger. An "Updates available" button works well.

## Before shipping

- Test with VoiceOver on iOS and TalkBack on Android, plus an external keyboard.
- Check 200% text size, letting the status line and headers wrap.
- Show a "last updated" time, since site connectivity may be poor and stale dispatch status could send two crews to one turbine.

One thing to confirm with the techs: if drive distance affects which turbine they pick, Site Sector should join the status line under the ID.
