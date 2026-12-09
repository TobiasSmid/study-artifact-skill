A table for data that has real columns: a `line-strong` rule under the head, `line` rules between rows, no outer border of its own because it sits in a frame.

```html
<table class="sel-table">
  <thead><tr><th>Bot</th><th>Notes</th><th class="sel-right">Updated</th></tr></thead>
  <tbody><tr><td>Selective</td><td>…</td><td class="sel-right sel-num">14:10</td></tr></tbody>
</table>
```

- Head cells are `label` type in `ink-muted`, sentence case. Numbers, times and percentages are `sel-num` and right aligned with `sel-right`.
- Use `Rows` when an item is one thing with a title; use a table only when people compare down a column.
- On a narrow screen wrap the table in `sel-scroll-x`; never shrink the type.
- Cells never wrap: a time, a state or a number is always one line. The first column takes the leftover width and cuts its own text with an ellipsis, so the table always fits its frame and never pokes out of the border. Hide a column on narrow screens rather than letting the others wrap.
