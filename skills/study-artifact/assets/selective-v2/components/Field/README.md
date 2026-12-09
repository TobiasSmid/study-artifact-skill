A text field whose label sits in its top border, the same way a frame carries its title.

```html
<div class="sel-field">
  <label for="handle">Handle</label>
  <input id="handle" class="sel-input" type="text">
  <span class="sel-help">Letters, numbers and underscores.</span>
</div>
```

In React: `<Selective2.Field label="Handle" help="…" error="…" />` (`multiline` for a textarea, `wide` to fill the row).

- You provide the label (sentence case, one or two words) and, when it helps, one helper line. A placeholder is an example, never the label.
- An error is `sel-field-bad` on the field: the border turns `danger`, a `danger` dot appears after the label, and the helper line says what is wrong and what to do. Set `aria-invalid` and point `aria-describedby` at the helper. Never show the browser's own validation bubble.
- `textarea.sel-input` grows with `rows`. Search is the same field with `type="search"` and the label Search.
- A field is 44px tall and at most 360px wide; `sel-field-wide` fills its container. Put fields and buttons that belong together in one `sel-controls` row: it lines them up on their top edge and wraps on a narrow screen.
- The label cuts the border with the ground colour: inside `sel-on-sunken` or `sel-on-raised` it follows. Leave 20px above a field for its label.
- Hover turns the border `ink`; focus adds a 1px inset `ink` line. No outer ring, no fill.
