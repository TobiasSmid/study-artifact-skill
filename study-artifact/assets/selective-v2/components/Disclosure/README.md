A disclosure hides the detail of a section until it is asked for: settings groups, an FAQ, the advanced part of a form. It is a native `details` element, so it works without script and from the keyboard.

```html
<details class="sel-disclosure" open>
  <summary>Notifications <i class="sel-icon sel-i-chevron-down"></i></summary>
  <div class="sel-disc-body">…</div>
</details>
```

In React: `<Selective2.Disclosure title="Notifications" open>…</Selective2.Disclosure>`.

- Each section is a 48px row with its title in `label` type and a `chevron-down` that turns over when open. Sections are separated by `line` rules inside one frame; do not put each in its own frame.
- Use it to shorten a long page, not to hide what the person came for. The first or the most used section starts open.
- Focus is the `hover` wash plus a 1px inset `ink` line on the row.
