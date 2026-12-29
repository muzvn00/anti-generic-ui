# Contributing

Pull requests are welcome, especially new "AI tells".

For a tell a pattern can catch:

1. Add a `Rule` to `skills/anti-generic-ui/scripts/scan_tells.py` with a message that says the fix and a `ref` to the reference section.
2. Add positive and negative examples to `tests/test_scan_tells.py`.
3. Add the tell with its rule id to `skills/anti-generic-ui/checklists/tells.md`.

For a tell that shows only in the rendered page, add it to `skills/anti-generic-ui/scripts/audit_page.js`, make `tests/fixtures/rendered-generic.html` trigger it, and list it in `tells.md`.

New pages in the skill must be linked from `SKILL.md`; a test checks it.

For a tell that needs judgment, add it to `checklists/tells.md` and the relevant reference file, and say where you keep seeing it.

Before you open a pull request, run:

```bash
python -m unittest discover -s tests -v
```

The page audit tests are skipped without Chrome or Chromium.
