The things you tick: a square box for a task, a round dot for a habit, a square radio for one of a few, and a switch for a setting that applies at once.

```html
<label class="sel-check"><input type="checkbox"><i class="sel-box"></i><span>Lecture 1 PP recap</span></label>
<label class="sel-habit"><input type="checkbox"><i class="sel-box"></i><span>Stretch</span></label>
<label class="sel-radio"><input type="radio" name="ask"><i class="sel-ring"></i><span>Ask first</span></label>
<label class="sel-switch"><input type="checkbox"><i class="sel-track"></i><span>Morning brief</span></label>
```

- Tasks and files are square (`sel-check`): a thing you finish. A done task's label turns `ink-muted`; it is not struck through.
- Habits are round (`sel-habit`): a thing you repeat. This is the only round control, because dots are how the system shows repetition and progress.
- `sel-radio` picks one of a few visible choices. `sel-switch` turns a setting on or off with no Save; if a Save follows, use a `sel-check` instead.
- You provide the label, always visible and clickable. The whole label is at least 44px tall.
- Hover turns the box border `ink`; focus adds the 1px inset `ink` line.
