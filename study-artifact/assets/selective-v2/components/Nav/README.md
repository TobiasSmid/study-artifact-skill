The sidebar: the logo on top, one row per screen, the current one washed in `accent-tint` with an emerald dot, on a `paper-sunken` ground.

```html
<nav class="sel-side" aria-label="Main">
  <a class="sel-side-logo" href="/">…logo svg…</a>
  <a class="sel-nav" href="/home"><i class="sel-dot"></i>Home</a>
  <a class="sel-nav" href="/bots"><i class="sel-dot"></i>Bots <span class="sel-data"><i class="sel-dot sel-dot-warn"></i><span class="sel-num">2</span></span></a>
  <div class="sel-navrow">
    <a class="sel-nav sel-nav-sub" href="/bots/selective"><i class="sel-dot"></i>Selective</a>
    <button class="sel-nav-close" type="button" aria-label="Close Selective">×</button>
  </div>
  <a class="sel-nav" href="/agenda" aria-current="page"><i class="sel-dot"></i>Agenda</a>
  <div class="sel-side-fill"></div>
  <a class="sel-nav" href="/settings"><i class="sel-dot"></i>Settings</a>
  <button class="sel-btn sel-btn-bad" type="button">Lock</button>
</nav>
```

- You provide the rows. Every row starts with an empty `sel-dot`; `aria-current="page"` fills it and washes the row. Exactly one row is current.
- Things the person has opened (a record, a conversation, a file) are sub rows under their parent, each with a `sel-nav-close`. When a sub row is current its parent is not. A bot's chat is one of these: Bots with the open bots under it, and no separate Chat row. The row names in the example are placeholders: write the app's own screens.
- A row may end in one `Data` (a count of what is waiting). No icons, no group headings in capitals, no badges.
- Settings and Lock sit at the bottom after `sel-side-fill`. Lock is a `bad` button.
- The sidebar is `sidebar-width` wide from 1024px; `layout.css` `sel-shell` places it beside the page. Below 1024px it becomes the phone menu: the `PhoneShell` bar opens it as a full screen with 56px rows.
- The ground is always `paper-sunken`: this is the one toned surface of the system. Do not put frames in it.
