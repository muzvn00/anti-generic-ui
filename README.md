<img src="assets/logo.svg" alt="Anti-generic UI logo: the AI sparkle, sliced in two" width="128" height="128">

# Anti-generic UI

A Claude skill that stops AI from generating the same generic UI.

You know the look: indigo gradients, Inter, a shadow on every card, an icon in a colored circle next to every title, "Welcome back 👋". This skill makes Claude choose a visual direction, build a clear hierarchy, and remove whatever isn't doing a job.

## The 5 core rules

1. **One fixed color.** Neutral surfaces plus one accent; status colors only carry meaning.
2. **The content is the hero.** If an icon doesn't help someone find or understand something, delete it.
3. **One primary, the rest secondary.** Size, weight and position show what matters, not an equal grid of cards.
4. **Shadow only for what floats.** Menus, popovers, modals, toasts and dragged items; flat surfaces get a border or a background step.
5. **Numbers with meaning.** Every metric gets a period and a comparison.

## What it does

- **An 8-step workflow:** brief, direction, tokens, layout and hierarchy, build, fix pass, critique, report.
- **An ordered fix pass** for restyling a screen: declutter, copy, font, imagery, colour, controls, layout, then signature details.
- **Signature details:** small, data-driven details that only one product would have (a "now" line, a goal line, a scrubbable chart), with examples by product type.
- **A catalog of 8 directions:** editorial, Swiss / grid, technical / terminal, warm product, calm finance, quiet ink tool, bold / brutalist, soft tactile.
- **Rules by area:** color, type, layout, surfaces, icons, copy, controls, sidebars, dashboards, live and process states, landing pages, states, motion, RTL/Arabic, accessibility, Tailwind/shadcn.
- **A tells checklist** for finding and removing the signs of AI-generated UI.
- **5 critique tests:** before/after, squint, grayscale, swap and real content.

Read the full skill in [SKILL.md](skills/anti-generic-ui/SKILL.md).

## Install

### Claude Code

Copy `skills/anti-generic-ui` into `~/.claude/skills/` to use it in all your projects, or into `.claude/skills/` to use it in one project.

macOS and Linux:

```bash
git clone https://github.com/yovi-labs/anti-generic-ui.git
mkdir -p ~/.claude/skills
cp -r anti-generic-ui/skills/anti-generic-ui ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/yovi-labs/anti-generic-ui.git
New-Item -ItemType Directory -Force ~/.claude/skills
Copy-Item -Recurse -Force anti-generic-ui/skills/anti-generic-ui ~/.claude/skills/
```

### Claude app

1. Zip the `skills/anti-generic-ui` folder.
2. Upload the zip as a skill in Settings.

## Use

Claude picks up the skill when you ask it to build or restyle a UI. You can also call it by name in Claude Code:

```text
/anti-generic-ui Restyle the billing dashboard
```

## Contributing

PRs are welcome for new "AI tells". Add yours to the tells checklist in [SKILL.md](skills/anti-generic-ui/SKILL.md), and say where you keep seeing it.

## Credit

The 5 core rules are inspired by a video by anasmasti.

## License

[MIT](LICENSE)
