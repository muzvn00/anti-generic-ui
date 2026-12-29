"""Tests for skills/anti-generic-ui/scripts/audit_page.js in headless Chrome.

Skipped when no Chrome or Chromium is installed. CHROME can name the binary.
"""

import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "anti-generic-ui", "scripts", "audit_page.js")
FIXTURES = os.path.join(ROOT, "tests", "fixtures")
CHROME = os.environ.get("CHROME") or next(
    filter(None, map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome"))), None)


@unittest.skipUnless(CHROME, "needs Chrome or Chromium")
class AuditPage(unittest.TestCase):
    def audit(self, fixture):
        with open(os.path.join(FIXTURES, fixture), encoding="utf-8") as handle:
            page = handle.read()
        with open(SCRIPT, encoding="utf-8") as handle:
            script = handle.read()
        runner = ("<script>onload = () => { const result = JSON.stringify(\n" + script +
                  "\n); document.body.innerHTML = '<pre id=result></pre>'; document.body.firstChild.textContent = result; }</script>")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "page.html")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(page.replace("</body>", runner + "</body>"))
            output = subprocess.run(
                [CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--window-size=1280,800",
                 "--user-data-dir=" + os.path.join(folder, "profile"), "--dump-dom", "file://" + path],
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60, check=True).stdout.decode("utf-8")
        return json.loads(html.unescape(re.search(r'<pre id="result">(.*?)</pre>', output, re.S).group(1)))

    def test_generic_page_triggers_every_rule(self):
        with open(SCRIPT, encoding="utf-8") as handle:
            rules = set(re.findall(r'\badd\("([\w-]+)"', handle.read()))
        found = {finding["rule"] for finding in self.audit("rendered-generic.html")["findings"]}
        self.assertEqual(rules - found, set())

    def test_clean_page_has_no_findings(self):
        result = self.audit("rendered-clean.html")
        self.assertEqual(result["findings"], [])
        self.assertEqual(result["facts"]["loudest"][0]["text"], "Roasting Friday")


if __name__ == "__main__":
    unittest.main()
