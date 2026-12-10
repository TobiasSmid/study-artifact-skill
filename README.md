# Study Artifact

A Claude plugin that turns a lecture, a handout or a set of slides into one interactive study page that
teaches you the material instead of repeating the slides. Every concept goes the same way: why you need it,
the idea in plain words, the exact definition, a worked example narrated step by step (what happens and why),
then one you do yourself, the traps, and a short check. The page ends with an overview of every definition,
method and trap, exam-style questions (hints you open one at a time, then a model answer), flashcards and a
final quiz. The original slides are one click away in every section.
Pages are built in the **Selective V2** design system, which lives in this repository.

## Install

In the Claude app or on claude.ai:

1. Open **Customize > Plugins**.
2. Choose **Add > Add marketplace** and enter `TobiasSmid/study-artifact-skill`.
3. Add the **Study Artifact** plugin that now appears.
4. Turn on **Sync automatically** for this marketplace. You then get every update by yourself. Without it,
   use **Check for updates** now and then.

In Claude Code (2.1.275 or later):

```
/plugin install study-artifact --marketplace TobiasSmid/study-artifact-skill
```

The plugin has no version number: every change that is pushed to this repository is a new version.

## Using it

Ask Claude for a study page, for example:

- "Make a study page for handout 9 of automata."
- "Turn the attached slides into an interactive study page."
- `/study-artifact:study-artifact lecture 4, from my Drive`

Claude first asks how deep the page should go:

- **High:** the full page. Every concept with a narrated walkthrough, one you do yourself, traps and checks.
- **Medium:** about half as long. Walkthroughs and exercises for the main methods only.
- **Low:** a quick revision page you can read in one sitting. Definitions, the most important methods worked once, the traps that cost marks.

Every depth covers all definitions and methods and ends with the full overview. Say it in your request ("a quick page for…") and Claude won't ask.

Claude finds the material (attached files, connected apps such as Google Drive, or a folder on your computer),
reads every slide, checks every machine, formula and worked example in code before it goes on the page, and
publishes the page as an artifact. If the lecture material itself contains a mistake, the page turns it into a
"bug hunt" exercise instead of silently fixing it, and Claude tells you about it.

Your answers, attempts and progress are saved in your browser only.

## What is in the plugin

| Path | What it is |
|---|---|
| `skills/study-artifact/SKILL.md` | The instructions Claude follows: finding and reading the material, planning how to teach each concept, writing so it teaches, building the page in Selective V2, verifying every example, checking and publishing. |
| `skills/study-artifact/assets/template.html` | The page shell and worked example: at a glance, concept sections (why, idea, definition, narrated walkthrough, your turn, traps, check, extra), the automatic overview, exam practice, flashcards, quiz and progress, with sample content on loop invariants. |
| `skills/study-artifact/assets/selective-v2/` | The complete Selective V2 design system: rules (`README.md`), tokens for light and dark, `components/` (CSS, React bundle, scrollbar script, a README and preview per component), `layout.css`, 321 icons (`icons.json` and SVGs), fonts. |
| `skills/study-artifact/scripts/render_slides.py` | Turns a PDF or PowerPoint into text, page renders for Claude to look at, contact sheets and web images for the page. |
| `skills/study-artifact/scripts/prepare_site.py` | Copies Selective V2 into a page's folder, trimmed to the icons the page uses. |
| `skills/study-artifact/scripts/check_page.py` | A headless browser check: console errors, sideways scroll on a phone, answers visible before they are asked for, and screenshots in light, dark and phone. |
| `skills/study-artifact/references/widgets-turing-machines.html` | An older page (Automata, lecture 9) kept for its widget code: state-diagram drawer, tape and simulator. Its page structure is outdated. |

## Requirements

The plugin needs a Claude session that can run code: Python 3 with Pillow, `pdftotext` and `pdftoppm`
(poppler), and Playwright with Chromium for the page check. LibreOffice is needed only for PowerPoint files.
Claude's cloud workspace has all of these. Pages are published as artifacts, so the session needs the artifact
tools.

## Selective V2

`skills/study-artifact/assets/selective-v2/` is the source of the design system for this plugin. Its own
`README.md` has the rules and `components/<Name>/README.md` the markup of each part. To change the look of
every future study page, change it here and push; everyone who installed the plugin gets it at their next sync.
Pages that are already published keep the copy they were built with.

## Credits and license

MIT, see [LICENSE](LICENSE).

The fonts in `skills/study-artifact/assets/selective-v2/fonts/` are Instrument Sans and Geist Mono, under the
SIL Open Font License (the license texts sit next to them). Study pages load the same fonts from Google Fonts.
Lecture material you turn into a page stays yours or your course's; this repository contains none of it apart
from the worked example, which is written in its own words and includes no slide images.
