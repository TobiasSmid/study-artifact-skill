A meter shows how much as a row of dots: filled `accent` for what is used or done, `line-strong` for what is left.

```html
<span class="sel-meter" style="--n:10;--k:7" role="img" aria-label="71% full"><i></i></span>
```

In React: `<Selective2.Meter value={7} total={10} label="71% full" />`.

- You provide `--n` (how many dots, 4 to 12) and `--k` (how many are filled), and an `aria-label` that says it in words. Round to whole dots.
- Put the exact figure beside it in `sel-num` when it matters ("71%", "6 min left").
- `sel-meter-warn` turns the filled dots `warning` when it is nearly full or nearly out; `sel-meter-bad` turns them `danger` when it is over. Say so in the words too.
- It sits in a frame border, a table cell or a row. Never draw a bar, a ring or a percentage circle.
