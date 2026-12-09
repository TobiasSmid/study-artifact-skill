An avatar is a square letter tile: the first letter of a person's, a bot's or any named thing's name on `paper-sunken`. Never a picture, never round.

```html
<span class="sel-avatar" aria-hidden="true">S</span>
```

- You provide one capital letter. The name is always written next to it, so the tile is `aria-hidden`.
- Sizes: `sel-avatar-sm` 32px beside a chat message, the default 44px in a page header, `sel-avatar-lg` 56px in a bot's frame.
- On a `paper-sunken` ground (inside `sel-on-sunken`) the tile turns `paper` so it still shows.
- A site is shown by its own 24px icon, not by a tile.
