A dialog asks for one decision that blocks the work: confirm something hard to undo, or fill in one short form. It is a raised sheet (`sel-dialog`, `paper-raised`, 1px `line` border) over a scrim, centred, at most 480px wide, and the sheet holds a `Frame`. The sheet is what the frame's title and close button sit inside: a title that cut the dialog's own outer edge would stick out above it like a tab.

```html
<div class="sel-scrim">
  <div class="sel-dialog sel-on-raised" role="dialog" aria-modal="true" aria-label="Delete notes memory" tabindex="-1">
    <section class="sel-frame">
      <header class="sel-frame-top">
        <div class="sel-frame-title"><h2>Delete notes memory</h2></div>
        <div class="sel-frame-data"><button class="sel-iconbtn" type="button" aria-label="Close"><i class="sel-icon sel-i-close"></i></button></div>
      </header>
      <div class="sel-frame-body"><p>This removes all 2,126 characters of notes. It cannot be undone.</p></div>
      <footer class="sel-frame-foot">
        <button class="sel-btn" type="button">Cancel</button>
        <button class="sel-btn sel-btn-bad" type="button">Delete notes</button>
      </footer>
    </section>
  </div>
</div>
```

In React: `<Selective2.Dialog open title="Delete notes memory" onClose={…} footer={…}>…</Selective2.Dialog>`; it closes on Escape and on a click on the scrim.

- The title is the question or the action as a phrase ("Delete notes memory"); the body says what will happen in one or two sentences with the numbers in it. No "Are you sure?".
- The footer has at most two buttons: Cancel, then the decision named by its verb and its object ("Delete notes"), classified `good` or `bad` by what it does. On open, focus Cancel for a `bad` decision and the first text field for a form; for a date or time field focus the dialog itself (`tabindex="-1"`), because focusing the field highlights one segment of it in the browser's blue. Return focus to the control that opened it only when the dialog was opened by keyboard.
- Close is the icon button in the border. Do not stack dialogs, and do not put a long form, a table or navigation in one: make it a page.
- Use `sel-on-raised` on the sheet so the title and fields cut the border with the right ground. The scrim is `ink` at 26% in light and `paper-sunken` at 78% in dark; it is the only transparency in the system.
