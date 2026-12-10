---
name: study-artifact
description: Turn a lecture, handout, slide deck or whole topic into one interactive study page (artifact) in the Selective V2 design system that teaches every concept step by step (why, idea, definition, narrated walkthrough, your turn, traps, check) and ends with an overview, exam practice, flashcards and a quiz. Use when the user asks to study, revise or learn a lecture, handout, chapter or topic interactively.
---

# Study artifact

Build one published web page per lecture (or per topic) that **teaches** the material: a student who missed the lecture should understand it from this page alone, and one who attended should stop needing the slides. It is built in **Selective V2**, the user's own design system, which ships complete inside this skill at `assets/selective-v2/`.

`assets/template.html` is both the shell and the worked example: its sample content (loop invariants and the remove-a-conjunct pattern) shows every part of a section in the right order. Read it before your first build. `references/widgets-turing-machines.html` is an older page kept only for its widget code (state-diagram drawer, tape, simulator with predict mode); **its structure is the old one, so don't copy its layout**.

## What the learner wants (non-negotiable)

- **Explanation first, not slides cut into boxes.** Every concept is taught: why it is needed, what the idea is, the exact definition, a worked example narrated step by step, then the learner does one. A page that lists definitions, a widget and a quiz per section has failed, however complete it is.
- **Straight definitions they can find again.** Every term and every method gets a definition frame with the exact wording, and all of them are gathered in the Overview at the end.
- **The learner does the work, after they have something to work with.** Never open a section with a question. Questions come after the idea and the walkthrough: first "watch one", then "do one". Hints are revealed one at a time and answers only on request.
- **Fully encompassing.** Every fact, definition, example, claim and learning goal from the source appears somewhere on the page. Keep a coverage map (slide → section) and check it at the end. Side material (history, asides, "not examined") goes in a folded Extra, never in the main flow.
- **An overview at the end.** A short summary, the concepts with their one-line gist, every definition, every method as numbered steps, and every trap. This is what they reread the night before the exam.
- **The original slides are one click away** in every section that covers slides.

## Depth: ask first

Every page is built at one of three depths. **Before anything else, ask which one** with AskUserQuestion (one question, the three options below, High first), unless the request already says it ("quick", "short", "just the essentials" → Low; "in depth", "everything", "thorough" → High) or the user has a standing preference. If nobody can answer (a scheduled or unattended run), use High and say so in the report. Put the choice in `STUDY.depth` ("high", "medium" or "low"); the page shows it in the At a glance border.

Depth changes how much each concept is taught, never what is covered: at every depth each definition, method and examinable claim from the source is on the page, the Overview is complete, and every example is verified.

| | High (the full page) | Medium | Low (quick revision) |
|---|---|---|---|
| For | learning it properly, first time or before the exam | revising something half-known | a fast refresh, the night before |
| Why you need it | 2–4 sentences | 1–2 sentences | one sentence, merged with the idea |
| The idea | 1–2 sentences, analogy if good | 1–2 sentences | one sentence |
| Definition frames | every term and method, symbols explained | same | same, symbol list only where notation is new |
| Watch it | every concept with a procedure or worked example, 3–8 steps | methods only, 3–5 steps | the 1–3 most important methods, 2–4 steps |
| Your turn | every method, 3–6 steps | the 2–3 main methods, 2–4 steps | one, for the single most important method |
| Traps | 2–4 per concept | 1–3 per concept | the 1–2 that cost marks, per concept |
| Checks | 1–2 per concept | 1 per concept | 1 per concept |
| Topic widgets | where a concept has a mechanism | only where it is central | none, unless the topic is the mechanism |
| Extra | folded side material | folded, short | left out (list it in the Overview's summary if examinable) |
| Exam practice | 3–5 questions | 2–3 | 1–2 |
| Flashcards | 15–25 | 10–15 | 8–12 |
| Final quiz | 12–16 | 8–10 | 6–8 |
| Rough length | 15–30 minutes per concept to work through | about half of High | about a fifth of High: readable in one sitting |

The section anatomy and its order stay the same at every depth; lower depths leave parts out or make them shorter.

## Page structure

One reading column, top to bottom:

1. **At a glance:** the question the lecture answers, the concepts in order with one sentence each, and what the learner can do afterwards. (Built from `STUDY.intro` and each section's `data-gist`.)
2. **One section per concept**, in an order that teaches (usually the lecture's order; move a concept earlier if a later one depends on it).
3. **Overview:** summary, concepts, all definitions, all methods, all traps. (Built automatically from the page plus `STUDY.overview` and `STUDY.recipes`.)
4. **Exam practice:** learning-goal checklist and 3–5 exam-style questions.
5. **Flashcards** and a **final quiz**.

### Anatomy of a concept section

Always in this order. Leave out a part that doesn't apply (a pure definition has no walkthrough of a method), but never reorder.

1. **Why you need it** (`.part`): the problem this concept solves, in two to four sentences, concrete. What goes wrong, or what we couldn't do, without it.
2. **The idea** (`.part` with `.idea`): one or two plain sentences, no notation, an analogy if a good one exists. If the learner remembered only this, what should it be?
3. **Definition** (`.def` frame, one per term or method): the exact statement as the course gives it, with its notation, then every symbol explained in a `sel-facts` list. Numbered conditions go in `.def-list`. A method or pattern also gets one (its shape, e.g. the code skeleton), and a matching entry in `STUDY.recipes`.
4. **Watch it** (`data-walk`): one worked example, built step by step. Each step shows the state of the work (code, derivation, tape, table) with `<mark>` on what changes, a bold line saying **what** happens, and a "Why." line saying **why that step is the right move**. The why is the point: it is the reasoning a tutor would say out loud. Use 3–8 steps. Prefer the slides' own example; if they have none, make one and verify it.
5. **Your turn** (`data-try`): a different example of the same kind, where the learner takes the same steps. Use `choice` steps for decisions (which part to keep, which rule applies), with misconception distractors and `notes`, and `write` steps for things they produce (a guard, a formula, the next line), with an `accept` list and the model `answer`. Every step has an `explain`. Use 3–6 steps.
6. **Traps** (`.traps` frame): the two to four mistakes students actually make with this concept, each as a bold one-line name and a sentence on why it's wrong and what to do instead.
7. **Check** (`data-mcq`): one or two questions on the concept as a whole.
8. **Extra** (`sel-disclosure`, optional): history, the book's numbering, asides, slides' "not examined" material.

A section can hold a topic widget (simulator, tracer, plot) between Your turn and Traps, or inside Watch it via the `study:walk` event, when the concept has a mechanism the learner should play with. The widget never replaces the walkthrough.

Kind chip in the section head: **Concept** (`--data-4`) for ideas and definitions, **Method** (`--data-1`) for procedures and patterns.

## Writing so it teaches

- Write like a good tutor talking to one student: short paragraphs, second person, plain words first and the formal term right after ("the condition that must hold after the loop, the postcondition").
- **Define every symbol and term at first use.** No notation appears before the sentence that explains it. If the course's notation is heavy, say what each part means in words in the definition frame.
- Show before you formalise, and say why before you say how. Each paragraph answers one question the learner would ask next.
- Tie every step to the idea: in walkthroughs, the why-line should usually point back to the idea or the definition ("this is the second condition of the definition").
- Keep the course's own notation and wording in definitions; explain it, don't replace it.
- Prefer one good example worked properly over three shown quickly.
- No filler sentences, no "In this section we will…". The section heading already says that.

## Workflow

1. **Ask the depth** (see Depth: ask first) unless the request already settles it.
2. **Find the source.** Attached files first, then connected apps (Google Drive: search the course code or "handout"/"lecture" + number), then the user's computer through the device bridge. If several files match, take the most specific one, and say which you used.
3. **Extract and look.** Run `python3 scripts/render_slides.py SOURCE OUTDIR --skip <pages>`. Read `text.txt`, then **look at every page** (the contact sheets `sheet-*.png`, and the full renders of any page with a diagram, formula, code or table). Text extraction drops symbols such as □, arrows and subscripts, and never contains diagrams. Zoom into diagrams (crop the PNG) before transcribing anything from them.
   - In `--skip`, put the title page and any slide showing a **photograph of a real person**. Those images aren't embedded; rebuild their content as text and give the section a `data-note`.
4. **Plan the teaching, not the slides.** At the chosen depth, list the concepts (usually 4–10), the order that teaches them, and for each: why it's needed, the idea in one sentence (`data-gist`), its definitions, the worked example for Watch it, the different example for Your turn, its traps, and the slides it covers (`data-pages`). Write `STUDY.intro`, `STUDY.overview.summary` and `STUDY.recipes` from this plan. If printed slide numbers differ from PDF pages, set `window.SLIDE_NO`.
5. **Build from `assets/template.html`.** Copy it to `site/index.html` and the slide WebPs to `site/slides/`. Keep the template's `<style>` and CORE JS blocks unchanged; replace the sample sections and the sample `window.STUDY` data; add topic CSS (tokens only) and a topic script if there are widgets. Then run `python3 scripts/prepare_site.py site`, which writes `site/ds/` (tokens, bundle trimmed to the icons the page uses, layout, scrollbars). Run it again whenever you add an icon.
6. **Verify the content like an examiner.**
   - Every walkthrough and every Your-turn exercise is checked: run the code, evaluate the formula, replay the trace. Generate the states and answers with code where possible rather than by hand.
   - Any algorithm, machine or formula on the page gets implemented (one engine that also drives the widgets). Replay the slides' own examples and compare step for step; brute-force or property-test against the intended specification (all inputs up to some size, edge cases).
   - Check every MCQ answer, every `accept` list (does each accepted form really mean the same?) and every model answer.
   - **Lecture slides can be wrong.** If the slide's own material fails a check, don't silently fix it: put it in the section as a "Bug hunt" gate (the learner runs the failing case, the reveal explains the cause and a verified fix), and tell the user in your final message.
7. **Check the page.** Run `python3 scripts/check_page.py site shots`. Fix console errors, any warning about answers visible before a click, and sideways scroll at 390px. Look at the screenshots **once** (desktop, phone, dark), and read one section top to bottom as the student would: does each part follow from the one before? Fix what's broken and move on.
8. **Publish** with the artifact server's `publish_files`: `index.html`, everything in `ds/`, and every `slides/pNN.webp` the page references, with a title like "<Topic> Study" and icon `book`. Look at every image you send first (the contact sheets suffice). To rebuild an existing study page, republish to the same artifact with `mode: "patch"` and `remove` for files it no longer uses.
9. **Report:** one line on the page and its depth, any errors found in the source material, and one natural next step. The publish card carries the link.

## Component reference (rendered by CORE JS from `window.STUDY`)

| Part | Markup | Data |
|---|---|---|
| At a glance | `<div id="introbox">` in `section#start` | `intro = {question, text, goals:[…]}`, `depth = "high" \| "medium" \| "low"`; concepts come from each section's `data-gist` |
| Section | `<section class="sec" id data-title data-gist data-pages>` + `.sec-head` (h2, kind chip) | `data-title` is the short sidebar name |
| Why / idea | `<div class="part"><h3>Why you need it</h3><p>…</p></div>`, `<p class="idea">` for the idea | |
| Definition | `<section class="sel-frame def" data-term="Term">` with `.def-statement`, optional `.def-list`, `pre.code`, `sel-facts` | collected into the Overview automatically |
| Watch it | `<div data-walk="w1"></div>` | `walks.w1 = {title, intro, show, steps:[{show?, say, why}]}`; `show` is the state at that step (HTML, `<mark>` the change; omitted = unchanged); fires `study:walk` with `{id, step}` |
| Your turn | `<div data-try="t1"></div>` | `tries.t1 = {title, intro, show, steps:[{kind:"choice", ask, o, a, notes, explain, show?} or {kind:"write", ask, accept:[…], answer, explain, hint?, show?}]}`; `accept` is compared ignoring spaces, case and a final `;` |
| Traps | `<section class="sel-frame traps">` with `.tcount` in the border and `sel-rows` of `sel-dot-bad` items | collected into the Overview |
| Check | `<div data-mcq="m7"></div>` | `mcq.m7 = {q, o, a, why, notes:{wrongIndex:"why it's tempting but wrong"}}` |
| Extra | `<details class="sel-disclosure"><summary>Extra: … <i class="sel-icon sel-i-chevron-down"></i></summary><div class="sel-disc-body">…</div></details>` | |
| Bug hunt (only for errors in the source) | `section.sel-frame.gate` with `.gst`, `.q`, optional textarea, `.ga.reveal[hidden]`, `.gbtn` in the foot | textarea saved |
| Overview | `<div id="overviewbox">` in `section#overview` | `overview = {summary}`, `recipes = [{name, steps:[…]}]` |
| Exam practice | `#goals` (filled from `intro.goals`), `<div data-open="o1"></div>` | `open.o1 = {q, hints:[3 graded], answer, load?}` |
| Flashcards, quiz | `section#cardbox`, `section#quizbox` | `cards = [[front, back]]` (15–25: every definition plus key facts), `final = [ids]` (12–16: section checks plus quiz-only `f*`) |
| Progress | automatic: sidebar counts per section (checks and exercises), meter at the sidebar foot | `localStorage` under `body[data-key]`, unique per lecture |

Escape `<` and `&` inside code and formulas in `STUDY` strings (`&lt;`, `&amp;`); `accept` entries may be written plainly.

## Selective V2 in a study page

Read `assets/selective-v2/README.md` once, and `components/<Name>/README.md` for any part beyond those here. As it applies to study pages:

- **The border carries the chrome.** Every block is a `sel-frame`: title in the top border on the left, state, counts or a `Meter` on the right, icon buttons last. The body is content only. No cards, chips, badges, shadows, gradients or rounded corners; dots are the only round shapes.
- **One reading column** (`.sel-page>*` is 860px wide). Don't put text and a widget side by side; the widget follows the text that introduces it.
- **State is a dot and a word**: `<span class="sel-data"><i class="sel-dot sel-dot-good"></i>Accepted</span>`.
- **Few buttons.** One `good` button per frame for its action (Next step, Check, Start the quiz), in the frame foot. Small actions (Show a hint, Show all steps, Try again, Show original slides) are `sel-action` links. Previous/next/reset are `sel-iconbtn`s in the border. Buttons look the same at rest and fill only on hover or focus.
- **Selection is a fill; focus is the hover wash plus a 1px inset ink line.**
- **Page shell:** `sel-shell` with the `sel-side` section list and progress meter; below 1024px the phone bar and full-screen menu. The page title stands alone with `sel-stop`, no subtitle.
- **Type:** Instrument Sans for text, Geist Mono for code, formulas, numbers (`.m`, `.mw`, `.formula`, `pre.code`, `sel-num`). Labels sentence case, never under 14px. Text within `measure`.
- **Widgets and diagrams:** 1px lines in `ink-muted` or `ink`, labels at 13.5–14px, the active thing in `accent` on `accent-tint`, SVG at a fixed viewBox inside `.scroll` with a `min-width`.
- **Tokens only** for colour, never a hex value; light and dark both come from the tokens.
- **Fonts** load from Google Fonts; `prepare_site.py` strips the local `@font-face` rules.
- **Not the Selective logo**: the page is named in `display` type with the `sel-stop`.
- **Hidden means hidden**: keep `[hidden]{display:none!important}` from the template, or answers show early.

If the user asks for a different style for one page, follow them for that page; Selective V2 stays the default.

## Writing good questions

- Distractors are **real misconceptions** (wrong direction, off by one, confusing two definitions, the tempting overgeneralisation), each with a `notes` entry saying why it's wrong. Vary the position of the right answer.
- `why` and `explain` give the reasoning, not just the fact, and point back to the idea or the definition.
- Your-turn exercises mirror the walkthrough's steps on a new example, so the learner practises the method, not the answer they just saw.
- Open questions mirror the course's exam style (construct, prove, explain, trace). Hints go from a nudge to a near-method. The model answer is written as a full-marks answer.

## Widgets worth building, by kind of topic

- Machines and automata: diagram plus simulator with a tape or stack, a predict-next-configuration mode and an input field (`references/widgets-turing-machines.html` has `build`, `geom`, `draw`, `tapeHTML` and `makeSim`).
- Programs and loops: a tracer that steps through iterations and shows variables and whether each invariant holds.
- Algorithms (search, marking, sorting, DP): a step button that shows the state after each round.
- Encodings and data structures: a live encoder with labelled segments, plus a checker the learner can try to break.
- Formulas and functions: `sel-field` inputs driving a plot, with the worked computation in `sel-facts`.

## Rules

- Keep the course's notation and wording in definitions; quote them exactly.
- Don't embed photographs of real people, even from the slides. Logos and campus photos from a title slide aren't needed either.
- One `index.html` plus `ds/` and its slide images. No outside requests except Google Fonts and pinned cdnjs libraries.
- Progress lives only in the viewer's browser; say so in the footer.
- For several lectures, make one page per lecture (each with its own `data-key`), unless the user asks for a combined revision page; then sample the most exam-relevant material per lecture and keep the coverage map.
