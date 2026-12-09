The calendar pieces: a week strip of seven day cells that show what is on as dots, and a month grid for jumping to a day.

```html
<div class="sel-week sel-bleed sel-bleed-end">
  <button class="sel-day sel-day-today" type="button" aria-pressed="true">
    <span class="sel-day-name">Today</span><span class="sel-day-num">26</span>
    <span class="sel-day-dots"><i class="sel-dot sel-dot-lg" style="--dot: var(--data-5)"></i><i class="sel-dot sel-dot-lg sel-dot-ring" style="--dot: var(--data-4)"></i></span>
    <span class="sel-day-count">3 events, 2 tasks</span>
  </button>…
</div>

<div class="sel-month">
  <div class="sel-month-row sel-month-head"><span>M</span>…</div>
  <div class="sel-month-row sel-month-row-current">
    <button class="sel-mday sel-mday-today" type="button" aria-label="26 November">26<i class="sel-dot sel-dot-sm"></i></button>…
  </div>
</div>
```

- Week strip: one `sel-day` per day inside a frame, bled to the frame's edges. A filled dot is an event, a ring is a task, each in its course's or area's data colour. Under the dots the same is said in words, and a day with late work says how many are due with a `bad` dot.
- Today is washed `accent-tint` and named Today; the picked day is filled `paper-sunken` (`aria-pressed="true"`), never boxed in a line.
- Month grid: 48px cells, a 5px dot under a day with something planned (`ink-muted`) or due (`danger`). The row of the week on show is filled `paper-sunken`. Days outside the month are `ink-muted`.
- The month's name is the frame title and the previous and next arrows are plain `IconButton`s in the border. The legend sits under the grid or in the border.
- Below 1024px the week strip scrolls sideways; cells never shrink under 104px.
