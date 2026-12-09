An icon button is a bare glyph with no box and no border, for places a bordered button would be too heavy: inside a frame border, at the end of a row, in the composer.

```html
<span class="sel-iconbtns">
  <button class="sel-iconbtn" type="button" aria-label="Previous month">…chevron svg…</button>
  <button class="sel-iconbtn" type="button" aria-label="Next month">…chevron svg…</button>
</span>
```

- You provide the icon (`<i class="sel-icon sel-i-NAME">`, any name from `Icon`) and always an `aria-label` that says what it does; add `data-tip` with the same words when the meaning is not obvious.
- In a frame border it is 28 by 24px and sits centred on the border line; never wrap it in a box or a bordered group there.
- Elsewhere use `sel-iconbtn-lg` (44 by 44px) so it is easy to hit.
- Hover washes `hover`; focus is the same wash plus a 1px inset `ink` line. It has no meaning colour: an action that deletes is a `bad` `Button` with a word on it.
- One `more` button per thing collects its further actions in a menu, so they do not each need a button.
