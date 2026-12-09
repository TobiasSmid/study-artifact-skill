---
name: study-artifact
description: Turn a lecture, handout, slide deck or whole topic into one interactive study page (artifact) in the Selective V2 design system that covers every slide, with simulators, predict-first exercises, MCQs, exam-style questions with hints, flashcards and a final quiz. Use when the user asks to study, revise or learn a lecture, handout, chapter or topic interactively.
---

# Study artifact

Build one published web page per lecture (or per topic) that a student works through from top to bottom and that replaces re-reading the slides. It is built in **Selective V2**, the user's own design system, which ships complete inside this skill at `assets/selective-v2/` (rules, tokens, CSS, component READMEs and previews, icons, fonts). The worked example is `references/example-turing-machines.html` (Automata, Lecture 9). Open it before your first build: it sets the quality bar and shows every component and widget in use.

## What the learner wants (non-negotiable)

- **Fully encompassing.** Every fact, definition, example, claim and learning goal from the source appears somewhere on the page. Keep a coverage map (slide → section) and check it at the end. Content the slides mark as "not part of the material" is still mentioned once, labelled as such.
- **The learner does the work.** Mix the teaching mode by concept:
  - **Try first** for mechanics and procedures (tracing, computing, constructing, applying a rule): open with a predict gate, then explain, then check.
  - **Read first** for definitions, theorems, history and comparisons: explain, then check.
  - **Hands-on** for anything that can be simulated: a working widget the learner drives.
  Hints are revealed one at a time and answers only on request. Never auto-reveal.
- **The original slides are there too.** Every section has a "Show original slides" link that opens a frame with the real slide images. Every concept is also rebuilt as an interactive visual where it has a mechanism.
- **Exercises in four kinds:** checks (MCQs) after each idea, hands-on simulations, exam-style open questions (attempt box, 3 graded hints, model answer, self-grade), flashcards, and a final mixed quiz.

## Workflow

1. **Find the source.** Attached files first, then connected apps (Google Drive: search the course code or "handout"/"lecture" + number), then the user's computer through the device bridge. If several files match, take the most specific one (handout N for lecture N), and say which you used.
2. **Extract and look.** Run `python3 scripts/render_slides.py SOURCE OUTDIR --skip <pages>`. Read `text.txt`, then **look at every page** (the contact sheets `sheet-*.png`, and the full renders of any page with a diagram, formula or table). Text extraction drops symbols such as □, arrows and subscripts, and never contains diagrams. Zoom into diagrams (crop the PNG) before transcribing transitions, labels or numbers.
   - In `--skip`, put the title page and any slide showing a **photograph of a real person**. Those images aren't embedded; rebuild their content as text and give the section a `data-note`.
3. **Plan.** Make 8–16 sections, one per concept, in lecture order, ending with Exam practice, Flashcards and Final quiz. For each section, write down: the slides it covers (`data-pages`, PDF page numbers), its mode, its widget (if any), and its 1–3 checks. If the printed slide numbers differ from the PDF pages, set `window.SLIDE_NO`.
4. **Build from `assets/template.html`.** Copy it to `site/index.html` and the slide WebPs to `site/slides/`. Keep the CORE JS block and the template's `<style>` block unchanged. Add the sections, the `window.STUDY` data, topic CSS (from tokens only) and the topic script. Then run `python3 scripts/prepare_site.py site`, which writes `site/ds/` (tokens, bundle trimmed to the icons the page uses, layout, scrollbars). Run it again whenever you add an icon.
5. **Verify the content like an examiner.** This is what makes the page trustworthy:
   - Any algorithm, machine, formula or worked example on the page gets implemented in code (one engine that also drives the widgets). Replay the slides' own traces and examples and compare them step for step.
   - Brute-force or property-test it against its intended specification: all inputs up to some size, random cases, edge cases (empty input, 0, leading zeros).
   - Check every MCQ answer and every model answer the same way where it is checkable.
   - **Lecture slides can be wrong.** If the slide's own material fails a check, don't silently fix it. Add a "Bug hunt" gate: the learner runs the failing input themselves, and the reveal explains the cause and a verified fix. Offer the corrected version in the widget, and suggest checking with the lecturer. Tell the user about it in your final message. (The worked example found two such bugs: a missing transition in the monus machine, and an aⁱbⁱcⁱ machine that accepts abcabc.)
6. **Check the page.** Run `python3 scripts/check_page.py site shots`. Fix console errors, any warning about answers being visible before a click, and sideways scroll at 390px. Look at the screenshots **once** (desktop, phone, dark), fix what's broken, and move on.
7. **Publish** with the artifact server's `publish_files`: `index.html`, everything in `ds/`, and every `slides/pNN.webp` the page references, with a title like "<Topic> Study" and icon `book`. Before publishing, look at every image you send (the contact sheets suffice). To restyle an existing study page, republish with `mode: "patch"`.
8. **Report:** a one-line summary of the page, any errors you found in the source material, and one natural next step (e.g. "want the next handout too?"). The publish card carries the link.

## Selective V2 in a study page

Read `assets/selective-v2/README.md` once (the rules), then `components/<Name>/README.md` for any part you use beyond those below. The short version, as it applies here:

- **The border carries the chrome.** Every block is a `sel-frame` whose title sits in its top border on the left, with state, counts or a `Meter` in the border on the right (`sel-frame-data`), plus at most icon buttons there. The body is content only. Nothing repeats the title inside. No cards, tiles, chips, badges, pills, shadows, gradients or rounded corners; dots are the only round shapes.
- **State is a dot and a word**: `<span class="sel-data"><i class="sel-dot sel-dot-good"></i>Accepted</span>`. Use good/bad/warn/muted ring. Categories (the section modes) use data colours: Try first `--data-1`, Read first `--data-4`, Hands-on / Your turn / Review / Test `--data-5`.
- **Few buttons.** One `good` button per widget for the action it exists for (Step, Run S, Show answer, Next question), in the frame foot. Small actions (Show hint, Try again, Shuffle, Show original slides) are `sel-action` links. Back, reset, previous and next are `sel-iconbtn`s in the border (`sel-i-undo`, `sel-i-refresh`, `sel-i-caret-left/right`). Buttons are identical at rest and fill only on hover or focus.
- **Selection is a fill, focus is the hover wash plus a 1px inset ink line.** A picked answer row is `paper-sunken`; never box a selected thing in an outline.
- **Page:** `sel-shell` with the `sel-side` sidebar listing the sections (each row a dot plus name, with its check count as `Data`), the progress `Meter` at the bottom, and below 1024px the phone bar (`sel-pbar`) with the title and its emerald stop plus a menu button that opens the sidebar as a full screen. The page title stands alone with `sel-stop`: no subtitle or summary line under it.
- **Layout:** sections are `section.sec` with a `sec-head` (title type, mode `Data`, slides link). Text beside its widget is `sel-grid` with `sel-col-6` or `sel-col-7` + `sel-col-5`; prose stays within `measure`. Tables are `sel-table` (add `wrap-table` when cells hold sentences), name–value pairs are `sel-facts`, lists are `sel-rows`, sub-parts inside a frame are `sel-group` headings, warnings are `sel-notice`.
- **Type and data:** Instrument Sans for everything, Geist Mono (`sel-num`, or the page's `.m` / `.mw` / `.formula`) for numbers, codes, formulas, configurations. Labels are sentence case and never smaller than 14px.
- **Diagrams and widgets** follow the chart rules: 1px lines in `ink-muted` or `ink`, text in Geist Mono or Instrument Sans at 13.5–14px, the active thing in `accent` with an `accent-tint` fill, no shadows. Draw SVG at a fixed viewBox inside `.scroll` with a `min-width`, so a phone scrolls it sideways rather than shrinking the text.
- **Colours are tokens only** (`--paper`, `--ink`, `--ink-muted`, `--line`, `--line-strong`, `--accent`, `--accent-tint`, `--paper-sunken`, `--hover`, `--danger`, `--warning`, `--data-1…12`). Never write a hex value. Light and dark both come from the tokens; the template's first script follows the viewer's theme.
- **Fonts** load from Google Fonts (Instrument Sans 400/700, Geist Mono 400); `prepare_site.py` strips the local `@font-face` rules so nothing 404s. The `.woff` files in `assets/selective-v2/fonts/` are for other uses. The icon SVGs in `assets/selective-v2/assets/Icons/` are for places that can't use the CSS masks.
- **Not the Selective logo.** A study page is not the Selective product, so it is named in `display` type with the `sel-stop`, and the sidebar top shows the topic and course in text.
- **Hidden means hidden.** The template sets `[hidden]{display:none!important}` because several system classes set `display`; keep it, or answers show before they are asked for.

If the user asks for a different style for one page, follow them for that page; Selective V2 stays the default.

## Component reference (all rendered by CORE JS from `window.STUDY`)

| Need | Markup | Data |
|---|---|---|
| Check after an idea | `<div class="sel-col-6" data-mcq="m7"></div>` | `mcq.m7 = {q, o:[…], a:index, why, notes:{wrongIndex:"why this is tempting but wrong"}}` |
| Predict, then reveal | `section.sel-frame.gate` with `.gst` in the border, `.q`, optional `sel-field` textarea, `.ga.reveal[hidden]`, and a `.gbtn` in the foot (copy it from the template) | textarea saved automatically |
| Exam-style question | `<div data-open="o1"></div>` | `open.o1 = {q, hints:[3 graded], answer:html, load?:key}` (`load` calls `window.STUDY_LOAD(key)`, e.g. to load the answer into a simulator) |
| Learning goals | `<label class="sel-check"><input type="checkbox" data-g="g1"><i class="sel-box"></i><span>…</span></label>` inside `#goals` | saved automatically, count in `#goal-st` |
| Flashcards | `<section class="sel-frame" id="cardbox"></section>` | `cards = [[front, back], …]`, 15–25 |
| Final quiz | `<section class="sel-frame" id="quizbox"></section>` | `final = [ids]`, 12–16: about 10 section checks plus 4–6 quiz-only `f*` questions |
| Slides | `data-pages="8,9"` on the section | `slides/p08.webp` … |
| Progress | automatic: sidebar counts per section, meter at the sidebar foot | `localStorage` under `body[data-key]`; use a unique key per lecture |

## Writing good questions

- MCQ distractors are **real misconceptions** (wrong direction, off by one, confusing two definitions, the tempting overgeneralisation). Each one gets a `notes` entry saying why it's wrong. Vary the position of the right answer; it's never always B.
- `why` explains the reasoning, not just the fact, and points to the widget where the learner can see it.
- Predict gates ask for something the learner can genuinely work out before reading: the next step, the output, what breaks.
- Open questions mirror the course's exam style (construct, prove, explain, trace). Hints go from a nudge to a near-method. The model answer is written as a full-marks answer.
- Include at least one trace or "run it yourself" exercise whose answer you generated with your engine, not by hand.

## Widgets worth building, by kind of topic

The example's topic script has a reusable state-diagram drawer (`build`, `geom`, `draw`), a tape renderer and a step/run/back simulator with predict mode (`makeSim`); copy them when the topic has machines or graphs.

- Machines and automata (DFA, PDA, TM): diagram plus simulator with a tape or stack, predict-next-configuration mode and an input field. Drive everything from one machine definition, so the diagram labels *are* the transition table.
- Encodings and data structures: a live encoder with coloured, labelled segments (data colours), plus a validity checker the learner can try to break, its checks as `sel-rows` with good/bad dots.
- Algorithms (graph search, marking, sorting, DP): a step button in the frame foot that shows the state after each round, a prediction asked first (`sel-radio`), the log as `sel-rows`.
- Proofs and constructions: a step-through where each step reveals the next line and asks "why is this allowed?".
- Formulas and functions: `sel-field` inputs driving a plot, with the worked computation shown live in `sel-facts`.
- Comparisons between models or variants: a `sel-table`, plus a small widget showing *why* a naive conversion fails (like the stay-put L-then-R trap in the example).

## Rules

- Keep the learner's materials accurate: quote definitions exactly and keep the lecture's notation (state names, symbols, slide numbers as printed).
- Don't embed photographs of real people, even from the slides. Logos and campus photos from a title slide aren't needed either.
- One `index.html` plus `ds/` and its slide images. No outside requests except Google Fonts and pinned cdnjs libraries.
- Progress lives only in the viewer's browser; say so in the footer.
- For a whole course or several lectures, make one page per lecture (each with its own `data-key`) rather than one giant page, unless the user asks for a combined revision page. In that case, sample the most exam-relevant material per lecture and keep the coverage map.
