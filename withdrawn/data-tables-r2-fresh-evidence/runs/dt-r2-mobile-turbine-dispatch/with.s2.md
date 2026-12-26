**Use collapsible rows, with the less-needed columns moved into each row's detail panel.** That keeps Priority and Power Loss side by side for comparison, and puts all the other fields one tap away.

| Option | Verdict |
|---|---|
| Collapsible rows | **Pick this.** It fits both jobs: comparing, then inspecting. |
| Sticky-column horizontal scroll | Good for comparing many columns, but you only need two, and reading one record means panning. |
| Stacked cards | Few turbines fit on screen, so comparing means scrolling and remembering. |
| Hiding columns outright | Loses the details techs need. |

## Layout at 360px

Illustrative data:

| Turbine | Priority ▼ | Loss (kW) |
|---|---|---:|
| ▸ **WT-014**<br>North · Unassigned | Critical | 1,850 |
| ▸ **WT-007**<br>East · En route | High | 2,100 |
| ▸ **WT-022**<br>North · Unassigned | High | 640 |

- **Second line:** I'd put Site Sector and Dispatch Status under the ID. Distance affects the choice, and status stops someone driving to a turbine another crew already has.
- **Detail panel:** Fault Code, Wind Speed, Assigned Crew and ETA. If wind limits whether anyone can climb, also flag over-limit turbines in the collapsed row.
- **Default sort:** Priority, then Power Loss from highest to lowest, with both sortable.
- **Cells:** Right-align Loss with tabular figures, write Priority as a word (color only as an extra), and show "—" for no ETA rather than a blank.

## Keyboard and screen readers

```html
<table>
  <caption>Faulted turbines, updated 14:05</caption>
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
        <button type="button" aria-expanded="false" aria-controls="d-014">WT-014</button>
        <span>North · Unassigned</span>
      </th>
      <td>Critical</td>
      <td class="num">1,850</td>
    </tr>
    <tr id="d-014" hidden>
      <td colspan="3">
        <dl>
          <dt>Fault code</dt><dd>…</dd>
          <!-- wind speed, crew, ETA -->
        </dl>
      </td>
    </tr>
  </tbody>
</table>
```

1. **Use a real button to expand.** A click handler on the `<tr>` alone can't be reached by keyboard. Toggle `aria-expanded` and `hidden` together, and leave focus on the button.
2. **Keep native table layout.** Setting `display: block` or `flex` on table elements can strip table semantics in some browsers.
3. **Keep collapsed content truly hidden.** Use `hidden`, not zero height or opacity, so screen readers and Tab skip it.
4. **Handle sorting carefully.** Move each row with its detail row, keep it expanded, update `aria-sort`, and announce the new order in a live region.
5. **Don't reorder on refresh without warning.** Offer an "Updates available" button so rows don't jump under someone's finger or focus.
6. **Size for field use.** Make targets at least 44px, keep action text around 16px, use a visible focus ring and check contrast in sunlight.
7. **Don't block zoom.** Test at 320px and with large text, and let headers and the second line wrap.

Before release, test with VoiceOver on iOS and TalkBack on Android, plus an external keyboard. Also design the offline or stale-data state, since an old Dispatch Status could send two crews to the same turbine.
