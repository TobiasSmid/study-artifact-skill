A button is for an action that changes something, and it is rare: quiet at rest, filled by what it means on hover and focus.

Use a button only where it adds value: the one thing a page is for (New bot, Send, Save, Open the Vault), a decision (Allow, Deny) or something that cannot be undone lightly (Revoke, Lock, Delete). Everything else is not a button:

- Opening or going somewhere is a link: the frame's title, the row's first line, a `sel-action` link.
- A small or repeated action (Plan, Add note, Details, New shelf) is a `sel-action` link.
- Further actions on a thing sit behind one `more` `IconButton`.
- Aim for at most one button in a page header and none in a list. If a screen shows more than three buttons at once, turn the least important into links.

All three variants look the same at rest: transparent, `ink` label, 1px `line-strong` border. On hover and keyboard focus the border turns `ink` and the fill says what will happen.

```html
<button class="sel-btn sel-btn-good" type="button">New bot</button>
<button class="sel-btn sel-btn-neutral" type="button">Cancel</button>
<button class="sel-btn sel-btn-bad" type="button">Revoke</button>
<button class="sel-btn sel-btn-good sel-btn-sm" type="button">Allow</button>
```

In React: `<Selective2.Button variant="good">New bot</Selective2.Button>` (`variant` defaults to `neutral`; `small`; `disabled`).

- `good` opens something or goes forward (Open, Save, Send, New bot, Allow): fills `fill-good` with `on-fill` text.
- `neutral` commits to nothing and is the rarest, since most of these are links: Cancel beside a Save, Copy beside a code. Washes `hover`.
- `bad` deletes, locks, revokes or denies: fills `fill-bad` with `on-fill` text.
- You provide a short verb phrase in sentence case. Classify every button by what it does; there is no primary or secondary.
- Height is `control-height` (44px). `sel-btn-sm` (36px) is for inside a frame: a form's footer or a notice. Never change a button's height, padding or type.
- Focus is drawn inside the border (a 1px inset `ink` line), never as an outer ring.
- `sel-btngroup` joins buttons that are one choice (Day, Week, Month). A disabled button stays at half strength and does not react.
- A button never sits in a frame border; use `IconButton` there. Never colour a button at rest.
