"""Tests for skills/anti-generic-ui/scripts/scan_tells.py.

Run from the repo root:
    python -m unittest discover -s tests -v
"""

import io
import json
import os
import re
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "anti-generic-ui")
FIXTURES = os.path.join(ROOT, "tests", "fixtures")
sys.path.insert(0, os.path.join(SKILL, "scripts"))

import scan_tells  # noqa: E402


def rules_in(text, path="sample.html"):
    return {finding.rule for finding in scan_tells.scan_text(text, path)}


class LineRules(unittest.TestCase):
    def assertFlags(self, rule, *samples):
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertIn(rule, rules_in(sample))

    def assertClean(self, rule, *samples):
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertNotIn(rule, rules_in(sample))

    def test_gradient(self):
        self.assertFlags("gradient",
                         "background: linear-gradient(90deg, red, blue);",
                         '<div class="bg-gradient-to-r from-sky-500">',
                         '<div class="bg-linear-to-r">')
        self.assertClean("gradient", '<div class="bg-surface">', "gradient-map: none;")

    def test_gradient_text(self):
        self.assertFlags("gradient-text", '<h1 class="bg-clip-text">', "-webkit-background-clip: text;")
        self.assertClean("gradient-text", "background-clip: padding-box;")

    def test_default_purple(self):
        self.assertFlags("default-purple",
                         '<a class="bg-indigo-600">', '<a class="hover:text-violet-500">',
                         "color: #6366F1;", '<p class="from-purple-500">')
        self.assertClean("default-purple", '<a class="bg-accent">', "color: #6366f2;",
                         '<a class="bg-indigo">')

    def test_default_purple_functions(self):
        self.assertFlags("default-purple", "color: hsl(262 83% 58%);", "color: hsla(250, 90%, 60%, .5);",
                         "--primary: oklch(0.55 0.22 285);", "--primary: 262.1 83.3% 57.8%;")
        self.assertClean("default-purple", "color: hsl(210 40% 20%);", "color: hsl(260 8% 40%);",
                         "--line: oklch(0.9 0.01 285);", "--ratio: 250 100;")

    def test_default_font(self):
        self.assertFlags("default-font", 'font-family: "Inter", sans-serif;', "--font-display: 'Instrument Serif', serif;",
                         'import { Space_Grotesk } from "next/font/google";')
        self.assertClean("default-font", 'font-family: "Inter Tight", sans-serif;', "font-family: Overpass, Inter;",
                         "<p>Inter-office mail</p>")

    def test_starter_tokens(self):
        self.assertFlags("starter-tokens", "--accent: #2b2d2e;", 'accent: "#2b2d2e",')
        self.assertClean("starter-tokens", "--accent: #0f4c45;", "color: #2b2d2e;")

    def test_side_stripe(self):
        self.assertFlags("side-stripe", "border-left: 4px solid var(--accent);", '<div class="border-l-4">')
        self.assertClean("side-stripe", "border-left: 1px solid var(--line);", '<div class="border-l">')

    def test_hover_lift(self):
        self.assertFlags("hover-lift", '<a class="hover:-translate-y-1">', '<a class="hover:scale-105">',
                         ".card:hover { transform: translateY(-4px); }")
        self.assertClean("hover-lift", '<a class="hover:bg-surface-2">', '<a class="-translate-y-1">')

    def test_fake_window(self):
        self.assertFlags("fake-window", ".dot { background: #ff5f57; }")
        self.assertClean("fake-window", ".dot { background: #ff5f00; }")

    def test_glass_glow(self):
        self.assertFlags("glass-glow", '<div class="backdrop-blur-md">', "box-shadow: 0 0 40px #fff;",
                         '<div class="shadow-violet-500/50">')
        self.assertClean("glass-glow", "box-shadow: 0 0 0 2px var(--focus);", '<div class="shadow-sm">')

    def test_heavy_shadow(self):
        self.assertFlags("heavy-shadow", '<div class="shadow-lg">', '<div class="md:shadow-2xl">')
        self.assertFlags("heavy-shadow", "box-shadow: 0 20px 40px rgb(0 0 0 / 0.1);",
                         "box-shadow: 0 1px 2px #0001, 0 12px 32px -4px #0002;")
        self.assertClean("heavy-shadow", '<div class="shadow-sm">', '<div class="shadow-float">',
                         "box-shadow: 0 1px 3px #0002;", "--shadow-float: 0 8px 24px #0002;", "box-shadow: var(--shadow-float);")

    def test_big_radius(self):
        self.assertFlags("big-radius", '<div class="rounded-2xl">', "border-radius: 28px;")
        self.assertClean("big-radius", '<div class="rounded-md">', '<div class="rounded-xl">', "border-radius: 999px;")

    def test_emoji(self):
        self.assertFlags("emoji-in-ui", "<h1>Launch 🚀</h1>", "<span>AI ✨</span>", "<td>✅ Done</td>")
        self.assertClean("emoji-in-ui", "<td>✓ Done</td>", "<kbd>⌘K</kbd>", "<span>→</span>")

    def test_greeting(self):
        self.assertFlags("greeting", "<h1>Welcome back, David!</h1>")
        self.assertClean("greeting", "<h1>My week</h1>")

    def test_filler_copy(self):
        self.assertFlags("filler-copy", "<p>Supercharge your workflow</p>", "<p>A seamless, all-in-one hub</p>",
                         "<p>Your team is crushing it</p>", "<p>Not just a calendar. It's a system.</p>")
        self.assertClean("filler-copy", "<p>Not just on weekdays</p>", "<p>Payroll for 40-person agencies</p>", "const elevated = true;")

    def test_generic_cta(self):
        self.assertFlags("generic-cta", "<button>Submit</button>", "<a> Learn more </a>",
                         'label: "Click here"')
        self.assertClean("generic-cta", "<button>Export CSV</button>", '<button type="submit">Save</button>')

    def test_hype_badge(self):
        self.assertFlags("hype-badge", "<span>NEW</span>", "<span> PRO </span>")
        self.assertClean("hype-badge", 'if (status === "NEW") {', "<span>New issue</span>")

    def test_icon_circle(self):
        self.assertFlags("icon-circle",
                         '<div class="flex h-10 w-10 items-center justify-center rounded-full bg-emerald-100">')
        self.assertClean("icon-circle",
                         '<div class="flex h-10 w-10 items-center justify-center rounded-full bg-gray-100">',
                         '<img class="rounded-full h-8 w-8">')

    def test_attention_animation(self):
        self.assertFlags("attention-animation", '<span class="animate-ping">', '<b class="animate-bounce">')
        self.assertClean("attention-animation", '<div class="animate-pulse">')

    def test_off_scale_spacing(self):
        self.assertFlags("off-scale-spacing", '<div class="p-[13px]">', "margin: 10px;",
                         "padding: 26px 30px;")
        self.assertClean("off-scale-spacing", '<div class="p-[16px]">', "padding: 12px 24px;",
                         "border: 1px solid;", "gap: 2px;", "padding: var(--space-4);")

    def test_pure_black(self):
        self.assertFlags("pure-black", "body { background: #000; }", '<div class="bg-black">')
        self.assertClean("pure-black", '<div class="bg-black/50">', "color: #000;")

    def test_focus_removed(self):
        self.assertIn("focus-removed", rules_in("button:focus { outline: none; }"))
        self.assertIn("focus-removed", rules_in('<button class="focus:outline-none">'))
        with_replacement = "button:focus { outline: none; }\nbutton:focus-visible { outline: 2px solid; }"
        self.assertNotIn("focus-removed", rules_in(with_replacement))


class ReactNative(unittest.TestCase):
    def test_style_props(self):
        flagged = {
            "gradient": '<LinearGradient colors={["#fff", "#eee"]}>',
            "heavy-shadow": "card: { elevation: 12 },",
            "pure-black": 'screen: { backgroundColor: "#000" },',
            "off-scale-spacing": "row: { paddingHorizontal: 22, flex: 1 },",
            "font-scaling-off": "<Text allowFontScaling={false}>",
        }
        for rule, sample in flagged.items():
            with self.subTest(rule=rule):
                self.assertIn(rule, rules_in(sample, "App.tsx"))

    def test_acceptable_styles(self):
        for sample in ("card: { elevation: 4 },", "const peak = { elevation: 1240 };",
                       "row: { paddingHorizontal: 16, marginTop: -8 },", "gap: space.md,",
                       "row: { padding: 12.5 * scale },",
                       'screen: { backgroundColor: "#0f1112" },', "<Text allowFontScaling>"):
            with self.subTest(sample=sample):
                self.assertEqual(rules_in(sample, "App.tsx"), set())


class Suppression(unittest.TestCase):
    def test_ignore_all_on_line(self):
        self.assertEqual(rules_in('<div class="shadow-lg bg-indigo-600"> <!-- anti-generic-ui: ignore -->'), set())

    def test_ignore_one_rule(self):
        found = rules_in('<div class="shadow-lg bg-indigo-600"> <!-- anti-generic-ui: ignore heavy-shadow -->')
        self.assertEqual(found, {"default-purple"})

    def test_ignore_several_rules(self):
        line = '<div class="shadow-lg bg-indigo-600"> {/* anti-generic-ui: ignore heavy-shadow, default-purple */}'
        self.assertEqual(rules_in(line), set())

    def test_ignore_file(self):
        self.assertEqual(rules_in("/* anti-generic-ui: ignore-file */\n.a { background: #000; }"), set())


class ProjectRules(unittest.TestCase):
    def project(self, text):
        stats = scan_tells.ProjectStats()
        scan_tells.scan_text(text, "a.css", stats)
        return {finding.rule for finding in scan_tells.project_findings(stats)}

    def test_color_sprawl(self):
        colors = "".join(f".c{i} {{ color: #{i:02d}{i:02d}{i:02d}; }}\n" for i in range(13))
        self.assertIn("color-sprawl", self.project(colors))

    def test_token_definitions_are_not_sprawl(self):
        tokens = "".join(f"  --c{i}: #{i:02d}{i:02d}{i:02d};\n" for i in range(20))
        self.assertNotIn("color-sprawl", self.project(":root {\n" + tokens + "}"))

    def test_color_functions_count_as_colors(self):
        colors = "".join(f".c{i} {{ color: oklch(0.{i + 10} 0.1 20); }}\n" for i in range(13))
        self.assertIn("color-sprawl", self.project(colors))

    def test_default_editorial(self):
        cream = ":root {\n  --bg: #f5efe6;\n"
        self.assertIn("default-editorial", self.project(cream + '  --font-display: "Fraunces", serif;\n}'))
        self.assertIn("default-editorial", self.project(cream + "  --accent: #b5562b;\n}"))
        self.assertIn("default-editorial", self.project('body { background: #faf6ee; }\nh1 { font-family: "Playfair Display"; }'))
        self.assertNotIn("default-editorial", self.project(cream + "  --accent: #0f4c45;\n}"))
        self.assertNotIn("default-editorial", self.project(':root {\n  --bg: #eef1ea;\n  --font-display: "Fraunces", serif;\n}'))

    def test_font_size_sprawl(self):
        sizes = "".join(f".t{i} {{ font-size: {10 + i}px; }}\n" for i in range(9))
        self.assertIn("font-size-sprawl", self.project(sizes))

    def test_radius_sprawl(self):
        radii = "".join(f".r{i} {{ border-radius: {i + 1}px; }}\n" for i in range(5))
        self.assertIn("radius-sprawl", self.project(radii))

    def test_reduced_motion(self):
        self.assertIn("no-reduced-motion", self.project("@keyframes spin { to { rotate: 1turn; } }"))
        handled = "@keyframes spin {}\n@media (prefers-reduced-motion: reduce) { * { animation: none; } }"
        self.assertNotIn("no-reduced-motion", self.project(handled))

    def test_react_native_sprawl(self):
        sizes = "".join(f"t{i}: {{ fontSize: {10 + i}, borderRadius: {i + 1} }},\n" for i in range(9))
        self.assertTrue({"font-size-sprawl", "radius-sprawl"} <= self.project(sizes))
        pills = "".join(f"p{i}: {{ borderRadius: {900 + i} }},\n" for i in range(9))
        self.assertNotIn("radius-sprawl", self.project(pills))

    def test_react_native_reduced_motion(self):
        animated = "Animated.timing(x, { toValue: 1 }).start();"
        self.assertIn("no-reduced-motion", self.project(animated))
        self.assertNotIn("no-reduced-motion", self.project("AccessibilityInfo.isReduceMotionEnabled();\n" + animated))


class Fixtures(unittest.TestCase):
    def test_generic_fixture_is_flagged_broadly(self):
        found = {f.rule for f in scan_tells.scan_paths([os.path.join(FIXTURES, "generic.html")])}
        expected = {
            "gradient", "gradient-text", "default-purple", "glass-glow", "heavy-shadow", "big-radius",
            "emoji-in-ui", "greeting", "filler-copy", "generic-cta", "hype-badge", "icon-circle",
            "attention-animation", "off-scale-spacing", "pure-black", "focus-removed",
            "color-sprawl", "hue-sprawl", "font-size-sprawl", "no-reduced-motion",
        }
        self.assertEqual(expected - found, set())

    def test_clean_fixture_has_no_warnings(self):
        findings = scan_tells.scan_paths([os.path.join(FIXTURES, "clean.html")])
        self.assertEqual([f for f in findings if f.severity != "info"], [])

    def test_generic_native_fixture_is_flagged(self):
        found = {f.rule for f in scan_tells.scan_paths([os.path.join(FIXTURES, "generic-native.tsx")])}
        expected = {
            "gradient", "default-purple", "heavy-shadow", "emoji-in-ui", "greeting", "generic-cta",
            "off-scale-spacing", "pure-black", "font-scaling-off", "no-reduced-motion",
        }
        self.assertEqual(expected - found, set())

    def test_clean_native_fixture_is_clean(self):
        self.assertEqual(scan_tells.scan_paths([os.path.join(FIXTURES, "clean-native.tsx")]), [])

    def test_bundled_tokens_only_report_themselves(self):
        for name in ("tokens.css", "tokens.native.ts"):
            with self.subTest(name=name):
                findings = scan_tells.scan_paths([os.path.join(SKILL, "assets", name)])
                self.assertEqual([f.rule for f in findings], ["starter-tokens"])


class Cli(unittest.TestCase):
    def run_cli(self, *args):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = scan_tells.main(list(args))
        return code, buffer.getvalue()

    def test_exit_code_on_errors(self):
        code, output = self.run_cli(os.path.join(FIXTURES, "generic.html"))
        self.assertEqual(code, 1)
        self.assertIn("gradient-text", output)

    def test_exit_code_clean(self):
        code, _ = self.run_cli(os.path.join(FIXTURES, "clean.html"))
        self.assertEqual(code, 0)

    def test_fail_on_never(self):
        code, _ = self.run_cli(os.path.join(FIXTURES, "generic.html"), "--fail-on", "never")
        self.assertEqual(code, 0)

    def test_ignore_rules(self):
        fixture = os.path.join(FIXTURES, "generic.html")
        code, output = self.run_cli(fixture, "--ignore", "gradient-text,focus-removed,hue-sprawl", "--json")
        found = {item["rule"] for item in json.loads(output)}
        self.assertEqual(code, 0)
        self.assertFalse(found & {"gradient-text", "focus-removed", "hue-sprawl"})
        self.assertIn("gradient", found)

    def test_unknown_ignored_rule_is_rejected(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.run_cli(FIXTURES, "--ignore", "emojis")

    def test_json_output(self):
        _, output = self.run_cli(os.path.join(FIXTURES, "generic.html"), "--json", "--min-severity", "error")
        data = json.loads(output)
        self.assertTrue(data)
        self.assertTrue(all(item["severity"] == "error" for item in data))
        self.assertTrue({"rule", "path", "line", "message", "ref"} <= set(data[0]))

    def test_directory_scan_skips_node_modules(self):
        files = list(scan_tells.iter_files([ROOT]))
        self.assertFalse(any("node_modules" in path for path in files))
        self.assertTrue(any(path.endswith("generic.html") for path in files))

    def test_list_rules(self):
        code, output = self.run_cli("--list-rules")
        self.assertEqual(code, 0)
        self.assertIn("focus-removed", output)
        self.assertIn("color-sprawl", output)


def contrast(first, second):
    def luminance(value):
        parts = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        red, green, blue = [p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts]
        return 0.2126 * red + 0.7152 * green + 0.0722 * blue
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


class Palettes(unittest.TestCase):
    """The catalog must be readable, and must not drift back into one look."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(SKILL, "references", "directions.md"), encoding="utf-8") as handle:
            blocks = re.findall(r"^### ([^\n]+)\n.*?```css\n(.*?)```", handle.read(), re.S | re.M)
        cls.palettes = {name: dict(re.findall(r"--([\w-]+): (#[0-9a-f]{6})", block)) for name, block in blocks}
        with open(os.path.join(SKILL, "assets", "tokens.css"), encoding="utf-8") as handle:
            light, dark = handle.read().split("prefers-color-scheme: dark")
        for name, block in (("starter light", light), ("starter dark", dark)):
            cls.palettes[name] = dict(re.findall(r"--([\w-]+): (#[0-9a-f]{6})", block))

    def test_text_is_readable(self):
        self.assertEqual(len(self.palettes), 10)
        for name, colors in self.palettes.items():
            pairs = [("accent-text", "accent")]
            pairs += [(text, ground) for ground in ("bg", "surface", "surface-2")
                      for text in ("text", "text-2", "ok", "warn", "bad")]
            for text, ground in pairs:
                if text in colors and ground in colors:
                    with self.subTest(palette=name, text=text, ground=ground):
                        self.assertGreaterEqual(contrast(colors[text], colors[ground]), 4.5)

    def test_catalog_is_not_a_house_look(self):
        for name, colors in self.palettes.items():
            css = "".join(f"--{key}: {value};\n" for key, value in colors.items())
            stats = scan_tells.ProjectStats()
            rules = {f.rule for f in scan_tells.scan_text(css, "a.css", stats)}
            with self.subTest(palette=name):
                self.assertFalse(stats.cream_page or stats.clay_accent or "default-purple" in rules)


def headings(path):
    """GitHub's anchor for every heading in a skill file."""
    with open(os.path.join(SKILL, path), encoding="utf-8") as handle:
        lines = re.findall(r"^#+ (.+)$", handle.read(), re.M)
    return {re.sub(r"[^\w\- ]", "", line.lower()).replace(" ", "-") for line in lines}


def skill_pages():
    yield "SKILL.md"
    for folder in ("playbooks", "checklists", "references", os.path.join("references", "patterns")):
        for name in sorted(os.listdir(os.path.join(SKILL, folder))):
            if name.endswith(".md"):
                yield os.path.join(folder, name)


class References(unittest.TestCase):
    def test_every_rule_points_to_an_existing_reference(self):
        refs = {rule.ref for rule in scan_tells.RULES + [scan_tells.FOCUS_REMOVED]}
        refs |= {ref for _, ref in scan_tells.PROJECT_RULES.values()}
        for ref in refs:
            with self.subTest(ref=ref):
                path, _, anchor = ref.partition("#")
                self.assertTrue(os.path.isfile(os.path.join(SKILL, path)))
                if anchor:
                    self.assertIn(anchor, headings(path))

    def test_every_rule_is_listed_in_tells_md(self):
        with open(os.path.join(SKILL, "checklists", "tells.md"), encoding="utf-8") as handle:
            tells = handle.read()
        ids = [rule.id for rule in scan_tells.RULES + [scan_tells.FOCUS_REMOVED]] + list(scan_tells.PROJECT_RULES)
        for rule_id in ids:
            with self.subTest(rule=rule_id):
                self.assertIn(f"`{rule_id}`", tells)

    def test_every_audit_rule_is_listed_in_tells_md(self):
        with open(os.path.join(SKILL, "scripts", "audit_page.js"), encoding="utf-8") as handle:
            ids = set(re.findall(r'\badd\("([\w-]+)"', handle.read()))
        with open(os.path.join(SKILL, "checklists", "tells.md"), encoding="utf-8") as handle:
            tells = handle.read()
        self.assertTrue(ids)
        for rule_id in ids:
            with self.subTest(rule=rule_id):
                self.assertIn(f"`{rule_id}`", tells)

    def test_app_type_flags_are_real_rules(self):
        with open(os.path.join(SKILL, "references", "app-types.md"), encoding="utf-8") as handle:
            flags = re.findall(r"--ignore ([\w,-]+)", handle.read())
        ids = {rule.id for rule in scan_tells.RULES + [scan_tells.FOCUS_REMOVED]} | set(scan_tells.PROJECT_RULES)
        self.assertTrue(flags)
        for flag in flags:
            self.assertEqual(set(flag.split(",")) - ids, set())

    def test_frontmatter_follows_the_agent_skills_format(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as handle:
            block = handle.read().split("---\n")[1]
        fields = dict(line.split(": ", 1) for line in block.splitlines())
        self.assertEqual(fields["name"], os.path.basename(SKILL))
        self.assertLessEqual(len(fields["description"]), 1024)
        self.assertLessEqual(len(fields["compatibility"]), 500)
        self.assertLessEqual(set(fields), {"name", "description", "license", "compatibility", "metadata", "allowed-tools"})
        for name, value in fields.items():
            with self.subTest(field=name):
                # In unquoted YAML these end the value, and strict agents then skip the whole skill.
                self.assertNotIn(": ", value)
                self.assertNotIn(" #", value)
                self.assertNotIn(value[0], "\"'[]{}>|*&!%@`#")

    def test_links_between_pages_resolve(self):
        for page in skill_pages():
            with open(os.path.join(SKILL, page), encoding="utf-8") as handle:
                links = set(re.findall(r"`((?:\.\./)*[\w./-]+\.(?:md|css|native\.ts|py|js))`", handle.read()))
            for link in links - {"tailwind.config.js"}:
                with self.subTest(page=page, link=link):
                    # Links are relative to the skill's folder or to the page itself.
                    bases = (SKILL, os.path.join(SKILL, os.path.dirname(page)))
                    self.assertTrue(any(os.path.isfile(os.path.join(base, link)) for base in bases))

    def test_every_page_is_reachable_from_skill_md(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as handle:
            text = handle.read()
        for page in skill_pages():
            if page != "SKILL.md":
                with self.subTest(page=page):
                    self.assertIn("`" + page.replace(os.sep, "/") + "`", text)


if __name__ == "__main__":
    unittest.main()
