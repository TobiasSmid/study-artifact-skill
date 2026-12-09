A select is a `Field` whose control is a `select`: the same label in the border, the same 44px height, with a small arrow at the right.

```html
<div class="sel-field">
  <label for="shelf">Shelf</label>
  <select id="shelf" class="sel-input"><option>Your bots</option><option>Organizers</option></select>
</div>
```

- You provide the label and the options. The first option is a real choice, not "Choose…", unless nothing may be chosen.
- Use it for five or more choices, or when space is tight. Two to four choices that fit on one line are a `sel-btngroup` or radios, so every choice is visible.
- This version styles the browser's own list. The Selective dropdown script from the first system (`select.js`) has not been moved over yet.
