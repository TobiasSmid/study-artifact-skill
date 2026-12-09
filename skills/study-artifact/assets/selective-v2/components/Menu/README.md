A menu is a short list of actions or choices that opens from an icon button or a field. It floats on `paper-raised` with a 1px `line-strong` border, and has no shadow.

```html
<span class="sel-pop">
  <button class="sel-iconbtn" type="button" aria-label="More for notes memory" aria-haspopup="menu" aria-expanded="true">…more icon…</button>
  <div class="sel-menu" role="menu">
    <div class="sel-menu-head">Notes memory</div>
    <a class="sel-menu-item" role="menuitem" href="/rename">Rename</a>
    <button class="sel-menu-item" role="menuitem" type="button"><i class="sel-icon sel-i-copy"></i>Duplicate <span class="sel-num">Ctrl D</span></button>
    <div class="sel-menu-sep"></div>
    <button class="sel-menu-item sel-menu-item-bad" role="menuitem" type="button">Delete</button>
  </div>
</span>
```

In React: `<Selective2.Menu label="More for notes memory" items={[{label:'Rename', icon:'edit', onSelect}, {separator:true}, {label:'Delete', icon:'trash', tone:'bad', onSelect}]} />`. An item is `{label, icon, shortcut, href, onSelect, tone, selected}`, a heading is `{heading}`. It closes on a pick, on Escape and on a click outside.

- This is where an app's further actions live, so a row or a frame has one `more` button instead of a row of buttons. Put the most common action first and the destructive one last, after a separator.
- Items are 40px tall and wash `hover` on hover; a `bad` item fills red on hover and focus like a `bad` button. Focus is the same `hover` wash plus a 1px inset `ink` line.
- A menu that picks one value marks the current item with an emerald dot and leaves the others with an empty slot (`sel-dot-none`). It is not a checkbox list.
- Icons in a menu are optional but all or none. Shortcuts are `sel-num` at the end. At most about eight items; more is a page, not a menu.
- A tooltip names an icon-only control: `data-tip="Copy"` on any element shows a bordered label above it on hover and focus. Do not use a tooltip for anything that matters, and never for a sentence.
