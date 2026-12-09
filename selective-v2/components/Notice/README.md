A notice tells the reader one thing that happened or needs them: a 1px border in its meaning colour, a dot, and a sentence that starts with what it is.

```html
<div class="sel-notice sel-notice-bad" role="alert">
  <div><b>4 tasks are late.</b> Plan them from Due on the right.</div>
</div>
```

In React: `<Selective2.Notice tone="error" title="4 tasks are late.">Plan them from Due on the right.</Selective2.Notice>` (`tone`: `success`, `warning`, `error`, `info`; `actions`).

- Tones: the default is good (`accent`), `sel-notice-warn` asks for attention or approval, `sel-notice-bad` is an error or something late (`role="alert"`), `sel-notice-plain` is a neutral note.
- You provide a bold first sentence that states the fact, then at most one sentence that says what to do. Only a notice that asks for a decision has buttons: the two answers, in `sel-notice-actions`, as small buttons (Allow is `good`, Deny is `bad`). Anything else there is a `sel-action` link.
- No fill, no left stripe, no icon other than the dot, no close button unless the notice can be dismissed for good.
- One notice per frame, at the top of its body. A page-level notice goes above the first frame.
