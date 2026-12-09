The phone shell below 1024px: a bar, the sidebar as a full screen under it, and dialogs as sheets. It is rules in `layout.css`, not a React component: put `sel-pbar` first inside `sel-shell`, then the `sel-side` nav, then the page.

```html
<div class="sel-shell" data-menu>            <!-- data-menu only while the menu is open -->
  <header class="sel-pbar">
    <svg class="sel-logo" …/>                <!-- the mark, 24px -->
    <h2 class="sel-pbar-title">Home<span class="sel-stop">.</span></h2>
    <div class="sel-pbar-end">
      <button class="sel-iconbtn" type="button" aria-expanded="true" aria-label="Close menu"><i class="sel-icon sel-i-close"></i></button>
    </div>
  </header>
  <nav class="sel-side" aria-label="Main">…</nav>   <!-- the same nav as desktop -->
  <main class="sel-page">…</main>
</div>
```

- The bar is 56px plus the top safe area, sticky, on `paper` with a 1px `line` under it. The menu button is always at the top right and is a 44px `IconButton`: `menu` when shut, `close` when open, with `aria-expanded` and a changing label.
- For a page about one thing, replace the mark and title with an `Avatar` (`sel-avatar-sm`), the name as `sel-pbar-title` and the state as `Data`, and put its one `more` menu in `sel-pbar-end` before the menu button. Mark the page's own header `sel-page-head-bar` so it is hidden on phones.
- While the menu is open the sidebar fills the screen below the bar on `paper-sunken`, the page behind does not scroll, rows are 56px and 17px, sub rows 48px, and the logo is hidden. Shut it on every navigation, and when the current row is pressed again.
- A page's `display` heading is hidden on phones; its actions (`sel-page-actions`) stay. A header with no actions disappears.
- Frames and widgets are as tall as their content: the page scrolls, nothing inside it does. The chat log and a sheet taller than the screen are the only scrollers.
- Dialogs rise from the bottom edge as a sheet, full width with a single top line.
- Below 1024px only. At 1024px and wider `sel-pbar` is hidden and the sidebar sits beside the page, unchanged.
