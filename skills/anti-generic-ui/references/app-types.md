# App types

The core rules were distilled from work tools: dashboards, schedulers, CRMs. Applied unchanged to a game or a kids' app they produce something correct and lifeless. Pick the app type first; it decides which rules stay strict and which relax.

**Pick per screen, not per company.** The marketing page of a CRM is marketing. The settings screen of a game is a consumer screen. If two types seem to fit, ask what the person came to do: finish work, live their life, decide, buy, or play.

| Type | The person came to | Examples |
|---|---|---|
| **Work tool** | Finish a task, often all day | Dashboards, admin, CRM, dev tools, scheduling, finance back office |
| **Consumer** | Do one personal thing quickly, often on a phone | Habits, health, banking, travel, messaging, notes |
| **Marketing and content** | Understand, decide or read | Landing pages, portfolios, publications, docs |
| **Store** | Find, compare and buy | Catalogs, product pages, cart, checkout |
| **Playful** | Enjoy themselves | Games, kids' learning, social toys, events |

## What each type changes

"Strict" means the rule applies as written in SKILL.md.

| Rule | Work tool | Consumer | Marketing and content | Store | Playful |
|---|---|---|---|---|---|
| One fixed color | Strict | Strict, but the accent may be bolder | The accent may fill whole sections | Strict; product photos carry the color | A fixed palette of 3–5 colors, each with a job |
| Content is the hero | Strict | Strict | Strict | Strict; the product photo is the content | Characters and illustration are content |
| One primary | Strict | Strict, one main action per screen | Strict | Strict on product and cart; an equal grid is right for listings | Strict |
| Shadow only for what floats | Strict | Strict | Strict | Strict | Depth may mark what can be tapped, in one consistent style |
| Numbers with meaning | Strict, mono for machine values | Compare only when it helps the person; tabular sans is fine | Only as real proof | Price in the UI font, tabular; "was" prices only if true | Scores and streaks in the display font, as large as they deserve |
| Emoji | None | None in the interface; fine in people's own content and reactions | None | None | Allowed as a deliberate choice; own illustrations are better |
| Praise | None | At a real milestone, with the fact: "30 days in a row" | None | Confirm the fact: "Order placed. Arrives Thu 14 May" | Yes, tied to what the player just did |
| Motion | 120–250ms, feedback only | Same, plus one milestone moment | One strong moment at most | Feedback only | Springs and bounce are fine on things the player triggers |

## What never relaxes

- **Tokens, one clear hierarchy, and a signature detail.** A playful app with random colors is still generic, just louder.
- **Real content and honest claims.** No invented reviews, no fake scarcity ("only 2 left!" when it isn't), no countdown that resets.
- **Accessibility**: contrast, focus, touch targets, text that scales, reduced motion. Kids' apps need it more, not less.
- **The default AI looks**, all of them: indigo gradients, cream with a serif and terracotta, black with acid green (`directions.md`).

## Running the scanner for the type

The scanner's defaults match work tools. Turn off only what the type relaxes, so the remaining findings stay worth reading:

| Type | Flag |
|---|---|
| Work tool, marketing, store | none |
| Consumer | `--ignore greeting`, if the greeting's subline carries a fact |
| Playful | `--ignore emoji-in-ui,attention-animation,heavy-shadow,hue-sprawl` |
