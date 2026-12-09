The icon set: 321 line icons on a 24px grid, drawn for this system. A 1.75 line with butt ends and sharp joins. Boxes, arrows, charts and devices are straight, and anything that is round in the real world is round (clocks, magnifiers, bells, locks, shields, faces, clouds, cups, currency signs), drawn with arcs. Draw round things round: a square clock or a hexagonal euro looks forced. Dots are for pupils, knobs and states, the same dots as the logo and the meters.

Three ways to use one, all take the colour of the surrounding text so they follow the theme, hover and disabled states:

```html
<!-- plain HTML or any framework: a CSS mask, nothing to load but bundle.css -->
<i class="sel-icon sel-i-search" aria-hidden="true"></i>
<i class="sel-icon sel-i-trash sel-icon-sm" aria-hidden="true"></i>

<!-- inside an icon button: always an aria-label -->
<button class="sel-iconbtn" type="button" aria-label="Copy"><i class="sel-icon sel-i-copy" aria-hidden="true"></i></button>
```

In React: `<Selective2.Icon name="search" />` (`size` in px, default 20; `label` makes it an image with a name, otherwise it is hidden from screen readers). Without React, `Selective2.iconSvg(name, size)` returns the SVG as a string. For an `<img>` or an email, use `assets/Icons/<name>.svg` (drawn in `ink`). `icons.json` lists every name with its category and search words, so a generator can look an icon up by what it does ("remove", "download", "agent").

- Sizes: `sel-icon-sm` 16px inside a frame border or an icon button, 20px by default beside text and in buttons, `sel-icon-lg` 24px and `sel-icon-xl` 32px for a lone symbol. Never anything else, never stretched.
- Colour is `currentColor`: `ink` by default, `ink-muted` for a quiet one, `accent` only inside a link. An icon never has a colour of its own and never stands for a state: state is a dot and a word.
- A word always beats an icon. Use an icon when it saves room (an icon button in a border, a row's trailing action), when it says the direction or kind of an action next to its word (`plus` before New, `arrow-up-right` after an external link), or to tell the kind of a thing in a list (`file`, `folder`, `image`).
- An icon on its own is a button or a link and has an `aria-label` that says what it does. A decoration has `aria-hidden="true"`.
- Do not mix in icons from another set, emoji or filled shapes. If a needed icon is missing, draw it on the same grid (24px, 1.75 line, butt ends, mitre joins; straight for boxes, arrows, charts and devices, arcs for anything round in the real world, never rounded line ends or rounded corners) and add it to the set.
- `loader` is the one animated icon: add `sel-spin` for a loading state. It steps, and stops with reduced motion.
