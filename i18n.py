"""Bilingual strings."""
STRINGS = {
    "zh": {
        "title": "快艇骰子 / Yahtzee",
        "menu_play": "P) 开始游戏",
        "menu_settings": "S) 设置",
        "menu_scores": "L) 排行榜",
        "menu_help": "H) 帮助",
        "menu_quit": "Q) 退出",
        "prompt_choice": "选择> ",
        "settings_title": "── 设置 ──",
        "settings_lang": "1) 语言: {value}",
        "settings_sound": "2) 音效: {value}",
        "settings_volume": "3) 音量: {value}",
        "settings_hint": "4) AI 提示: {value}",
        "settings_back": "B) 返回",
        "scores_title": "── 排行榜 (Top 10) ──",
        "scores_empty": "暂无记录。",
        "scores_row": "{rank:>2}. {name:<10} {score:>5}",
        "help_title": "── 帮助 ──",
        "help_body": (
            "目标:13 个回合内,在 13 个类别中各填入一个分数,总分尽量高。\n"
            "每回合最多掷 3 次。每次掷骰前可选择保留(锁定)某些骰子。\n"
            "上半区(1-6)累加值;若小计 ≥ 63 获得 35 分奖励。\n"
            "下半区:三同(全骰之和)、四同(全骰之和)、葫芦(25)、\n"
            "  小顺(30,任意四连)、大顺(40,五连)、Yahtzee/五同(50)、机会(全骰之和)。\n"
            "再掷出 5 同(已得 50)且填入其他类别可获 +100 奖励。\n"
            "操作:回车掷骰;按 H1..H5 切换保留;按类别名(例如 'fives')填入分数。"
        ),
        "press_enter": "回车继续...",
        "round_start": "── 第 {turn}/13 回合 ──",
        "dice_label": "骰子",
        "held_yes": "保留",
        "held_no": "    ",
        "rolls_left": "剩余掷骰: {n}",
        "prompt_action": ("[r] 掷骰  [h<n>] 保留第 n 颗  [score] 填类别  [a] AI建议  [q] 放弃: "),
        "no_rolls_left": "本回合已无掷骰机会,请选择类别填分。",
        "must_roll_first": "请先掷骰再操作。",
        "hold_invalid": "保留位置无效 (用 h1..h5)。",
        "category_filled": "该类别已被填过,请选其他。",
        "category_unknown": "未知类别。可用:{cats}",
        "scored_in": "已在 {cat} 填入 {pts} 分。",
        "ai_hint": "AI 建议:保留 {holds};若现在结束本回合应填 {cat} 得 {pts} 分。",
        "no_open_cats": "没有空类别可选。",
        "card_title": "── 计分卡 ──",
        "upper_subtotal": "上半区小计: {sub} (奖励 {bonus})",
        "lower_subtotal": "下半区小计: {sub}",
        "yahtzee_bonus": "Yahtzee 附加分: {bonus}",
        "grand_total": "总分: {total}",
        "round_score_line": "{cat:<18} {val:>3}",
        "category_unfilled": "  -",
        "game_over": "游戏结束!最终得分 {score}。",
        "save_name": "输入名字保存(回车跳过): ",
        "category_names": {
            "ones": "一点",
            "twos": "二点",
            "threes": "三点",
            "fours": "四点",
            "fives": "五点",
            "sixes": "六点",
            "three_kind": "三同",
            "four_kind": "四同",
            "full_house": "葫芦",
            "small_straight": "小顺",
            "large_straight": "大顺",
            "yahtzee": "五同(Yahtzee)",
            "chance": "机会",
        },
        "on": "开",
        "off": "关",
        "lang_zh": "中文",
        "lang_en": "English",
        "bye": "再见!",
        "unknown": "未知选择。",
    },
    "en": {
        "title": "Yahtzee",
        "menu_play": "P) Play",
        "menu_settings": "S) Settings",
        "menu_scores": "L) Leaderboard",
        "menu_help": "H) Help",
        "menu_quit": "Q) Quit",
        "prompt_choice": "Choice> ",
        "settings_title": "-- Settings --",
        "settings_lang": "1) Language: {value}",
        "settings_sound": "2) Sound: {value}",
        "settings_volume": "3) Volume: {value}",
        "settings_hint": "4) AI hints: {value}",
        "settings_back": "B) Back",
        "scores_title": "-- Leaderboard (Top 10) --",
        "scores_empty": "No scores yet.",
        "scores_row": "{rank:>2}. {name:<10} {score:>5}",
        "help_title": "-- Help --",
        "help_body": (
            "Goal: across 13 turns, fill all 13 categories, maximizing total score.\n"
            "Each turn allows up to 3 rolls; between rolls you may hold some dice.\n"
            "Upper section (1-6): sum of matching faces; +35 bonus if subtotal >= 63.\n"
            "Lower: three/four-of-a-kind (sum of dice), full house (25),\n"
            "  small straight (30 — any 4 consecutive), large straight (40 — 5 consecutive),\n"
            "  yahtzee 5-of-a-kind (50), chance (sum of dice).\n"
            "Extra yahtzees scored after the first earn +100 bonus.\n"
            "Inputs: r = roll; h1..h5 = toggle hold; type a category name (e.g. 'fives') to score."
        ),
        "press_enter": "Press Enter to continue...",
        "round_start": "-- Turn {turn}/13 --",
        "dice_label": "Dice",
        "held_yes": "HELD",
        "held_no": "    ",
        "rolls_left": "Rolls left: {n}",
        "prompt_action": "[r] roll  [h<n>] hold die n  [score] fill category  [a] AI hint  [q] abandon: ",
        "no_rolls_left": "Out of rolls — pick a category to fill.",
        "must_roll_first": "Roll first.",
        "hold_invalid": "Invalid hold position (use h1..h5).",
        "category_filled": "Category already filled, pick another.",
        "category_unknown": "Unknown category. Available: {cats}",
        "scored_in": "Wrote {pts} into {cat}.",
        "ai_hint": "AI hint: hold {holds}; if you stopped now you'd score {pts} in {cat}.",
        "no_open_cats": "No open categories left.",
        "card_title": "-- Scorecard --",
        "upper_subtotal": "Upper subtotal: {sub} (bonus {bonus})",
        "lower_subtotal": "Lower subtotal: {sub}",
        "yahtzee_bonus": "Yahtzee bonus: {bonus}",
        "grand_total": "Grand total: {total}",
        "round_score_line": "{cat:<18} {val:>3}",
        "category_unfilled": "  -",
        "game_over": "Game over! Final score {score}.",
        "save_name": "Enter name to save (blank to skip): ",
        "category_names": {
            "ones": "Ones",
            "twos": "Twos",
            "threes": "Threes",
            "fours": "Fours",
            "fives": "Fives",
            "sixes": "Sixes",
            "three_kind": "Three of a Kind",
            "four_kind": "Four of a Kind",
            "full_house": "Full House",
            "small_straight": "Small Straight",
            "large_straight": "Large Straight",
            "yahtzee": "Yahtzee",
            "chance": "Chance",
        },
        "on": "On",
        "off": "Off",
        "lang_zh": "Chinese",
        "lang_en": "English",
        "bye": "Bye!",
        "unknown": "Unknown choice.",
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    table = STRINGS.get(lang, STRINGS["en"])
    val = table.get(key, key)
    if isinstance(val, str) and kwargs:
        try:
            return val.format(**kwargs)
        except (KeyError, IndexError):
            return val
    return val
