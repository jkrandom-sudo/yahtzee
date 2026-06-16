"""Yahtzee — single-player TUI with AI hints."""
import random
import sys
from pathlib import Path
from typing import Callable, Optional

from dice import Dice
from scorecard import Scorecard, score_category, CATEGORIES, UPPER
from ai import best_category, recommend_holds
from i18n import t
import score as score_mod
import settings as settings_mod
from sound import Sound

X = "✕"  # Unicode × for display


class QuitGame(Exception):
    pass


class QuitRound(Exception):
    pass


def input_or_quit(prompt: str, input_func: Callable[[str], str]) -> str:
    try:
        s = input_func(prompt)
    except (EOFError, KeyboardInterrupt):
        raise QuitGame()
    if s.strip().lower() == "q":
        raise QuitRound()
    return s


def write(output, *parts) -> None:
    for p in parts:
        output.write(str(p))
    output.write("\n")
    output.flush()


def cat_display(cat: str, card: Scorecard, lang: str) -> str:
    """Return a pretty display string for a category line on the scorecard."""
    name = t(lang, "category_names").get(cat, cat)
    val = card.scores.get(cat)
    if val is None:
        return t(lang, "round_score_line", cat=name, val="-")
    return t(lang, "round_score_line", cat=name, val=val)


def show_card(output, card: Scorecard, lang: str) -> None:
    write(output, t(lang, "card_title"))
    for c in UPPER:
        write(output, cat_display(c, card, lang))
    write(output, t(lang, "upper_subtotal", sub=card.upper_subtotal(), bonus=card.upper_bonus()))
    for c in ["three_kind", "four_kind", "full_house", "small_straight", "large_straight"]:
        write(output, cat_display(c, card, lang))
    write(output, cat_display("yahtzee", card, lang))
    if card.yahtzee_bonus:
        write(output, t(lang, "yahtzee_bonus", bonus=card.yahtzee_bonus))
    write(output, cat_display("chance", card, lang))
    write(output, t(lang, "grand_total", total=card.grand_total()))


def show_dice(output, dice: Dice, lang: str) -> None:
    parts = []
    for i, v in enumerate(dice.values):
        marker = t(lang, "held_yes") if dice.held[i] else t(lang, "held_no")
        parts.append(f"  [{i+1}] {v}  {marker}")
    write(output, t(lang, "dice_label") + " ".join(parts))
    write(output, t(lang, "rolls_left", n=dice.MAX_ROLLS - dice.rolls_used))


def play_round(
    settings: dict,
    sound: Sound,
    input_func: Callable[[str], str],
    output,
    rng: Optional[random.Random] = None,
) -> Optional[dict]:
    rng = rng or random.Random()
    lang = settings["lang"]
    dice = Dice(rng=rng)
    card = Scorecard()
    sound.menu()

    while not card.all_filled():
        turn = sum(1 for v in card.scores.values() if v is not None) + 1
        write(output, t(lang, "round_start", turn=turn))
        dice.reset()

        while dice.can_roll():
            show_card(output, card, lang)
            show_dice(output, dice, lang)
            try:
                raw = input_or_quit(t(lang, "prompt_action"), input_func).strip().lower()
            except QuitRound:
                return None

            if raw == "" or raw == "r":
                if not dice.roll():
                    write(output, t(lang, "no_rolls_left"))
                    continue
                sound.roll()
            elif raw.startswith("h") and len(raw) > 1:
                try:
                    idx = int(raw[1:]) - 1
                    if not dice.toggle_hold(idx):
                        write(output, t(lang, "hold_invalid"))
                except ValueError:
                    write(output, t(lang, "hold_invalid"))
            elif raw == "a":
                if dice.rolls_used == 0:
                    write(output, t(lang, "must_roll_first"))
                    continue
                holds = recommend_holds(dice.values)
                cat, pts = best_category(dice.values, card)
                hold_str = ",".join(f"h{i+1}" for i in holds) if holds else "none"
                write(output, t(lang, "ai_hint", holds=hold_str, cat=cat, pts=pts))
            else:
                # Attempt to match a category key
                matched = None
                for c in card.open_categories():
                    if raw == c or raw.replace("-", "_") == c:
                        matched = c
                        break
                if not matched:
                    open_str = ", ".join(card.open_categories())
                    write(output, t(lang, "category_unknown", cats=open_str))
                    write(output, t(lang, "category_filled"))
                    continue
                pts = card.assign(dice.values, matched)
                write(output, t(lang, "scored_in", cat=matched, pts=pts))
                sound.score()
                if matched == "yahtzee" and pts == 50:
                    sound.yahtzee()
                if card.yahtzee_bonus and pts == 100:
                    sound.yahtzee()
                break  # next turn

        else:
            # Mandatory score assignment when out of rolls
            show_dice(output, dice, lang)
            write(output, t(lang, "no_rolls_left"))
            show_card(output, card, lang)
            while True:
                try:
                    raw = input_or_quit(t(lang, "prompt_action"), input_func).strip().lower()
                except QuitRound:
                    return None
                if raw == "a":
                    cat, pts = best_category(dice.values, card)
                    write(output, t(lang, "ai_hint", holds="none", cat=cat, pts=pts))
                    continue
                matched = None
                for c in card.open_categories():
                    if raw == c or raw.replace("-", "_") == c:
                        matched = c
                        break
                if not matched:
                    open_str = ", ".join(card.open_categories())
                    write(output, t(lang, "category_unknown", cats=open_str))
                    continue
                pts = card.assign(dice.values, matched)
                write(output, t(lang, "scored_in", cat=matched, pts=pts))
                sound.score()
                break

    # Game over
    final = card.grand_total()
    sound.end()
    write(output, "")
    show_card(output, card, lang)
    write(output, t(lang, "game_over", score=final))
    return {"won": True, "score": final}


def show_scores(input_func, output, lang: str) -> None:
    scores = score_mod.load()
    write(output, t(lang, "scores_title"))
    if not scores:
        write(output, t(lang, "scores_empty"))
    else:
        for i, e in enumerate(scores, 1):
            write(output, t(lang, "scores_row", rank=i, name=e.get("name", "?"), score=e.get("score", 0)))
    try:
        input_func(t(lang, "press_enter"))
    except (EOFError, KeyboardInterrupt):
        pass


def show_help(input_func, output, lang: str) -> None:
    write(output, t(lang, "help_title"))
    write(output, t(lang, "help_body"))
    try:
        input_func(t(lang, "press_enter"))
    except (EOFError, KeyboardInterrupt):
        pass


def settings_menu(settings: dict, sound: Sound, input_func, output) -> None:
    while True:
        lang = settings["lang"]
        sound_label = t(lang, "on" if settings["sound"] else "off")
        hint_label = t(lang, "on" if settings["hint"] else "off")
        write(output, t(lang, "settings_title"))
        write(output, t(lang, "settings_lang", value=t(lang, "lang_zh") if lang == "zh" else t(lang, "lang_en")))
        write(output, t(lang, "settings_sound", value=sound_label))
        write(output, t(lang, "settings_volume", value=settings["volume"]))
        write(output, t(lang, "settings_hint", value=hint_label))
        write(output, t(lang, "settings_back"))
        try:
            choice = input_func(t(lang, "prompt_choice")).strip().lower()
        except (EOFError, KeyboardInterrupt):
            return
        if choice == "1":
            settings["lang"] = settings_mod.cycle_lang(settings["lang"])
        elif choice == "2":
            settings["sound"] = not settings["sound"]
            sound.enabled = settings["sound"]
        elif choice == "3":
            settings["volume"] = settings_mod.cycle_volume(settings["volume"])
            sound.volume = settings["volume"]
        elif choice == "4":
            settings["hint"] = not settings["hint"]
        elif choice == "b":
            settings_mod.save(settings)
            return
        else:
            write(output, t(lang, "unknown"))


def main_menu(
    input_func: Callable[[str], str] = input,
    output=sys.stdout,
    rng: Optional[random.Random] = None,
) -> None:
    settings = settings_mod.load()
    sound = Sound(enabled=settings["sound"], volume=settings["volume"], output=output)
    rng = rng or random.Random()

    while True:
        lang = settings["lang"]
        write(output, "")
        write(output, t(lang, "title"))
        write(output, t(lang, "menu_play"))
        write(output, t(lang, "menu_settings"))
        write(output, t(lang, "menu_scores"))
        write(output, t(lang, "menu_help"))
        write(output, t(lang, "menu_quit"))
        try:
            choice = input_func(t(lang, "prompt_choice")).strip().lower()
        except (EOFError, KeyboardInterrupt):
            write(output, t(lang, "bye"))
            return
        if choice == "p":
            try:
                result = play_round(settings, sound, input_func, output, rng=rng)
            except QuitGame:
                write(output, t(lang, "bye"))
                return
            if result is not None:
                try:
                    name = input_func(t(lang, "save_name")).strip()
                except (EOFError, KeyboardInterrupt):
                    name = ""
                if name:
                    scores = score_mod.load()
                    entry = {"name": name[:10], **result}
                    scores = score_mod.add_score(scores, entry)
                    score_mod.save(scores)
        elif choice == "s":
            settings_menu(settings, sound, input_func, output)
        elif choice == "l":
            show_scores(input_func, output, lang)
        elif choice == "h":
            show_help(input_func, output, lang)
        elif choice == "q":
            write(output, t(lang, "bye"))
            return
        else:
            write(output, t(lang, "unknown"))


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print()