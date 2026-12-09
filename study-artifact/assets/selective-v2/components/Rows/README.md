Rows are the list inside a frame: one item per line, divided by 1px `line` rules, at least 48px tall.

```html
<ul class="sel-rows">
  <li><span class="sel-time">13:30</span><i class="sel-dot sel-dot-lg" style="--dot: var(--data-4)"></i>
    <div class="sel-row-text"><span><b>Automata</b> Lecture</span><span class="sel-small">Until 15:15, Auditorium 04</span></div>
    <a class="sel-action" href="#">Add note</a></li>
</ul>
```

- A row reads left to right: an optional time (`sel-time`, mono), an optional category dot, the text (`sel-row-text`: a first line and an optional `sel-small` second line), then at most one action at the right edge, as a quiet `sel-action` link. When the row opens something, its first line is the link (`sel-quiet`) and there is no action at all.
- `sel-row-now` washes the row that is happening now in `accent-tint`; `sel-row-past` mutes a row that is over. A late second line is `sel-late` and says what is late in words.
- A task row is a `Check` with `sel-grow`. Add `sel-row-center` to a one-line row so its dot and time centre.
- Never box a row, never zebra-stripe, and never put a button in a row: a list of rows with a button each is a wall of boxes.
