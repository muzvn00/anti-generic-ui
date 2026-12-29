<div align="center">

<img src="assets/logo.svg" alt="Anti-generic UI logo" width="128" height="128">

# Anti-generic UI

**Stop AI from shipping the same generic UI.**

An agent skill for Claude Code, Codex, Cursor, Copilot, Gemini CLI and others. It derives the look from your product, then checks the code and the rendered page for the usual tells.

[![test](https://github.com/muzvn00/anti-generic-ui/actions/workflows/test.yml/badge.svg)](https://github.com/muzvn00/anti-generic-ui/actions/workflows/test.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[Quick start](#quick-start) · [Platforms](#platforms) · [The rules](#the-6-core-rules) · [App types](#what-it-works-for) · [Checks](#the-checks) · [Contributing](#contributing)

</div>

Indigo gradients, a shadow on every card, an icon in a colored circle beside every title, emoji in the nav, "Welcome back 👋". Tell a model to avoid that and it moves to the next default: a cream page, a serif headline, a terracotta accent and small tracked labels.

This skill makes your agent take color, type and structure from your product's own world, remove what isn't doing a job, look at the rendered result and fix it.

## Quick start

**Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Windsurf and others**, from your project's folder:

```bash
npx skills add muzvn00/anti-generic-ui
```

**Claude Code**, as a plugin:

```text
/plugin marketplace add muzvn00/anti-generic-ui
/plugin install anti-generic-ui@yovi-labs
```

Then ask your agent:

```text
Restyle the billing dashboard so it doesn't look AI-generated
```

## What it catches

The source scanner run on a [sample generic page](tests/fixtures/generic.html) (excerpt):

```text
9:14   error  gradient-text      Gradient text. Use solid text; let weight and size carry emphasis.
11:20  error  focus-removed      Focus outline removed with no :focus-visible replacement in this file.
8:49   warn   default-purple     Default indigo/violet/purple. Pick the accent from the direction.
26:25  warn   greeting           Greeting header. Replace with context: period, what changed, what needs attention.
27:10  warn   filler-copy        Filler or cheerleading copy. Say the specific fact or outcome.

2 error, 26 warn, 16 info in 1 file(s).
```

The page audit run in Chrome on a [sample of the second default](tests/fixtures/rendered-generic.html) (excerpt):

```text
error low-contrast       3 text element(s) below WCAG AA; the worst is 1.70:1.
error font-not-loaded    Named but not available, so a fallback is showing: No Such Font, Instrument Serif.
warn  eyebrow-labels     3 small tracked uppercase labels.
warn  accent-word        A headline word is set in italics or another color.
warn  house-look         Reads as "cream editorial": cream page, serif headline, terracotta or orange accent, tracked labels.
```

If it saves you a redesign pass, a star helps other people find it.

## The 6 core rules

1. **Derived, not picked.** Color, type and structure each come from something concrete in the product's world.
2. **One fixed color.** Neutral surfaces plus one accent; status colors only carry meaning.
3. **The content is the hero.** If an icon, badge or banner doesn't help someone find or act on something, delete it.
4. **One primary, the rest secondary.** Size, weight and position show what matters, not an equal grid of cards.
5. **Shadow only for what floats.** Menus, popovers, modals, toasts and dragged items; flat surfaces get a border or a background step.
6. **Numbers with meaning.** Every metric gets a period and a comparison; figures line up.

## What it works for

The rules come from work tools, so the skill picks an app type first and relaxes what doesn't fit:

| App type | What changes |
|---|---|
| Work tools: dashboards, admin, CRM, dev tools | Nothing; every rule is strict |
| Consumer apps | Bolder accent, numbers without forced comparisons, praise at real milestones |
| Marketing and content | The accent can fill whole sections |
| Stores | Equal product grids are fine in listings; photos carry the color |
| Playful: games, kids' apps | A palette of 3–5 colors, bounce, emoji and celebration |

Web apps have the deepest coverage. Mobile has its own pattern file, React Native tokens and scanner rules. The source scanner doesn't read Swift, Kotlin or Dart, and the page audit is for web pages only.

## How it works

The skill writes a short brief, then opens one playbook for the kind of request, so it reads only what the task needs:

| You ask for | Playbook | What it does |
|---|---|---|
| A new screen | `build.md` | Derives a direction, blocks out the layout, then styles it |
| A better-looking screen | `restyle.md` | Lists what must survive, then removes and fixes in 8 ordered steps |
| An opinion | `review.md` | Ranks at most seven findings and changes nothing |
| One component | `component.md` | Follows the design that is already there |

A new screen goes like this:

1. **Brief**: app type, platform, who, the one thing, real content, density, the domain's shape.
2. **Direction**: list the product's world, write three candidates with different structures, drop the obvious one. A catalog of 8 directions supplies the mechanics.
3. **Layout**: real content without boxes first, with the pattern for the screen type (sidebar, dashboard, controls, forms, process states, landing page, store, playful, mobile).
4. **Tokens**: replace the gray placeholders in `assets/tokens.css` or `assets/tokens.native.ts`; components use only tokens.
5. **Build** with all states included.
6. **Subtract**: one pass over the restyle steps for what slipped in by habit. Then the scanner.
7. **Look and fix**: render at desktop and phone width, run the page audit, fix the three weakest things, render again.
8. **Report**: direction and its source, what was removed, signature details, what was checked, placeholders to fill.

## Platforms

The skill is plain Markdown, one Python script and one JavaScript file in the open [Agent Skills](https://agentskills.io/specification) format, so it isn't tied to one agent.

| Agent | Project folder | Folder for all projects |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.agents/skills/` or `.cursor/skills/` | `~/.agents/skills/` or `~/.cursor/skills/` |
| GitHub Copilot | `.agents/skills/` or `.github/skills/` | `~/.agents/skills/` or `~/.copilot/skills/` |
| Gemini CLI | `.agents/skills/` or `.gemini/skills/` | `~/.agents/skills/` or `~/.gemini/skills/` |
| OpenCode | `.agents/skills/` or `.opencode/skills/` | `~/.agents/skills/` or `~/.config/opencode/skills/` |
| Windsurf | `.agents/skills/` or `.windsurf/skills/` | `~/.agents/skills/` or `~/.codeium/windsurf/skills/` |
| Any other agent that loads `SKILL.md` | See its docs, often `.agents/skills/` | |
| An agent without skills | See [below](#an-agent-without-skills) | |

I tested that the skill installs into the folders these seven agents read. I haven't run a design task in each of them, so results may differ by model.

**Operating systems**: Windows, macOS and Linux.

**What the checks need**: the source scanner needs Python 3.8+, and the page audit needs a browser the agent can control, or you can paste it in the DevTools console. Without them, the agent skips that check and says so.

**What you can build**: any interface. The design rules don't depend on a framework, and there are setup notes for plain CSS, Tailwind, shadcn/ui and React Native. The source scanner reads web files and React Native, not Swift, Kotlin or Dart.

## Install

The short way is in [Quick start](#quick-start). `npx skills add` asks which agents to install for; add `-g` for all your projects. It is a third-party tool that sends usage data unless you set `DISABLE_TELEMETRY=1`.

### Copy the skill by hand

Copy `skills/anti-generic-ui` into your agent's folder from the table above. This example uses `~/.agents/skills`; for Claude Code use `~/.claude/skills`.

macOS and Linux:

```bash
git clone https://github.com/muzvn00/anti-generic-ui.git
mkdir -p ~/.agents/skills
cp -r anti-generic-ui/skills/anti-generic-ui ~/.agents/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/muzvn00/anti-generic-ui.git
New-Item -ItemType Directory -Force ~/.agents/skills
Copy-Item -Recurse -Force anti-generic-ui/skills/anti-generic-ui ~/.agents/skills/
```

### Claude app

1. Zip the `skills/anti-generic-ui` folder.
2. Upload the zip as a skill in Settings.

### An agent without skills

Copy the folder anywhere in your project and add this line to the file your agent always reads, such as `AGENTS.md`:

```text
For any UI work, read tools/anti-generic-ui/SKILL.md first and follow it.
```

## Use

Your agent picks up the skill when you ask it to build, restyle or review a UI. To be sure it does, name it in the request, which works everywhere:

```text
Use the anti-generic-ui skill to restyle the billing dashboard
```

Some agents have a shortcut: `/anti-generic-ui:anti-generic-ui` in Claude Code with the plugin (`/anti-generic-ui` for a copied skill), `$anti-generic-ui` in Codex, `@anti-generic-ui` in OpenCode and Windsurf.

## The checks

### Source scanner

`scan_tells.py` flags the tells a pattern can catch: gradients, default purples (hex, HSL and OKLCH), the cream-and-serif look, default fonts, unchanged starter tokens, side stripes, hover lifts, drawn browser windows, glows, heavy shadows, emoji in UI text, greetings, filler copy, generic buttons, hype badges, icon circles, removed focus rings, attention animations, off-scale spacing, pure black, text that ignores the system font size, and project-wide color, hue, font-size and radius sprawl. It reads web files and React Native styles. Python 3.8+, no dependencies.

```bash
python skills/anti-generic-ui/scripts/scan_tells.py src/
python skills/anti-generic-ui/scripts/scan_tells.py src/ --min-severity warn --json
python skills/anti-generic-ui/scripts/scan_tells.py src/ --ignore emoji-in-ui,hue-sprawl
python skills/anti-generic-ui/scripts/scan_tells.py --list-rules
```

It exits with 1 when a finding is at or above `--fail-on` (default `error`), so it can run in CI. Suppress a deliberate case on its line with `anti-generic-ui: ignore <rule>`, or a whole file with `anti-generic-ui: ignore-file`. Use `--ignore` to turn a rule off everywhere, for example in a game.

### Page audit

`audit_page.js` reads what the browser drew, so it works with any framework. Run the file as JavaScript in the page: paste it in the DevTools console, or pass it to `page.evaluate()`. It changes nothing on the page and returns its findings:

- **Craft**: text contrast, fonts that never loaded, sideways scroll, cut-off text, small targets, controls and images without a name.
- **Structure**: rows of identical boxes, boxes in boxes, tracked labels, 01/02/03 markers, centered headings, accent words in headlines, endless animation.
- **House looks**: whether the page matches cream editorial, acid terminal or indigo SaaS.

Contrast over images and gradients isn't measured; the result says how many texts were left out. Hover states, iframes and shadow DOM aren't checked.

Neither check can judge hierarchy or taste; that's what the rest of the skill is for.

<details>
<summary><b>Project structure</b></summary>

```text
skills/anti-generic-ui/
├── SKILL.md                      # core rules, brief, which playbook and pattern to open (always loaded)
├── playbooks/                    # build, restyle, review, component
├── checklists/
│   ├── before-delivery.md        # checks, by-eye tests, report format
│   └── tells.md                  # full checklist, mapped to scanner and audit rules
├── references/                   # loaded only when a step needs them
│   ├── app-types.md              # 5 app types and which rules each one relaxes
│   ├── directions.md             # deriving a direction, house looks, 8 directions with token values
│   ├── composition.md            # layout without boxes, alternatives to the card grid
│   ├── foundations.md            # color, type, layout, surfaces, icons, motion
│   ├── content.md                # copy, realistic data, empty and error states
│   ├── signature-details.md      # product-specific details and their patterns
│   ├── accessibility-and-rtl.md  # states, contrast, keyboard, RTL and Arabic
│   ├── frameworks.md             # Tailwind v3/v4, shadcn/ui, CSS variables, React Native
│   └── patterns/                 # one file per screen type, from sidebar to store
├── assets/tokens.css             # starter tokens (light + dark, reduced motion, focus)
├── assets/tokens.native.ts       # the same tokens for React Native and Expo
├── scripts/scan_tells.py         # source scanner for mechanical tells
├── scripts/audit_page.js         # audit of the rendered page, run in the browser
└── evals/                        # test cases for `claude plugin eval`
tests/                            # tests and fixtures for both checks
.claude-plugin/                   # plugin and marketplace manifests
```

</details>

## Development

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The page audit tests need Chrome or Chromium and are skipped without it; set `CHROME` if the binary isn't on the path. The tests also check that the catalog's palettes are readable, that every rule points to a section that exists and is listed in `tells.md`, that links between the skill's pages resolve, and that `SKILL.md` mentions every page.

Run the skill's test cases (these need Claude Code; real, billed model runs, with and without the skill):

```bash
cd skills/anti-generic-ui
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

## Contributing

PRs are welcome for new "AI tells". For a tell a pattern can catch:

1. Add a `Rule` to `scripts/scan_tells.py` with a message that says the fix and a `ref` to the reference section.
2. Add positive and negative examples to `tests/test_scan_tells.py`.
3. Add the tell with its rule id to `checklists/tells.md`.

For a tell that needs judgment, add it to `checklists/tells.md` and the relevant reference file, and say where you keep seeing it.

## License

[MIT](LICENSE)
