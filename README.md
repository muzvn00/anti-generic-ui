<div align="center">

<img src="assets/logo.svg" alt="Anti-generic UI logo" width="128" height="128">

# Anti-generic UI

**Stop AI from shipping the same generic UI.**

A Claude skill with a design workflow, a direction catalog and a scanner for the obvious tells.

[![test](https://github.com/muzvn00/anti-generic-ui/actions/workflows/test.yml/badge.svg)](https://github.com/muzvn00/anti-generic-ui/actions/workflows/test.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[Quick start](#quick-start) · [The rules](#the-5-core-rules) · [App types](#what-it-works-for) · [Scanner](#the-scanner) · [Contributing](#contributing)

</div>

Indigo gradients, a shadow on every card, an icon in a colored circle beside every title, emoji in the nav, "Welcome back 👋". This skill makes Claude pick a visual direction, build a clear hierarchy, remove what isn't doing a job, and add the few details only your product would have.

## Quick start

In Claude Code:

```text
/plugin marketplace add muzvn00/anti-generic-ui
/plugin install anti-generic-ui@yovi-labs
```

Then ask:

```text
Restyle the billing dashboard so it doesn't look AI-generated
```

## What it catches

The bundled scanner run on a [sample generic page](tests/fixtures/generic.html) (excerpt):

```text
9:14   error  gradient-text      Gradient text. Use solid text; let weight and size carry emphasis.
11:20  error  focus-removed      Focus outline removed with no :focus-visible replacement in this file.
8:49   warn   default-purple     Default indigo/violet/purple. Pick the accent from the direction.
26:25  warn   greeting           Greeting header. Replace with context: period, what changed, what needs attention.
27:10  warn   filler-copy        Filler or cheerleading copy. Say the specific fact or outcome.

2 error, 25 warn, 15 info in 1 file(s).
```

If it saves you a redesign pass, a star helps other people find it.

## The 5 core rules

1. **One fixed color.** Neutral surfaces plus one accent; status colors only carry meaning.
2. **The content is the hero.** If an icon, badge or banner doesn't help someone find or act on something, delete it.
3. **One primary, the rest secondary.** Size, weight and position show what matters, not an equal grid of cards.
4. **Shadow only for what floats.** Menus, popovers, modals, toasts and dragged items; flat surfaces get a border or a background step.
5. **Numbers with meaning.** Every metric gets a period and a comparison; machine values in mono.

## What it works for

The rules come from work tools, so the skill picks an app type first and relaxes what doesn't fit:

| App type | What changes |
|---|---|
| Work tools: dashboards, admin, CRM, dev tools | Nothing; every rule is strict |
| Consumer apps | Bolder accent, numbers without forced comparisons, praise at real milestones |
| Marketing and content | The accent can fill whole sections |
| Stores | Equal product grids are fine in listings; photos carry the color |
| Playful: games, kids' apps | A palette of 3–5 colors, bounce, emoji and celebration |

Web apps have the deepest coverage. Mobile has its own pattern file, React Native tokens and scanner rules. Stores and playful apps get adjusted rules but no pattern file of their own yet, and the scanner doesn't read Swift, Kotlin or Dart.

## How it works

The skill follows a fixed workflow and loads detail only when a step needs it:

1. **Brief**: app type, platform, who, the one thing, real content, density, the domain's shape.
2. **Direction**: pick one of 8 directions, each with token values.
3. **Tokens**: start from `assets/tokens.css` or `assets/tokens.native.ts`; components use only tokens.
4. **Layout**: foundations plus the pattern for the screen type (sidebar, dashboard, controls, process states, landing page, mobile).
5. **Build** with all states included.
6. **Fix pass**, in order: declutter, copy, font, imagery, colour, controls, layout, signature details. Then the scanner.
7. **Critique**: before/after, squint, grayscale, swap and real-content tests.
8. **Report**: direction, what was removed, signature details, scanner result.

## Install

The plugin install is in [Quick start](#quick-start). Other options:

### Claude Code (copy the skill)

Copy `skills/anti-generic-ui` into `~/.claude/skills/` for all projects, or `.claude/skills/` for one project.

macOS and Linux:

```bash
git clone https://github.com/muzvn00/anti-generic-ui.git
mkdir -p ~/.claude/skills
cp -r anti-generic-ui/skills/anti-generic-ui ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/muzvn00/anti-generic-ui.git
New-Item -ItemType Directory -Force ~/.claude/skills
Copy-Item -Recurse -Force anti-generic-ui/skills/anti-generic-ui ~/.claude/skills/
```

### Claude app

1. Zip the `skills/anti-generic-ui` folder.
2. Upload the zip as a skill in Settings.

## Use

Claude picks up the skill when you ask it to build, restyle or review a UI. You can also call it by name (as installed by the plugin; a copied skill is just `/anti-generic-ui`):

```text
/anti-generic-ui:anti-generic-ui Restyle the billing dashboard
```

## The scanner

`scan_tells.py` flags the tells a pattern can catch: gradients, default purples, glows, heavy shadows, emoji in UI text, greetings, filler copy, generic buttons, hype badges, icon circles, removed focus rings, attention animations, off-scale spacing, pure black, text that ignores the system font size, and project-wide color, hue, font-size and radius sprawl. It reads web files and React Native styles. Python 3.8+, no dependencies.

```bash
python skills/anti-generic-ui/scripts/scan_tells.py src/
python skills/anti-generic-ui/scripts/scan_tells.py src/ --min-severity warn --json
python skills/anti-generic-ui/scripts/scan_tells.py src/ --ignore emoji-in-ui,hue-sprawl
python skills/anti-generic-ui/scripts/scan_tells.py --list-rules
```

It exits with 1 when a finding is at or above `--fail-on` (default `error`), so it can run in CI. Suppress a deliberate case on its line with `anti-generic-ui: ignore <rule>`, or a whole file with `anti-generic-ui: ignore-file`. Use `--ignore` to turn a rule off everywhere, for example in a game.

It can't judge hierarchy or taste; that's what the rest of the skill is for.

<details>
<summary><b>Project structure</b></summary>

```text
skills/anti-generic-ui/
├── SKILL.md                      # workflow, core rules, reference map (always loaded)
├── references/                   # loaded only when a step needs them
│   ├── app-types.md              # 5 app types and which rules each one relaxes
│   ├── directions.md             # 8 directions with token values
│   ├── foundations.md            # color, type, layout, surfaces, icons, motion
│   ├── content.md                # copy, realistic data, empty and error states
│   ├── fix-pass.md               # the ordered 8-step fix pass
│   ├── signature-details.md      # product-specific details and their patterns
│   ├── accessibility-and-rtl.md  # states, contrast, keyboard, RTL and Arabic
│   ├── frameworks.md             # Tailwind v3/v4, shadcn/ui, CSS variables, React Native
│   ├── tells.md                  # full checklist, mapped to scanner rules
│   └── patterns/                 # sidebar, dashboard, controls, process states, landing page, mobile
├── assets/tokens.css             # starter tokens (light + dark, reduced motion, focus)
├── assets/tokens.native.ts       # the same tokens for React Native and Expo
├── scripts/scan_tells.py         # static scanner for mechanical tells
└── evals/                        # test cases for `claude plugin eval`
tests/                            # scanner unit tests and fixtures
.claude-plugin/                   # plugin and marketplace manifests
```

</details>

## Development

Run the scanner tests:

```bash
python -m unittest discover -s tests -v
```

The tests also check that every rule points to a reference file that exists, that every rule is listed in `tells.md`, and that every path in `SKILL.md` resolves.

Run the skill's test cases with Claude Code (real, billed model runs, with and without the skill):

```bash
cd skills/anti-generic-ui
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

## Contributing

PRs are welcome for new "AI tells". For a tell a pattern can catch:

1. Add a `Rule` to `scripts/scan_tells.py` with a message that says the fix and a `ref` to the reference section.
2. Add positive and negative examples to `tests/test_scan_tells.py`.
3. Add the tell with its rule id to `references/tells.md`.

For a tell that needs judgment, add it to `references/tells.md` and the relevant reference file, and say where you keep seeing it.

## License

[MIT](LICENSE)
