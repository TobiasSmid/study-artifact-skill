Data is one short fact in a frame's border or at the end of a row: a state led by its dot, a count, a time or a range.

```html
<span class="sel-data"><i class="sel-dot sel-dot-good"></i>Online</span>
<span class="sel-data"><i class="sel-dot sel-dot-bad"></i>4 late</span>
<span class="sel-data sel-muted"><i class="sel-dot sel-dot-muted sel-dot-ring"></i>Idle</span>
<span class="sel-data"><span class="sel-num">62%</span></span>
```

In React: `<Selective2.Data tone="good">Online</Selective2.Data>` (`tone`, `ring`, `mono`, `muted`).

- A state is a dot and its word, always both: `good` (`accent`) for on track, `warn` (`warning`) for waiting or nearly full, `bad` (`danger`) for late or failed, a `muted` ring for idle or off. The word stays `ink`; the dot carries the colour.
- A number is `sel-num` (Geist Mono). A plain helper fact ("Next 14 days") is `sel-muted` with no dot.
- This replaces every chip, badge, pill and coloured status word. Never put a background or a border on it, and never write it in capitals.
- Keep it to three words. In a frame border show at most three facts.
