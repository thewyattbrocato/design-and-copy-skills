**Use collapsible rows, built as a real table.** Each collapsed row shows Turbine ID, Priority and Power Loss, and expands to show the other six fields.

| Pattern | Fit for this task |
|---|---|
| **Collapsible rows** | Priority and Power Loss stay aligned for scanning, and full details are one tap away |
| Stacked cards | Nine fields per card means only a couple fit on screen, so comparing relies on memory |
| Sticky column + horizontal scroll | Can work for comparing, but reading one turbine's details means panning sideways and losing context |
| Hiding columns | Fails the "check full details" requirement unless you add a way to get them back, such as expansion |

```
Turbine           Priority ↓    Loss (kW)
▸ T-014           ▲ Critical        1,850
  Unassigned
▾ T-007           ▲ Critical        1,200
  En route
    Sector, Fault code, Wind (m/s),
    Crew, ETA
```

I'd put **Dispatch Status** as a second line under the ID, so nobody drives to a turbine another crew is already handling. Confirm that with your techs.

**Keyboard and screen reader requirements**

```html
<tr>
  <th scope="row">
    <button aria-expanded="false" aria-controls="d-T014">T-014</button>
    <span>Unassigned</span>
  </th>
  <td>Critical</td>
  <td>1,850</td>
</tr>
<tr id="d-T014" hidden>
  <td colspan="3"><dl><!-- remaining fields as dt/dd pairs --></dl></td>
</tr>
```

- **Keep table semantics.** Setting `display: block` or `flex` on table elements can strip them in some browsers.
- **Use a real `<button>` to expand.** A click handler on `<tr>` alone can't be reached by keyboard. You can enlarge the button's hit area to cover the row.
- **Hide closed details completely** with `hidden`. Zero height or off-screen positioning leaves them readable or focusable.
- **Make sorting accessible.** Put buttons inside the Priority and Loss headers and set `aria-sort` on the sorted `<th>`. Sort Priority by severity, not alphabetically, with Power Loss as the tiebreaker.
- **Preserve state on sort and refresh.** Keep focus and expanded rows attached to the same turbine.
- **Don't reorder rows unprompted.** On live updates, offer an "Updates available" button and announce it politely with `role="status"`.
- **Don't rely on color for priority.** Show the word, plus an icon or shape if you like.

**For field conditions**

- Make touch targets about 48px for gloved hands (WCAG 2.2 AA requires only 24px).
- Use high contrast for sunlight.
- Check 320px width and 200% text size, letting text wrap rather than truncate.
- Show a "last updated" time, since site connectivity may be patchy.

**Before shipping,** test with VoiceOver on iOS, TalkBack on Android and an external keyboard. Check that expanded state is announced and that moving between cells still reads the right column headers, especially around the detail rows.
