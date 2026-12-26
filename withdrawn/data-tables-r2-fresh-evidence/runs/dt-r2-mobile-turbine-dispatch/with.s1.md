**Use collapsible rows:** a real table with three columns (Turbine, Priority, Power Loss), where each row expands to show the rest. This keeps the two values techs compare side by side, with no sideways scrolling.

```
Turbine                  Priority    Loss (kW) ▼
──────────────────────────────────────────────
▸ WT-014                 Critical        1,850
  Sector B · Unassigned
──────────────────────────────────────────────
▾ WT-007                 High            1,200
  Sector A · En route
    Fault code     F-312
    Wind speed     11.4 m/s
    Assigned crew  Crew 2
    ETA            14:30
```

(The data is made up.)

I'd also put **Site Sector and Dispatch Status** on a second line under the ID. You didn't list them as comparison fields, but they affect where to drive: a tech shouldn't head to a turbine another crew is already handling. Check that with your techs.

**Why not the others**
- **Horizontal scroll:** Priority and Power Loss can be made adjacent, but full details then mean panning across one row.
- **Stacked cards:** fewer turbines fit on screen, which makes comparison harder.
- **Hiding columns alone:** techs lose the details they need after choosing.

**Keyboard and screen readers**

```html
<tr>
  <th scope="row">
    <button type="button" aria-expanded="false" aria-controls="wt014-detail">WT-014</button>
    <span class="meta">Sector B · Unassigned</span>
  </th>
  <td>Critical</td>
  <td class="num">1,850</td>
</tr>
<tr id="wt014-detail" hidden>
  <td colspan="3">
    <dl><!-- fault code, wind speed, crew, ETA --></dl>
  </td>
</tr>
```

- **Use a real button.** Don't put the only click handler on the `<tr>`. The button's target should be at least 44px tall.
- **Keep the detail row directly after its parent,** because support for `aria-controls` is patchy. Leave focus on the button when it expands.
- **Keep table semantics.** Don't set `display: block` or `flex` on table elements, which can strip them in some browsers. Don't add `role="grid"`.
- **Don't lose data.** Columns hidden with `display: none` are also hidden from screen readers, so every one must appear in the detail row.
- **Make sorting operable.** Put buttons in the Priority and Loss headers, set `aria-sort` on the active one only, and sort Priority by severity, not alphabetically.
- **Write status and priority as words.** Color can reinforce them but not replace them.
- **Survive refreshes.** Live updates shouldn't collapse open rows, drop focus or reorder rows while someone is reading.
- **Allow for zoom.** Check at 320px width and with 200% text size, letting the second line wrap. A sticky header shouldn't cover the focused row.

**For field use**
- Default to Priority first, then Power Loss descending.
- Show "Updated 14:05" and flag stale or offline data, since site coverage may be poor.

Before shipping, test with VoiceOver on iOS and TalkBack on Android: expand a row, read across it and change the sort.
