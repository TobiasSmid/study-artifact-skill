Facts are the name and value pairs of one thing: its details, its settings summary, the answer to "what is this". Use them in a `Frame` instead of a form when nothing is editable here.

```html
<dl class="sel-facts">
  <div><dt>Handle</dt><dd class="sel-num">@school_organizer</dd></div>
  <div><dt>State</dt><dd><span class="sel-data"><i class="sel-dot sel-dot-good"></i>Online</span></dd></div>
</dl>
```

In React: `<Selective2.Facts items={[['Handle', '@school_organizer', true], ['State', <Data tone="good">Online</Data>]]} />` (a third value `true` sets the value in mono).

- The name is `body-small` in `ink-muted` in a 160px column; the value is body text, and `sel-num` for handles, ids, dates and numbers. A state is `Data`, progress a `Meter`.
- Rows are at least 48px with a `line` rule between them. The frame's one `sel-action` link (Edit) goes in the border.
- More than eight facts, or facts people compare across things, is a `Table`.
