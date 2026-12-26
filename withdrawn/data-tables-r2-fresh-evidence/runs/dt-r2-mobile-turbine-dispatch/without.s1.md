**Use collapsible rows inside a real table.** Keep Turbine ID, Priority and Power Loss visible, and put everything else in an expandable detail row. Three columns fit at 360px, so techs can compare down a column without scrolling sideways.

```
Turbine            Priority ↓    Loss (kW)
──────────────────────────────────────────
▸ T-014            Critical          1,850
  Sector N · Unassigned
──────────────────────────────────────────
▾ T-007            High              1,200
  Sector E · En route
    Fault code, wind speed, crew, ETA
```

The other patterns fit this task less well:
- **Stacked cards:** values no longer line up, so comparing them means scrolling and remembering.
- **Sticky-column scroll:** checking one turbine's details means panning across the remaining columns.
- **Hiding columns:** techs lose the full details they need after choosing.

I'd add Sector and Dispatch Status as a second line, so nobody drives across the site to a turbine another crew already has. If wind speed determines whether a tech can climb, show that in the collapsed row too.

## Keyboard and screen-reader requirements

```html
<table>
  <caption>Faulted turbines</caption>
  <thead>
    <tr>
      <th scope="col">Turbine</th>
      <th scope="col" aria-sort="descending"><button type="button">Priority</button></th>
      <th scope="col"><button type="button">Loss (kW)</button></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">
        <button type="button" aria-expanded="false" aria-controls="d-T014">T-014</button>
        <span>Sector N · Unassigned</span>
      </th>
      <td>Critical</td>
      <td>1,850</td>
    </tr>
    <tr id="d-T014" hidden>
      <td colspan="3"><dl><!-- remaining fields as dt/dd pairs --></dl></td>
    </tr>
  </tbody>
</table>
```

- **Keep table semantics.** Avoid `display: block`, `flex` or `grid` on table elements, which can strip the semantics in some browsers. Don't add `role="grid"` unless you're building full arrow-key navigation.
- **Toggle with a real button.** A click handler on the `<tr>` alone is unreachable by keyboard. Update `aria-expanded` and `hidden` together, and leave focus on the button.
- **Make sorting perceivable.** Set `aria-sort` on the active header only. Sort Priority by severity, not alphabetically, and keep expanded rows attached to their parent rows.
- **Don't reorder under the user.** When live data arrives, announce "Updates available" in a polite live region and let them refresh. Show a "last updated" time, since on-site signal may be poor.
- **Don't rely on color.** Write out the priority as text, and check contrast for use in sunlight.
- **Size targets for gloves.** WCAG 2.2 AA requires at least 24×24px (with a spacing exception), but I'd use 48px for the toggle and sort buttons.
- **Survive zoom and large text.** Let cells wrap, and test at 320px width and 200% text size.
- **Keep focus visible.** A sticky header mustn't cover the focused row.

Test with VoiceOver on iOS Safari, TalkBack on Android Chrome, and an external keyboard. Check that column headers are announced when moving between cells and that expanded details are read directly after their row.
