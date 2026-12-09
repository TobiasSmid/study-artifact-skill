The tracker shows a week of habits as a grid of dots: one row per habit, one column per day, the streak at the end.

```html
<div class="sel-tracker">
  <div class="sel-tracker-row sel-tracker-head"><span></span><span>Mon</span>…<span class="sel-tracker-today">Thu</span>…<span></span></div>
  <div class="sel-tracker-row"><span>Stretch</span>
    <span class="sel-tracker-cell"><i class="sel-hdot sel-hdot-done"></i></span>…
    <span class="sel-tracker-cell sel-tracker-today"><i class="sel-hdot sel-hdot-open"></i></span>…
    <span class="sel-num">12 days</span></div>
</div>
```

- Four dot states: `sel-hdot-done` (filled `accent`), `sel-hdot-open` (an `accent` ring: today, not done yet), `sel-hdot-missed` (a small `line-strong` dot) and `sel-hdot-later` (a `line-strong` ring).
- Today's column is washed `accent-tint`. The streak is `sel-num` in words ("12 days").
- Always show the `sel-legend` under it, and give each dot a text alternative (`title` or a visually hidden word).
- Put today's total in the frame border as a `Meter` and a count. To tick today's habit in a list, use `sel-habit` from `Check`.
