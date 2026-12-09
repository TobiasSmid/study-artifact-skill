A stat is one number a reader wants at a glance, with its name under it. Use stats for a summary at the top of a dashboard or a detail page, in a `Frame`.

```html
<div class="sel-stats">
  <div class="sel-stat">
    <span class="sel-stat-value">4</span>
    <span class="sel-stat-label">Tasks late</span>
    <span class="sel-data"><i class="sel-dot sel-dot-bad"></i>2 due today</span>
  </div>…
</div>
```

In React: `<Selective2.Stat label="Tasks late" value="4" note={…} />` inside `<Selective2.Stats>`.

- The value is Geist Mono at 28/36, no colour; the label is `body-small` in `ink-muted` and says what is counted ("Tasks late", not "Late"). Units sit beside the value in `sel-stat-unit`.
- A change or a state under it is `Data` with a dot ("1h 10m more than last week"), never an arrow, a percentage chip or a green number. Progress is a `Meter`.
- Four stats at most in a row; they wrap on narrow screens. If there are more, they are a table.
