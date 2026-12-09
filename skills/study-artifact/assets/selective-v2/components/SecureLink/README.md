A secure link shows a one-time link or code in a frame, with how long it still works in the border and one Copy button.

```html
<section class="sel-frame">
  <header class="sel-frame-top">
    <div class="sel-frame-title"><h3>One-time link</h3></div>
    <div class="sel-frame-data">
      <span class="sel-meter" style="--n:10;--k:6" role="img" aria-label="6 of 10 minutes left"><i></i></span>
      <span class="sel-data"><span class="sel-num">6 min left</span></span>
    </div>
  </header>
  <div class="sel-frame-body"><div class="sel-secure">
    <div class="sel-code">https://…/l/7Hq2-xK9p-4mVd</div>
    <button class="sel-btn sel-btn-neutral" type="button">Copy</button>
  </div></div>
</section>
```

In React: `<Selective2.SecureLink value="https://…" minutesLeft={6} totalMinutes={10} />`, or `expired`.

- You provide the link or code and the time left. The value is `code` type (Geist Mono) on one line, cut with an ellipsis; Copy copies all of it and then reads Copied.
- The border counts down: one dot per minute and the minutes in words. When it runs out the data reads Expired with a `bad` dot, Copy is disabled and one sentence says how to get a new link.
- On a single-task page (`sel-solo`) this is the only frame: a `display` heading, the `good` button that uses the link and the `bad` Revoke under it.
