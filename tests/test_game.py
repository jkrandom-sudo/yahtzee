import io
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import game as game_mod  # noqa: E402
import score as score_mod  # noqa: E402
import settings as settings_mod  # noqa: E402


class StackedInput:
    def __init__(self, answers):
        self.answers = list(answers)

    def __call__(self, prompt=""):
        if not self.answers:
            raise EOFError()
        return self.answers.pop(0)


class TestMenuFlow(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.spath = Path(self.tmp.name) / "s.json"
        self.scpath = Path(self.tmp.name) / "sc.json"
        self.patches = [
            patch.object(settings_mod, "DEFAULT_PATH", self.spath),
            patch.object(score_mod, "DEFAULT_PATH", self.scpath),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def test_quit_immediately(self):
        out = io.StringIO()
        game_mod.main_menu(input_func=StackedInput(["q"]), output=out)
        self.assertIn("再见", out.getvalue())

    def test_help_then_quit(self):
        out = io.StringIO()
        game_mod.main_menu(input_func=StackedInput(["h", "", "q"]), output=out)
        self.assertIn("帮助", out.getvalue())

    def test_view_empty_scores(self):
        out = io.StringIO()
        game_mod.main_menu(input_func=StackedInput(["l", "", "q"]), output=out)
        self.assertIn("暂无", out.getvalue())

    def test_settings_toggle_sound_volume_hint(self):
        out = io.StringIO()
        game_mod.main_menu(input_func=StackedInput(["s", "2", "3", "4", "b", "q"]), output=out)
        s = settings_mod.load(self.spath)
        self.assertFalse(s["sound"])
        self.assertEqual(s["volume"], 2)
        self.assertFalse(s["hint"])

    def test_settings_lang(self):
        out = io.StringIO()
        game_mod.main_menu(input_func=StackedInput(["s", "1", "b", "q"]), output=out)
        s = settings_mod.load(self.spath)
        self.assertEqual(s["lang"], "en")

    def test_unknown_choice(self):
        out = io.StringIO()
        game_mod.main_menu(input_func=StackedInput(["z", "q"]), output=out)
        self.assertIn("未知", out.getvalue())


class TestPlayRound(unittest.TestCase):
    def test_quit_in_first_turn(self):
        from sound import Sound
        out = io.StringIO()
        # 'q' on the first action prompt aborts the round
        result = game_mod.play_round(
            settings={"lang": "en", "sound": False, "volume": 0, "hint": True},
            sound=Sound(enabled=False, output=out),
            input_func=StackedInput(["q"]),
            output=out,
            rng=random.Random(0),
        )
        self.assertIsNone(result)

    def test_full_game_completes(self):
        """Drive the round by always rolling once then assigning categories in order."""
        from sound import Sound
        from scorecard import CATEGORIES
        out = io.StringIO()
        # For each of 13 turns: roll once, then write the next unfilled category.
        actions = []
        for c in CATEGORIES:
            actions.append("r")    # roll
            actions.append(c)      # assign that category
        result = game_mod.play_round(
            settings={"lang": "en", "sound": False, "volume": 0, "hint": True},
            sound=Sound(enabled=False, output=out),
            input_func=StackedInput(actions),
            output=out,
            rng=random.Random(1),
        )
        self.assertIsInstance(result, dict)
        self.assertIn("score", result)
        self.assertGreaterEqual(result["score"], 0)
        self.assertIn("Game over", out.getvalue())

    def test_invalid_hold_message(self):
        from sound import Sound
        out = io.StringIO()
        # Roll, then attempt invalid hold "h9", then quit
        result = game_mod.play_round(
            settings={"lang": "en", "sound": False, "volume": 0, "hint": True},
            sound=Sound(enabled=False, output=out),
            input_func=StackedInput(["r", "h9", "q"]),
            output=out,
            rng=random.Random(0),
        )
        self.assertIsNone(result)
        self.assertIn("Invalid hold", out.getvalue())

    def test_ai_hint_before_roll_warns(self):
        from sound import Sound
        out = io.StringIO()
        result = game_mod.play_round(
            settings={"lang": "en", "sound": False, "volume": 0, "hint": True},
            sound=Sound(enabled=False, output=out),
            input_func=StackedInput(["a", "q"]),
            output=out,
            rng=random.Random(0),
        )
        self.assertIsNone(result)
        self.assertIn("Roll first", out.getvalue())


if __name__ == "__main__":
    unittest.main()
