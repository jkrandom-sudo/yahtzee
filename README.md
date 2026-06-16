# Yahtzee / 快艇骰子

A console **Yahtzee** in pure Python (stdlib only): 13 turns, 5 dice, 3 rolls per turn, 13 categories — squeeze the highest total out of every roll.

一个用 Python 标准库实现的控制台版快艇骰子:13 个回合,每回合最多掷 3 次,把 5 颗骰子填入 13 个类别,总分尽量高。

---

## Features / 功能

- **All 13 standard categories** with classic scoring rules:
  - Upper section (Ones – Sixes) with **+35 bonus** when subtotal reaches 63.
  - Lower: 3-of-a-kind, 4-of-a-kind, Full House (25), Small Straight (30), Large Straight (40), **Yahtzee (50)**, Chance.
  - **Yahtzee bonus** (+100) for each extra five-of-a-kind after the first.
- **AI hint** (`a` in-game) — shows recommended holds and the best open category for the current roll.
- **Bilingual UI** (中文 / English) — switch in Settings.
- **Sound** via terminal bell (roll / score / yahtzee / end), on/off + 0–3 volume.
- **Persistent leaderboard** (`~/.yahtzee_scores.json`), top 10.
- **Persistent settings** (`~/.yahtzee_settings.json`).
- **70 tests** covering dice mechanics, all 13 scoring rules, AI hint logic, persistence, i18n, sound, menu flow.

## Requirements / 环境

- Python 3.9 or newer
- Any terminal — no `curses` needed
- No third-party packages

## Quick Start / 快速开始

```bash
git clone https://github.com/<your-user>/yahtzee.git
cd yahtzee
python3 game.py
```

In the menu:

| Key | Action |
|-----|-----|
| `P` | Play / 开始 |
| `S` | Settings / 设置 |
| `L` | Leaderboard / 排行榜 |
| `H` | Help / 帮助 |
| `Q` | Quit / 退出 |

In a turn:

| Input | Action |
|-----|-----|
| `r` (or Enter) | Roll all unheld dice / 掷骰 |
| `h1` … `h5` | Toggle hold on die *n* / 切换保留 |
| `a` | AI hint (suggest holds + best category) / AI 建议 |
| category name (e.g. `fives`, `large_straight`) | Score this roll into that category / 填入分数 |
| `q` | Abandon current game / 放弃本局 |

Open category keys: `ones twos threes fours fives sixes three_kind four_kind full_house small_straight large_straight yahtzee chance`.

## Game Logic

A turn proceeds:

1. Roll all 5 dice.
2. Optionally hold any subset of dice (`h1`..`h5`).
3. Re-roll up to 2 more times (3 rolls total).
4. Pick an open category and write the score for the current dice into it.

Scoring is computed by `scorecard.score_category(dice, category)`. The Yahtzee bonus rule (post-first 5-of-a-kind) is enforced inside `Scorecard.assign`.

The pure-logic core lives in `dice.py`, `scorecard.py`, `ai.py` — no I/O, no globals, fully unit-testable. `game.py` glues them together with `input_func` / `output` injection so tests drive the game by stacked strings.

## Project Layout

```
yahtzee/
├── game.py              # menu + round loop
├── dice.py              # 5 dice, holds, roll counter
├── scorecard.py         # 13 categories, scoring, bonuses
├── ai.py                # greedy hint helper
├── i18n.py              # zh / en strings
├── sound.py             # terminal-bell sound
├── settings.py          # persistent settings
├── score.py             # persistent leaderboard
├── tests/
│   ├── test_dice.py
│   ├── test_scorecard.py
│   ├── test_ai.py
│   ├── test_modules.py
│   ├── test_game.py
│   └── run_tests.py
├── README.md
└── .gitignore
```

## Running Tests

```bash
python3 -m unittest discover tests/
# or
python3 tests/run_tests.py
```

Expected: `Ran 70 tests`, all passing.

## Settings & Scores Files

- Settings:    `~/.yahtzee_settings.json`
- Leaderboard: `~/.yahtzee_scores.json`

Delete to reset.

## License

MIT — use freely.
