import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from museum_day.core import demo_input, fmt_hour, grafico_svg, plan
from museum_day.server import PORT
from museum_day.web import I18N, pagina_html

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_totals(self):
        r = plan(demo_input())
        self.assertEqual(r["stats"]["total_ticket"], 52)
        self.assertEqual(r["stats"]["museums_ok"], 3)
        self.assertEqual(r["stats"]["missed"], 0)
        self.assertEqual(fmt_hour(r["stats"]["finish"]), "16:15")
        self.assertEqual(r["stats"]["visit_hours"], 6.5)
        self.assertEqual(r["verdict"], "full")
        self.assertIn("timed_ticket", r["warnings"])

    def test_missed_and_wait(self):
        data = {"start_hour": 8, "museums": [
            {"name": "Late Gallery", "open": 10, "close": 12, "visit_min": 180,
              "travel_min": 0, "ticket": 10, "timed": False}]}
        r = plan(data)
        self.assertEqual(r["stats"]["missed"], 1)
        self.assertEqual(r["stats"]["wait_min"], 120)
        self.assertEqual(r["verdict"], "overpacked")
        self.assertIn("missed_close", r["warnings"])
        self.assertIn("long_wait", r["warnings"])

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("History Museum", grafico_svg())


class TestTrilingual(unittest.TestCase):
    def test_i18n_parity(self):
        en = set(I18N["en"])
        self.assertEqual(set(I18N["pt"]), en)
        self.assertEqual(set(I18N["es"]), en)
        self.assertGreater(len(en), 20)

    def test_page_and_readmes(self):
        self.assertEqual(PORT, 18300)
        page = pagina_html()
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "localStorage", "room", "ara1830-lang"):
            self.assertIn(marker, page)
        # embedded dictionaries parse back
        start = page.index("const I18N = ") + len("const I18N = ")
        embedded = json.loads(page[start:page.index(";\n", start)])
        self.assertEqual(set(embedded), {"en", "pt", "es"})
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)


if __name__ == "__main__":
    unittest.main()
