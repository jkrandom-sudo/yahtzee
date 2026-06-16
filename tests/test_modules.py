import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import score as score_mod  # noqa: E402
import settings as settings_mod  # noqa: E402
from i18n import t, STRINGS  # noqa: E402
from sound import Sound  # noqa: E402


class TestSettings(unittest.TestCase):
    def test_load_defaults(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.json"
            s = settings_mod.load(p)
            self.assertEqual(s["lang"], "zh")
            self.assertTrue(s["sound"])
            self.assertTrue(s["hint"])

    def test_save_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.json"
            settings_mod.save({"lang": "en", "sound": False, "volume": 2, "hint": False}, p)
            s = settings_mod.load(p)
            self.assertEqual(s["lang"], "en")
            self.assertFalse(s["sound"])
            self.assertFalse(s["hint"])

    def test_corrupt_returns_defaults(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            p.write_text("not json")
            s = settings_mod.load(p)
            self.assertEqual(s["lang"], "zh")

    def test_cycle_lang_volume(self):
        self.assertEqual(settings_mod.cycle_lang("zh"), "en")
        self.assertEqual(settings_mod.cycle_lang("en"), "zh")
        self.assertEqual(settings_mod.cycle_volume(0), 1)
        self.assertEqual(settings_mod.cycle_volume(3), 0)


class TestScore(unittest.TestCase):
    def test_load_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(score_mod.load(Path(d) / "no.json"), [])

    def test_add_score_truncates(self):
        scores = []
        for i in range(15):
            scores = score_mod.add_score(scores, {"name": f"p{i}", "score": i})
        self.assertEqual(len(scores), score_mod.MAX_ENTRIES)
        self.assertEqual(scores[0]["score"], 14)

    def test_save_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.json"
            data = [{"name": "A", "score": 100}]
            score_mod.save(data, p)
            self.assertEqual(score_mod.load(p), data)


class TestI18n(unittest.TestCase):
    def test_basic_lookup(self):
        self.assertIn("退出", t("zh", "menu_quit"))
        self.assertIn("Quit", t("en", "menu_quit"))

    def test_unknown_lang_falls_back(self):
        self.assertEqual(t("xx", "menu_quit"), "Q) Quit")

    def test_unknown_key_returns_key(self):
        self.assertEqual(t("zh", "no_such"), "no_such")

    def test_format_kwargs(self):
        out = t("en", "round_start", turn=5)
        self.assertIn("5", out)

    def test_keys_match(self):
        self.assertEqual(set(STRINGS["zh"].keys()), set(STRINGS["en"].keys()))

    def test_category_names_complete(self):
        from scorecard import CATEGORIES
        for c in CATEGORIES:
            self.assertIn(c, STRINGS["zh"]["category_names"])
            self.assertIn(c, STRINGS["en"]["category_names"])


class TestSound(unittest.TestCase):
    def test_disabled_silent(self):
        buf = io.StringIO()
        s = Sound(enabled=False, volume=3, output=buf)
        s.yahtzee()
        self.assertEqual(buf.getvalue(), "")

    def test_volume_scales(self):
        buf = io.StringIO()
        s = Sound(enabled=True, volume=2, output=buf)
        s.yahtzee()  # 4 bells * 2
        self.assertEqual(buf.getvalue().count("\a"), 8)


if __name__ == "__main__":
    unittest.main()
