The frame is the one container of the system: a 1px `line-strong` box whose title, or a set of tabs, sits in the top border on the left, with live data in the border on the right.

Use it for every widget, panel, card and form section. The border carries the chrome so the body is content only: never put a title, a count or a status row inside the body when it can sit in the border.

```html
<section class="sel-frame">
  <header class="sel-frame-top">
    <div class="sel-frame-title"><h3>Today</h3></div>
    <div class="sel-frame-data">
      <span class="sel-data"><i class="sel-dot sel-dot-good"></i>Now: Automata</span>
      <span class="sel-data"><i class="sel-dot sel-dot-bad"></i>4 late</span>
    </div>
  </header>
  <div class="sel-frame-body">…</div>
</section>
```

In React: `<Selective2.Frame title="Today" data={…} footer={…}>…</Frame>`, or `tabs={<Selective2.Tabs … />}` in place of `title`.

- Left of the border: one title (`h2` or `h3`, `label` type, sentence case) or one `Tabs`. Never both.
- Right of the border: at most three short facts, each a `Data` or a `Meter`, then at most one pair of plain `IconButton` arrows or one `more`. No bordered buttons, no links in boxes, no more than one line.
- A frame that opens something makes its title the link: `<h3><a href="…">Notes memory</a></h3>`. Do not add an Open button for it.
- Most frames have no footer. Add `sel-frame-foot` only when the frame is a form or a decision, for the one or two buttons that commit it (Save, Send, Allow and Deny). Further actions go behind one `more` `IconButton` at the end of the border data.
- What sits in the border is centred on the border line. When the title and the data do not fit side by side (a narrow frame, a phone), the data drops to a line of its own just inside the frame, right aligned; it never overlaps the title and the title is never cut to make room. Tabs wrap the same way.
- A frame stands on `paper`. On another ground set `sel-on-sunken` or `sel-on-raised` on the frame (or its parent) so the title cuts the border with the right colour.
- Every frame rises 12px (`frame-rise`) above its box, so frames are spaced by `frame-gap` (40px) vertically and `space-6` (32px) sideways. `sel-grid` and `sel-stack` in `layout.css` do this.
- Frames do not nest more than once. Inside a frame, separate content with a `Group` heading or `line` rules, not a second border.
- Content that must touch the frame's sides (a week strip, a highlighted row) takes `sel-bleed`; add `sel-bleed-end` when it also ends the frame.
- An empty frame says so in one sentence in `sel-empty`, with the one action that fills it.
- No fill, no shadow, no rounded corners, no coloured or thicker border.
