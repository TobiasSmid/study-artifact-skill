Selective V2 is a design language for building apps and pages of any kind: dashboards, tools, editors, stores, content sites, sign-in pages. It is quiet and paper-toned, with one emerald, square corners and one idea of its own: the border of a box does the work. A frame's title, tabs and live numbers sit in its top border, so the inside of every box is content only. State is a dot and a word.

It is made so that a whole app can be built from it in one go. This file is the rules; "Building an app" below is the recipe; `components/<Name>/README.md` has the exact markup for each part; `icons.json` lists the icons. Everything an app needs is a token, a class or a component here, so an app never writes a colour, a size or a shape of its own.

It replaces the first Selective system. The colours and the three task-list meanings carry over; crop-mark frames, the serif, uppercase labels and chips do not.

## Using it

Load `tokens.css`, then `components/bundle.css`, then `layout.css`, put `class="sel"` on the body and `data-theme="light"` or `"dark"` on `<html>`. Fonts are in `fonts/`. With React 18, load `components/bundle.js` for `Selective2.*`; most parts are plain classes and need no script. Mobile first: 640px (`bp-md`) and 1024px (`bp-lg`) are the two breakpoints.

## Principles

- The border carries the chrome. Titles, tabs, counts, state and field labels sit in the top border of their box. Never repeat them inside.
- One container. Everything that groups content is a `Frame`. There are no cards, tiles, panels, wells or accordions of boxes beside it, and no frame has a fill or a shadow.
- State is a dot and a word. Online, late, waiting, idle, nearly full: a small round dot in a meaning colour next to plain words. No chips, badges, pills, status icons or coloured words on their own.
- Dots are the only round shape. They show state, category, progress and habits, and they come from the logo. Everything with an edge is square. Icons are the one place curves are allowed: a thing that is round in the real world is drawn round (see `Icon`).
- Few buttons. A button is for an action that changes something and is worth a box. Opening, navigating and small repeated actions are links. A screen full of buttons is a screen with no hierarchy.
- Quiet at rest. Controls are transparent with a `line-strong` border until the pointer or the keyboard reaches them; colour appears on hover and focus and says what the control will do.
- Say less. Copy is plain, second person, sentence case, no exclamation marks, no emoji.
- One thing at a time where it matters. A page that asks for a decision, a secret or a sign-in stands alone with the logo.

## Rules

### Colour

Put the page on `paper`, flat. Text is `ink`; secondary text, labels, times and counts are `ink-muted`. Frames, buttons and fields are drawn with a 1px `line-strong` border; rules inside a frame are `line`. The sidebar is the one toned surface: `paper-sunken`, which also backs message bubbles from the owner, letter tiles and code. `paper-raised` is only for things that float over the page (a menu, a dialog, a toast).

`accent` (emerald) is the only brand colour. Use it for links, the selected dot, filled meter dots, checked boxes and the two emerald dots of the logo. `accent-tint` washes the current thing: the current sidebar row, today, the item happening now. Never use emerald as decoration or as a large fill at rest.

Meaning colours are the same in every app: good is `accent`, bad is `danger`, needs attention is `warning`, off or idle is `ink-muted`. They colour a dot, a notice border or a short line of text, always with the words that say it. Buttons fill `fill-good` or `fill-bad` with `on-fill` text on hover and focus only.

Category colours (a project, an area, a tag, a series on a chart) are the data palette `data-1` to `data-12`, taken in order from the start, skipping the entries `colors.json` gives a meaning (`data-9` to `data-12` are the four task lists of the original product). They colour a dot, a line or a bar, never a fill behind text. A new colour is added only at the end of the registry, with a light and a dark value, at least 3:1 on `paper`. Apps never define their own colours and never write a hex value.

Two themes ship: light (the default) and dark. Every token has a value in both, so components need no dark rules. Follow the system setting unless the app lets people choose, and keep the choice in one place.

### Frames

Read `components/Frame/README.md` before building any screen. In short:

- A frame is a 1px `line-strong` box on `paper`. Left of its top border: one title in `label` type, or one set of `Tabs` with counts. Right of its top border: up to three facts as `Data` or a `Meter`, one `sel-action` link, or plain arrow `IconButton`s. When title and data do not fit side by side, the data wraps to its own line; it never overlaps.
- The body is content: `Rows`, a `Table`, `Facts`, `Stat`s, a form, text, a chart. Parts of a body are split by a `Group` heading or a `line` rule, not by another box.
- A frame that opens something makes its title the link. Most frames have no footer; only a form or a decision gets one, for the buttons that commit it. Further actions sit behind one `more` icon button (a `Menu`) at the end of the border.
- Nothing bordered sits in a border: no boxed buttons, no button groups, no inputs. Arrows in a border have no box and sit centred on the line.
- Fields follow the same idea: the label sits in the field's top border, and an error adds a `danger` dot after the label.
- Frames are `frame-gap` (40px) apart vertically and `space-6` (32px) sideways. Do not nest frames more than once.

### Dots and data

- A state is `Data`: a `Dot` and its word ("Online", "2 waiting", "4 late", "Idle" with a ring). The dot has the colour, the word stays `ink`.
- Progress and capacity are a `Meter`: a row of dots, filled for what is used or done, with the figure beside it when it matters. A number that is the point of a frame is a `Stat`.
- A filled dot means there or on; a ring means not yet or off. A filled dot is an event, a ring is a task.
- Repeated daily checks are round (`sel-habit`, the `Tracker`); tasks and files are square checks. This is the only place a control is round.
- Numbers read as data (times, counts, percentages, ids, handles, codes) are set in Geist Mono: `sel-num`.
- A page title ends in the round emerald stop (`sel-stop`). It is the one decoration; do not add a second.
- Charts follow the same language: 1px `line` gridlines, `ink-muted` axis text at 14px, a series as a line or bars in `data-1`, `data-2`... with dots at the points that matter, no gradients, no shadows, no 3D, no pie charts. Label the series directly; use a legend of dots and words only when that is impossible.

### Links and buttons

Use few buttons. Before adding one, check that it is not one of these:

- Opening or going somewhere: make the frame's title, the row's first line or a plain word the link.
- A small or repeated action (Plan, Add note, Details, Reply, New group): a quiet `sel-action` link.
- One of several further actions on a thing: put them behind one `more` icon button, which opens a `Menu`.

What is left earns a button: the one thing a screen is for (New project, Send, Save, Buy), a decision (Allow, Deny), and what is hard to undo (Revoke, Lock, Delete). Keep to one button in a page header, none in a list of rows, and no more than about three in view at once.

Three variants by what the button does, identical at rest (transparent, `ink` label, `line-strong` border): `good` opens or goes forward and fills emerald on hover and focus, `neutral` commits to nothing and washes `hover`, `bad` deletes, locks, revokes or denies and fills red. On hover and focus the border turns `ink`. Classify every button by its action; there is no primary or secondary, and nothing is coloured at rest. Buttons are 44px tall (`control-height`), 36px (`sel-btn-sm`) inside a frame. An action with no room for a word is an `IconButton` with an `aria-label`.

### Icons

The set is in `icons.json` and `assets/Icons/`: 321 line icons on a 24px grid, butt ends and sharp joins, straight for boxes, arrows and charts and round for anything round in the real world. Use them as `<i class="sel-icon sel-i-NAME">`, `<Selective2.Icon name="NAME" />` or the SVG files. Read `components/Icon/README.md` for sizes and where they belong.

- A word beats an icon. Use an icon when it saves room (an icon button in a border, a trailing action), when it shows the direction or kind of an action next to its word (`plus` before New, `arrow-up-right` after an external link), or when it tells the kind of a thing in a list (`file`, `folder`, `image`).
- An icon alone is a button or a link with an `aria-label`. State is never an icon: use a dot and a word. No emoji, no filled or two-tone icons, no illustrations.
- Look an icon up by what it does, with the `tags` in `icons.json` ("remove", "download", "agent"). If none fits, draw one on the same grid and add it; do not borrow from another set.

### Type

One family for everything: Instrument Sans, 400 and 700, shipped in `fonts/`. Geist Mono 400 is for data and codes only. There is no display serif and no italic.

- `display` (40/48, 700) is the page title, one per page. `title` (28/36, 700) names the one thing a page is about when that is not the page title. `heading` (20/28, 700) is for headings inside long content.
- `body` (16/24) is the default. `body-small` (14/20) is for helper lines, data and second lines. `label` (14/20, 700) is for frame titles, field labels, buttons, tabs and group headings.
- `data` (14/20 mono) and `code` (16/24 mono) as described above; a `Stat` value is mono at 28/36.
- No page title has a line of text under it.
- Labels are sentence case. Never uppercase, never letter-spaced, never smaller than 14px. Weight, size and `ink-muted` do the work.
- Keep reading text within `measure` (65ch).

### Space, shape, lines

Use the spacing scale (`space-1` to `space-8`). A frame pads `space-6` on top and `space-5` on the sides and bottom; rows are at least 48px tall; a page pads `space-7` on desktop. Corners are square (`radius-0`); `radius-dot` is for dots alone. Lines are 1px: `line-strong` for the border of a frame or control, `line` for rules inside. No shadows, no gradients, no textures, no fills on boxes, no thick or coloured accent edges. The only transparency is the scrim behind a dialog.

### Hover, focus and selected

Three states, three different looks, so none is mistaken for another.

- **Hover** is a wash: `hover` on `paper`, `nav-hover` in the sidebar, and `ink` for a border or a label. It says "this does something".
- **Focus** is hover plus one thin line, never a new shape. A bordered control (button, field, check) turns its border `ink` and adds a 1px inset `ink` line. A control with no border (a tab, an icon button, a menu item, a sidebar row, a day cell) takes its own hover wash and the same 1px inset `ink` line. The line is always 1px, the weight of every other line in the system; a 2px ring reads as a different component stuck on top. Good and bad buttons also fill on keyboard focus. Links turn `accent-hover` with a 2px underline. Focus never uses the browser outline and is never drawn outside the control.
- **Selected** is a fill, never an outline: `paper-sunken` for a picked day, a current row or a chosen cell; `accent-tint` for the current sidebar row and for today (a selected today is `accent` at 22% over `paper`). A tab is selected by its filled dot. Do not box a selected thing in an `ink` line, because that is what focus looks like.

Focus is for the keyboard. Move focus in code (back to a button after a dialog closes, to the control that was active before the page re-rendered) only when the last input was a key press; after a pointer click leave it alone, or the thing just clicked ends up wearing a focus line. In a framework, track `pointerdown` against `keydown` and gate the focus calls on it.

Motion is limited to 160ms colour and border transitions, eased with `cubic-bezier(.22,1,.36,1)`, a chevron turning over, and movement that follows the hand. The loading dots (`loader` with `sel-spin`) step. No bounce, no fade-in on load, no stagger, no skeleton shimmer. With `prefers-reduced-motion` nothing moves.

### Scrollbars

- A scrollbar is a thin square line, 3px wide, in `line-strong`, on a transparent track. No arrows, no rounded thumb, no box.
- It is hidden until you use the area: it shows while the area scrolls and while the pointer is over it, and fades a second after. Hovering the line itself turns it `ink-muted`, dragging it `ink`.
- `bundle.css` styles every scroller inside `.sel` and the page itself. Load `components/scrollbars.js` once per page for the show-on-use behaviour; without it the line stays hidden. Browsers without custom scrollbars (Firefox) get the thin native one in the same colours.
- Never style a scrollbar per component, and never hide scrolling itself: an area that scrolls must still scroll.

### Voice and copy

- Write to the person as "you". Name things by what they are called in the app; do not invent a mascot or a persona.
- State facts with numbers: "4 tasks are late.", "6 min left", "2,126 of 2,200 characters used".
- Buttons are verbs with their object when it helps: Open chat, Add file, Allow, Deny, Delete notes. Never OK, Submit or Click here.
- An error says what went wrong and what happens next ("Could not reach the server. Your message is kept."). An empty frame says what is missing and offers the one action that fills it. A confirmation names what will happen and its numbers, not "Are you sure?".
- Text the person wrote keeps their casing and words. Do not tidy it.

### States, accessibility, responsive

- Every frame is designed in four states: loading (the frame, its border and title shown at once, with a `loader` icon and "Loading…" in the body, no placeholder blocks), empty (`sel-empty`), error (a `Notice` or a `bad` line in the body) and full. Never show a spinner over a whole page.
- A problem that blocks work is a `Notice` on the page and stays until fixed. The result of a small action is a `Toast` that leaves by itself. A decision that blocks work is a `Dialog`.
- Everything works from the keyboard in reading order, with a visible focus. Contrast is at least 4.5:1 for text and 3:1 for lines and dots (the tokens already meet it). Every icon button has a label; every dot has its word next to it; a `Meter` has an `aria-label` with the figures.
- Below 1024px the page is one column and the sidebar becomes the phone menu (see Phone below); below 640px grids are one column and tables drop their secondary columns. Controls stay 44px; type never shrinks.

## Phone

Below 1024px the same language is rearranged for a thumb, not scaled down. Nothing new is invented: the bar, the menu and the sheet are made from the parts above. Use `layout.css` (it holds the rules); the `PhoneShell` component shows all of it.

- **The bar.** A `sel-pbar` is fixed to the top of every page: 56px tall, `paper`, a 1px `line` under it. On the left the mark (24px) and the page title in 22px bold with its emerald stop (`sel-pbar-title` and `sel-stop`); on the right the menu button (`sel-pbar-end`, a 44px `IconButton` with the `menu` icon). The page's own `display` heading is hidden below 1024px because the bar already says it; a page action such as New or Edit layout stays in the page, top right.
- **A page about one thing** (a bot's chat, an event, a file) puts its letter tile, name and state `Data` in the bar instead of the mark and title, with its one `more` menu between them and the menu button. Its own header is hidden (`sel-page-head-bar`), so the log or the content gets the room.
- **The menu is the sidebar as a screen.** The menu button opens the whole sidebar below the bar (`.sel-shell[data-menu]`): the bar stays, the button turns into a close (`close` icon), the page is locked behind it. Rows are 56px (sub rows 48px, their close 44px), 17px type, the current page `accent-tint` with its emerald dot, the same order as the desktop sidebar, the settings row at the bottom. The logo is not repeated. Choosing a row, choosing the current row again or pressing the close button shuts it. A bot's chat is a sub row under Bots, as on desktop, never a destination of its own.
- **One path, no second menu.** There is no bottom bar, no tab bar and no drawer from the edge. Everything reachable on desktop is reachable from the bar's menu; nothing is only a gesture.
- **Pages.** Padding is 16px at the sides and the page ends with the safe area. Frames are full width and keep their borders and titles; grids are one column. A frame that scrolled sideways on desktop (week strip, wide table) keeps doing so. A `Table` drops its secondary columns below 640px and shows the state under the name instead; its cells still never wrap. Widgets are one column wide.
- **Nothing scrolls inside the page.** The phone is one frame wide, so a frame grows to fit its content and the page scrolls, never the frame, a widget, a list or a panel. A widget has no fixed height on a phone (its size on desktop is ignored) and a long list is cut by a "Show all" link, not by a scroller. Two scrollers are allowed: the log of a chat, because its composer must stay in view, and a sheet that is taller than the screen. A wide strip or table may scroll sideways only when it cannot drop columns.
- **Chat.** The frame fills the height below the bar (`100dvh`), the log scrolls inside it, the composer is its foot and stays above the keyboard. The input is 16px so the phone does not zoom, and opening a chat never focuses it by itself.
- **Dialogs are sheets.** Below 1024px a `Dialog` rises from the bottom edge at full width (`sel-dialog` loses its side borders and keeps one top line), at most 86% of the height, with its buttons in the foot as before. Use it for the same decisions as on desktop and for nothing more; a long form is a page.
- **Touch.** Anything pressed is at least 44px tall: buttons, rows, nav rows, icon buttons in the bar. A quiet `sel-action` link keeps its text size but a 32px line box. There is nothing that works only on hover; every hover wash is also the pressed state.
- **Webapp.** For an installed app set `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`, `<meta name="theme-color">` to `paper` (and `paper` in dark with a `media` attribute), `apple-mobile-web-app-capable` and a manifest with `display: standalone`. The bar and the page already add `env(safe-area-inset-*)`. Keep light and dark in step with the system through `prefers-color-scheme`.
- **Never.** No hamburger inside the page, no floating action button, no bottom navigation, no swipe-only actions, no scaled-down desktop sidebar, no second bar under the first.

## Building an app

When asked to build an app, a tool or a page in this system, work in this order. Do not skip to markup.

1. Find the things and the verbs. List what the app is about (projects, orders, files, people, tickets) and what a person does to them (add, find, review, approve, pay). Things become frames, rows, a sidebar entry and a page each; the one most important verb becomes the one button on the page where it belongs.
2. Choose the shell. One to about seven top-level destinations: `sel-shell` with the `Nav` sidebar (the logo on top, a dot-led row per destination, the current one marked, settings at the bottom). A single-purpose tool, a public page or one screen needs no sidebar: use `sel-page` alone, or `sel-solo` for a sign-in, a secret or a confirmation. Name the app with the logo only if it has a name from the person; otherwise the page title is enough.
3. Pick an archetype for each page (below) and fill it with frames. Choose the frame for each piece of content from the component finder; if a part has no component, compose it from frames, rows, data and text. Do not invent new containers, colours, corner shapes or chips.
4. Put the chrome in the borders. Every frame gets a title or tabs on the left; counts, state, a meter or one `sel-action` link on the right; a `more` menu last. Check that nothing is repeated inside.
5. Decide the buttons last. Start with none; add the one thing the page is for, the decisions and the hard-to-undo actions; turn the rest into links or a menu.
6. Add the states: loading, empty, error and full for every frame, plus a toast for each small action and a dialog for each destructive one.
7. Check it against the list at the end of this section, in light and dark, at 1280px and at 390px (bar, open menu and one chat or detail page).

### Page archetypes

A page title stands alone: the `display` heading and its full stop, with the one button beside it. No subtitle, summary line or "4 tasks are late, 5 events today" under it. The numbers it would have said belong in a frame (a `Stat`, or `Data` in a border) and anything that needs attention is a `Notice`. A line of grey text under a title reads as filler and repeats what the page already shows.

Almost every screen is one of these. They say what goes where, not what the content is, so they apply to any subject.

- **Overview** (a home or dashboard): the `display` page title alone, with no line of text under it; at most one button. Then a `Stat` frame for the numbers that matter, then a `sel-grid-main` of two to four frames: what needs attention first (`Rows` with `Data`), what is coming, what changed. Each frame's title links to the full list. No decorative hero, no welcome card.
- **Collection** (a list of the app's things): a full-width search `Field`, optional `Tabs` or a `Select` to filter, then the items as `Rows` in one frame, a `Table` when people compare columns, or a `sel-grid-3` of frames when each item has content of its own (a name in the border as the link, a `Data` state, a `more` menu, an `Avatar` or a few lines, a `Meter`). Group by a `Group` heading with its count. One button in the page header for adding an item; "New group" and the like are `sel-action` links. A frame per item is for a handful of items; a long list is rows.
- **Detail** (one thing): `sel-page-head-thing`: a back link, the `Avatar`, the name in `title` with its state `Data`, quiet links and one `more` icon button. Below it a `sel-grid-main`: the main frame (tabs in the border for its views: Overview, Activity, Files) beside `Facts`, `Stat`s and related `Rows`. Editing is in place or in a `Dialog`, not on a separate page, unless it is long.
- **Stream** (a conversation, a feed, a log, a timeline): the thing header, then one frame that fills the page: its title and live data are in the border, its body is the scrolling log and its foot is the composer (`sel-chat-foot`), never a second frame. The log gets the room; side context (files, memory, settings, switching) goes in one "…" menu in the header, and opening a bot opens its chat directly. Only the log scrolls. A bot's chat is not a main navigation item: the sidebar has Bots with the open bots listed under it, and each opens its own chat. A message or entry has no box: author, time (`sel-num`), then the text. Things the system did are one quiet line each with a ring dot and a Details link. Something that needs approval is a `Notice` in the log with Allow and Deny. Send is the only button.
- **Schedule** (a calendar, an agenda, a roadmap): a strip or grid frame for the span (a week of day cells, a month, a timeline of dots), the selected span's items as `Rows` with times in mono, a month frame for jumping, and a due or late frame with tabs. Previous, next and Today are plain arrows and a link in the border, not a button group.
- **Form** (create, edit, settings, checkout): one column of `Field`s in a frame, at most 560px wide, titled by what is being made; related groups are `Group` headings or `Disclosure`s inside the same frame. Labels sit in the borders, help is `sel-help` under the field, an error is a `danger` dot on the label and a sentence in `danger` under the field. The frame's footer has the commit button (`good`) and Cancel (a `neutral` button or a link); a destructive option is a `bad` button on its own at the end. Wizards are one frame per step with a `Meter` of steps in the border.
- **Table** (comparing many records): a `Table` in a frame with its count and filters in the border, sortable heads as links with a `chevrons-up-down` icon, selection with square `Check`s, row actions in one `more` menu, paging as arrow icon buttons in the border with the range in `Data` ("21 to 40 of 312"). Never a button per row.
- **Single task** (sign-in, a secret, a confirmation, an invitation): `sel-solo`, with the logo top left and one 560px column: a `display` heading, one frame (a `SecureLink`, a form of one or two fields) and its buttons. No sidebar, no navigation, nothing to explore.
- **Content** (an article, documentation, a landing page): the page at `measure` width in body type with `heading`s, `Facts` or `Rows` where the content is structured, frames for a callout (`Notice`) or a code sample, the `sel-stop` after the title. A landing page is the same language: one `display` line, one sentence, one `good` button, then frames that show the product. No hero image, no gradient, no testimonials grid.

### Component finder

| The app needs | Use |
| --- | --- |
| A container for anything | `Frame` (title or tabs and data in the border) |
| A list of things | `Rows`; with columns to compare, `Table`; with headings, `Group` |
| Name and value pairs | `Facts` |
| A number at a glance | `Stat` in a `Stats` row |
| Progress, capacity, time left | `Meter` and a figure in `sel-num` |
| A state | `Data` with a `Dot` |
| A category | a `Dot` in a data colour (`--dot: var(--data-3)`) |
| A person, bot or named thing | `Avatar` (square letter tile) |
| Navigation | `Nav` sidebar; on a phone `PhoneShell` (bar and menu screen); `Tabs` in a border for views of one thing; links for the rest |
| A text, number or date input | `Field` (label in the border); `Select` for a choice from a list |
| Yes or no, one of a few, a setting | `Check`, `sel-radio`, `sel-switch` |
| Repeated daily check | `Tracker` / `sel-habit` |
| One action that matters | `Button` (`good`, `neutral` or `bad`) |
| Everything else the person can do | a `sel-action` link or one `more` `Menu` |
| An action with no room for a word | `IconButton` with an icon and a label |
| A warning, an error, a note on the page | `Notice` |
| Feedback for a small action | `Toast` |
| A decision that blocks the work | `Dialog` |
| Detail that can wait | `Disclosure` |
| A conversation or log | `Chat` |
| Days, weeks, months | `Calendar` |
| A secret or a one-time link | `SecureLink` on a single-task page |
| An icon | `Icon` (321 names in `icons.json`) |

If a request needs a part that is not here (a chart, a map, a rich text editor, a code editor), build it from these rules: bordered frame, 1px lines, `ink` and data colours, Instrument Sans and Geist Mono, square corners, dots for state and points, no shadows. Put its chrome in the frame border.

### Skeleton

```html
<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Projects</title>
  <link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="components/bundle.css"><link rel="stylesheet" href="layout.css">
</head>
<body class="sel">
<div class="sel-shell">
  <nav class="sel-side" aria-label="Main">
    <a class="sel-side-logo" href="/" aria-label="Home">…logo svg…</a>
    <a class="sel-nav" href="/" aria-current="page"><i class="sel-dot"></i>Projects</a>
    <a class="sel-nav" href="/people"><i class="sel-dot"></i>People</a>
    <div class="sel-side-fill"></div>
    <a class="sel-nav" href="/settings"><i class="sel-dot"></i>Settings</a>
  </nav>
  <main class="sel-page">
    <header class="sel-page-head">
      <div><h1 class="sel-display">Projects<span class="sel-stop">.</span></h1></div>
      <div class="sel-page-actions"><button class="sel-btn sel-btn-good" type="button">New project<i class="sel-icon sel-i-plus"></i></button></div>
    </header>
    <div class="sel-field sel-field-wide"><label for="q">Search</label><input id="q" class="sel-input" type="search"></div>
    <section class="sel-frame">
      <header class="sel-frame-top">
        <div class="sel-frame-title"><h2>Your projects</h2></div>
        <div class="sel-frame-data"><span class="sel-data"><i class="sel-dot sel-dot-warn"></i>2 need review</span></div>
      </header>
      <div class="sel-frame-body"><ul class="sel-rows">…</ul></div>
    </section>
  </main>
</div>
</body>
</html>
```

### Check before you finish

- Scrollbars are the thin hidden-until-used line (`scrollbars.js` is loaded).
- Chat is reached from Bots, never as its own main navigation item.
- On a phone nothing scrolls inside a frame or widget (only a chat's log and a tall sheet do), the bar has the title (or the thing's tile, name and state) and the menu button at the top right; the menu opens the sidebar as a full screen under the bar; nothing is 44px short, and a dialog is a sheet.
- Every frame has its title or tabs in the border and nothing that repeats it inside. No card, tile, chip, badge, pill, shadow, gradient or rounded corner anywhere; the only round things are dots.
- Every state is a dot and words. Every colour is a token. Every icon is from the set, sized 16, 20 or 24, and every icon-only control has a label.
- No page has more than one button in its header or more than about three in view; there is no button in a list of rows; destructive actions are `bad` and confirmed in a `Dialog` that names what is deleted. A dialog is a raised sheet that holds a `Frame`, so its title sits inside the sheet and never sticks out of its edge.
- Labels are sentence case, 14px or larger, never uppercase; numbers are mono; text is within 65ch.
- It works in light and dark, at 1280px and 390px, and from the keyboard, with a focus that is the hover wash plus a 1px line, shown only for the keyboard, and a selected state that is a fill and not a box.
- Empty, loading and error states exist for every frame, and the copy is plain, second person and specific.

## Logo

The logo is a three by three dot grid with the middle dot in emerald, beside "Selective" in Instrument Sans Bold with an emerald dot on the i. Inline it (`Logo`) so it follows the theme; the files in `assets/Logo/` are for favicons and other places that need a file. Use it at 24px tall in the sidebar, on `paper` or `paper-sunken` only. Never recolour or restyle it. An app built with the system uses this logo as its signature only when it belongs to the Selective product; any other app is named in `display` type with the `sel-stop`, and may use the dot grid mark at 16px as its favicon.

## Moving from the first system

| First system | V2 |
| --- | --- |
| Crop-mark frames, `.sel-panel`, `.sel-tile` | `Frame` with a plain 1px border |
| Title inside the box | Title in the top border |
| `Flag`, `Mark`, chips, badges | `Data` and `Dot` |
| Meter as a bar | `Meter` as dots |
| Tabs as a row inside the box | `Tabs` in the frame border |
| Uppercase 12px labels above fields | Sentence-case 14px labels in the field border |
| Instrument Serif for display and title | Instrument Sans 700 |
| Buttons on `paper-raised`, one for most actions | Transparent buttons, same three meanings, used rarely; links and a menu for the rest |
| Focus as thicker crop marks | Focus as an inset `ink` line |
| Five icons | 321 icons on one grid |
| Light theme only | Light and dark |
| Crop-mark logo with a serif name and a full stop | Dot-grid logo with the dot on the i |
