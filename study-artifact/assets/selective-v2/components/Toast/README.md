A toast tells the owner that something they did has happened, then leaves. It is one line on `paper-raised` with a 1px `line-strong` border, a dot for the outcome and plain words.

```html
<div class="sel-toasts">
  <div class="sel-toast" role="status">
    <i class="sel-dot sel-dot-good"></i><span>Notes saved.</span>
    <a class="sel-action" href="#">Undo</a>
    <button class="sel-iconbtn" type="button" aria-label="Dismiss"><i class="sel-icon sel-i-close"></i></button>
  </div>
</div>
```

In React: `<Selective2.Toast tone="good" action={<a className="sel-action" …>Undo</a>} onClose={…}>Notes saved.</Selective2.Toast>`. Put toasts in `sel-toasts`, which pins them to the bottom left.

- Use it for the result of a small action (saved, copied, sent, failed). A problem that blocks the work, or anything that must be read, is a `Notice` in the page and stays until it is fixed.
- The dot says the outcome: `good`, `bad` or `muted`. The sentence says what happened with its numbers and, for a failure, what happens next. One optional link (Undo, Try again).
- Success toasts leave after 5 seconds; a failure stays until it is dismissed. `role="status"` for the first, `role="alert"` for the second. Show at most three.
