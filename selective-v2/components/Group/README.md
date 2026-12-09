A group heading splits the content of one frame or one page into named parts: a label, an optional count, and a `line` rule that runs to the right edge.

```html
<div class="sel-group">Any time <span class="sel-num">2</span></div>
<div class="sel-group">Your bots <span class="sel-num">3</span>
  <span class="sel-group-end"><a class="sel-action" href="#">New shelf</a></span>
</div>
```

- You provide the label (sentence case) and, when the group is a list, its count in `sel-num`.
- `sel-group-end` puts one quiet link (`sel-action`) or a helper line after the rule. Never a button.
- Use it in place of a nested frame. Do not use it as a page title, and do not put two rules next to each other.
