Tabs switch the view of one frame and live in that frame's top border, where the title would be.

```html
<div class="sel-frame-title">
  <div class="sel-tabs" role="tablist" aria-label="Due">
    <button type="button" role="tab" aria-selected="true">Late <span class="sel-num">4</span></button>
    <button type="button" role="tab" aria-selected="false">Upcoming <span class="sel-num">3</span></button>
  </div>
</div>
```

In React: `<Selective2.Tabs items={[{label:'Late',count:4},{label:'Upcoming',count:3}]} value="Late" onChange={…} />`, passed to `Frame` as `tabs`.

- You provide two to four tabs, each one or two words in sentence case, and optionally a count.
- Every tab leads with a dot: a ring when off, filled `accent` when selected. The selected label is `ink`, the others `ink-muted`. No underline, no pill, no box.
- A frame with tabs has no separate title: the selected tab is the title. When the frame needs a name the tabs do not give, put it in the page or a `Group` heading above.
- Tabs never sit inside a frame body or loose on the page. A page-level view switch (Day, Week, Month) is a `sel-btngroup`.
- The arrow keys move between tabs; set `aria-selected` and give the frame body `role="tabpanel"`.
