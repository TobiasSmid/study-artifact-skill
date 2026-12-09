# study-artifact

A Claude skill that turns a lecture, handout or topic into one interactive study page: every slide covered, predict-first exercises, simulators, checks with explanations, exam-style questions with hints, flashcards and a final quiz. Pages are built in **Selective V2**, which lives in this repo.

## Layout

```
study-artifact/                 the skill (this folder is what gets installed)
  SKILL.md                      instructions Claude follows
  assets/template.html          the page shell: Selective V2 layout, core components, sample data
  assets/selective-v2/          the Selective V2 design system
    README.md                   the rules
    tokens.css, tokens.json     colours, type, spacing (light and dark)
    components/                 bundle.css, bundle.js (React), scrollbars.js, one README + preview per component
    layout.css                  shell, page, grids, phone bar and menu
    icons.json, assets/Icons/   321 icons (SVGs generated from bundle.css)
    fonts/                      Instrument Sans, Geist Mono (OFL)
    colors.json, design-system.json
  scripts/
    render_slides.py            PDF or PPTX -> text, page renders, contact sheets, web slides
    prepare_site.py             copies Selective V2 into a page's ds/ folder, trimmed to the icons it uses
    check_page.py               headless check: console errors, 390px overflow, early-visible answers, screenshots
  references/
    example-turing-machines.html  worked example (2IRR90 Automata, lecture 9)
tools/package.sh                builds dist/study-artifact.skill
```

## Install

Run `tools/package.sh`, then add `dist/study-artifact.skill` as a skill in Claude. Ask for something like "make a study page for handout 10".

## Updating Selective V2

The design system's source is the "Selective V2" design-system artifact. When it changes, replace `study-artifact/assets/selective-v2/` with its `project/` files, regenerate the icon SVGs if the icon set changed, and repackage.
