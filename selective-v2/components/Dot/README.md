The dot is the system's one mark: it shows state, category and progress, and it is the only round shape.

```html
<i class="sel-dot sel-dot-good"></i>
<i class="sel-dot sel-dot-ring sel-dot-muted"></i>
<i class="sel-dot sel-dot-lg" style="--dot: var(--data-4)"></i>
```

- Meaning: `sel-dot-good`, `sel-dot-warn`, `sel-dot-bad`, `sel-dot-muted`, `sel-dot-ink`. With no tone it is `accent`.
- Category: set `--dot` to a data colour (`var(--data-4)`). A course, an area or a project keeps its colour everywhere. Take data colours in order from `data-1`; `data-9` to `data-12` are the four task lists (`colors.json`).
- Filled means it is there or on; `sel-dot-ring` means not yet, off, or a task as against an event.
- Sizes: 8px by default, `sel-dot-lg` 10px for a category dot in a row or a day, `sel-dot-sm` 5px inside a month cell.
- A dot never stands alone for a state: a word sits beside it, or the thing it marks has a legend in view.
- Do not make anything else round: no round buttons, avatars, corners or pills.
