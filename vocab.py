#!/usr/bin/env python3
"""
Vocabulary Builder — learn, quiz, and track new words.
Usage: python3 vocab.py [learn|quiz|stats|add]
"""

import json
import random
import os
import sys
from datetime import date

DATA_FILE = os.path.join(os.path.dirname(__file__), "progress.json")

WORDS = [
    {
        "word": "ephemeral",
        "pronunciation": "eh-FEM-er-ul",
        "definition": "Lasting for a very short time; transitory.",
        "example": "The ephemeral beauty of cherry blossoms makes them all the more precious.",
        "etymology": "Greek ephemeros — 'lasting a day' (epi + hemera)",
        "synonyms": ["fleeting", "transient", "momentary"],
        "level": 2,
    },
    {
        "word": "sanguine",
        "pronunciation": "SANG-gwin",
        "definition": "Optimistic, especially in a difficult situation.",
        "example": "Despite the setbacks, she remained sanguine about the project's outcome.",
        "etymology": "Latin sanguineus — 'blood-red', from the belief that blood caused optimism",
        "synonyms": ["optimistic", "hopeful", "buoyant"],
        "level": 2,
    },
    {
        "word": "perspicacious",
        "pronunciation": "pur-spi-KAY-shus",
        "definition": "Having a ready insight; shrewd and discerning.",
        "example": "The perspicacious detective noticed the inconsistency others had missed.",
        "etymology": "Latin perspicax — 'sharp-sighted' (per + specere, to look)",
        "synonyms": ["astute", "shrewd", "discerning"],
        "level": 3,
    },
    {
        "word": "loquacious",
        "pronunciation": "loh-KWAY-shus",
        "definition": "Tending to talk a great deal; talkative.",
        "example": "The loquacious tour guide kept the group entertained for hours.",
        "etymology": "Latin loquax — from loqui, 'to speak'",
        "synonyms": ["talkative", "garrulous", "verbose"],
        "level": 1,
    },
    {
        "word": "obfuscate",
        "pronunciation": "OB-fus-kayt",
        "definition": "Make unclear or unintelligible; bewilder or confuse.",
        "example": "The politician tried to obfuscate the issue with technical jargon.",
        "etymology": "Latin obfuscare — 'to darken' (ob + fuscare)",
        "synonyms": ["confuse", "obscure", "muddle"],
        "level": 2,
    },
    {
        "word": "mellifluous",
        "pronunciation": "meh-LIF-loo-us",
        "definition": "Sweet or musical; pleasant to hear.",
        "example": "Her mellifluous voice made even the dry lecture enjoyable.",
        "etymology": "Latin mel 'honey' + fluere 'to flow'",
        "synonyms": ["dulcet", "harmonious", "melodious"],
        "level": 2,
    },
    {
        "word": "insouciant",
        "pronunciation": "in-SOO-see-unt",
        "definition": "Showing a casual lack of concern; indifferent.",
        "example": "He walked into the meeting with an insouciant shrug.",
        "etymology": "French in- 'not' + soucier 'to trouble'",
        "synonyms": ["nonchalant", "carefree", "breezy"],
        "level": 3,
    },
    {
        "word": "verisimilitude",
        "pronunciation": "vair-ih-sih-MIL-ih-tood",
        "definition": "The appearance of being true or real.",
        "example": "The novel's verisimilitude made readers forget it was fiction.",
        "etymology": "Latin verisimilis — 'probable' (verus 'true' + similis 'like')",
        "synonyms": ["realism", "authenticity", "plausibility"],
        "level": 3,
    },
    {
        "word": "equanimity",
        "pronunciation": "ee-kwuh-NIM-ih-tee",
        "definition": "Mental calmness and composure, especially in difficult situations.",
        "example": "She faced the diagnosis with remarkable equanimity.",
        "etymology": "Latin aequanimitas — 'evenness of mind' (aequus + animus)",
        "synonyms": ["composure", "serenity", "aplomb"],
        "level": 2,
    },
    {
        "word": "solipsism",
        "pronunciation": "SOL-ip-siz-um",
        "definition": "The view that the self is all that exists or can be known.",
        "example": "His solipsism made it impossible for him to empathize with others.",
        "etymology": "Latin solus 'alone' + ipse 'self'",
        "synonyms": ["self-absorption", "egocentrism"],
        "level": 3,
    },
    {
        "word": "laconic",
        "pronunciation": "luh-KON-ik",
        "definition": "Using very few words; brief and concise.",
        "example": "His laconic reply — 'No.' — ended the debate instantly.",
        "etymology": "Greek Lakonikos — from Lakonia (Sparta), whose people were known for brevity",
        "synonyms": ["terse", "succinct", "pithy"],
        "level": 1,
    },
    {
        "word": "schadenfreude",
        "pronunciation": "SHAH-den-froy-duh",
        "definition": "Pleasure derived from another's misfortune.",
        "example": "She felt a twinge of schadenfreude when the boastful competitor failed.",
        "etymology": "German Schaden 'harm' + Freude 'joy'",
        "synonyms": ["gloating", "malicious joy"],
        "level": 2,
    },
    {
        "word": "truculent",
        "pronunciation": "TRUK-yoo-lunt",
        "definition": "Eager to argue or fight; aggressively defiant.",
        "example": "The truculent student challenged every point the teacher made.",
        "etymology": "Latin truculentus — from trux 'fierce'",
        "synonyms": ["aggressive", "combative", "belligerent"],
        "level": 2,
    },
    {
        "word": "fugacious",
        "pronunciation": "fyoo-GAY-shus",
        "definition": "Tending to disappear; fleeting.",
        "example": "Youth is fugacious — enjoy it while it lasts.",
        "etymology": "Latin fugax — from fugere 'to flee'",
        "synonyms": ["fleeting", "ephemeral", "evanescent"],
        "level": 3,
    },
    {
        "word": "pellucid",
        "pronunciation": "peh-LOO-sid",
        "definition": "Translucently clear; easily understood.",
        "example": "The professor's pellucid explanation made the complex topic accessible.",
        "etymology": "Latin pellucidus — 'very clear' (per + lucidus 'bright')",
        "synonyms": ["clear", "transparent", "lucid"],
        "level": 3,
    },
    {
        "word": "pulchritudinous",
        "pronunciation": "pul-krih-TOO-dih-nus",
        "definition": "Physically beautiful.",
        "example": "The pulchritudinous landscape left every hiker speechless.",
        "etymology": "Latin pulchritudo — 'beauty' (pulcher 'beautiful')",
        "synonyms": ["beautiful", "gorgeous", "comely"],
        "level": 3,
    },
    {
        "word": "garrulous",
        "pronunciation": "GAIR-uh-lus",
        "definition": "Excessively talkative, especially on trivial matters.",
        "example": "The garrulous neighbor talked for an hour about his garden.",
        "etymology": "Latin garrulus — from garrire 'to chatter'",
        "synonyms": ["talkative", "loquacious", "wordy"],
        "level": 1,
    },
    {
        "word": "ebullient",
        "pronunciation": "ih-BUL-yunt",
        "definition": "Cheerful and full of energy.",
        "example": "Her ebullient personality lit up every room she entered.",
        "etymology": "Latin ebullire — 'to bubble out' (e + bullire 'to boil')",
        "synonyms": ["exuberant", "vivacious", "enthusiastic"],
        "level": 1,
    },
    {
        "word": "sesquipedalian",
        "pronunciation": "ses-kwi-peh-DAY-lee-un",
        "definition": "Given to using long, complicated words.",
        "example": "His sesquipedalian writing style made the essay hard to follow.",
        "etymology": "Latin sesquipedalis — 'a foot and a half long' (sesqui + pes 'foot')",
        "synonyms": ["verbose", "polysyllabic", "long-winded"],
        "level": 3,
    },
    {
        "word": "palimpsest",
        "pronunciation": "PAL-imp-sest",
        "definition": "Something altered but still bearing traces of an earlier form.",
        "example": "The city is a palimpsest of ancient ruins and modern architecture.",
        "etymology": "Greek palimpsestos — 'scraped again' (palin + psaein 'to rub smooth')",
        "synonyms": ["layered record", "overwriting"],
        "level": 3,
    },
]


def load_progress():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return {"seen": {}, "quiz_scores": [], "streak": 0, "last_date": None, "custom_words": []}


def save_progress(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def all_words(progress):
    return WORDS + progress.get("custom_words", [])


def update_streak(progress):
    today = str(date.today())
    last = progress.get("last_date")
    if last == today:
        return
    from datetime import datetime, timedelta
    yesterday = str(date.today() - timedelta(days=1))
    if last == yesterday:
        progress["streak"] = progress.get("streak", 0) + 1
    elif last != today:
        progress["streak"] = 1
    progress["last_date"] = today


# ── colours ──────────────────────────────────────────────────────────────────

RESET  = "\033[0m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
RED    = "\033[91m"
PURPLE = "\033[95m"
BLUE   = "\033[94m"


def c(text, color): return f"{color}{text}{RESET}"
def stars(level): return c("★" * level + "☆" * (3 - level), YELLOW)


def banner():
    print()
    print(c("  ╔══════════════════════════════╗", CYAN))
    print(c("  ║   ", CYAN) + c("📖 Vocabulary Builder", BOLD) + c("      ║", CYAN))
    print(c("  ╚══════════════════════════════╝", CYAN))
    print()


def show_word(entry, mark_seen=True, progress=None):
    w = entry["word"]
    print(f"\n  {c(w.upper(), BOLD + PURPLE)}  {c(entry['pronunciation'], DIM)}  {stars(entry['level'])}")
    print(f"  {c('Definition:', CYAN)} {entry['definition']}")
    print(f"  {c('Example:',    BLUE)} {c(entry['example'], DIM)}")
    print(f"  {c('Synonyms:',   YELLOW)} {', '.join(entry['synonyms'])}")
    print(f"  {c('Etymology:',  GREEN)} {entry['etymology']}")

    if progress is not None and mark_seen:
        seen = progress.setdefault("seen", {})
        seen[w] = seen.get(w, 0) + 1


def learn_mode(progress):
    words = all_words(progress)
    seen = progress.get("seen", {})

    # Prefer unseen words, then least-seen
    unseen = [w for w in words if w["word"] not in seen]
    pool = unseen if unseen else sorted(words, key=lambda w: seen.get(w["word"], 0))

    print(c("\n  ── Learn mode ──", CYAN))
    print(f"  Words learned so far: {c(str(len(seen)), BOLD)}/{len(words)}")
    print("  Press Enter for next word, 'q' to quit.\n")

    for entry in pool:
        show_word(entry, mark_seen=True, progress=progress)
        save_progress(progress)
        try:
            cmd = input(f"\n  {c('[Enter] next', DIM)}  {c('[q] quit', DIM)} › ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if cmd == "q":
            break

    print(c("\n  Session saved. Keep going tomorrow! 🎯\n", GREEN))


def quiz_mode(progress):
    words = all_words(progress)
    if len(words) < 4:
        print(c("  Need at least 4 words to quiz. Add more with 'add'.", RED))
        return

    print(c("\n  ── Quiz mode ──", CYAN))
    print("  Choose the correct definition. Type the number.\n")

    score = 0
    total = min(10, len(words))
    pool  = random.sample(words, total)

    for i, entry in enumerate(pool, 1):
        wrong = random.sample([w for w in words if w["word"] != entry["word"]], 3)
        options = wrong + [entry]
        random.shuffle(options)
        correct_idx = options.index(entry) + 1

        print(f"  {c(f'Q{i}/{total}', DIM)}  {c(entry['word'].upper(), BOLD + PURPLE)}")
        for j, opt in enumerate(options, 1):
            print(f"    {c(str(j), YELLOW)}. {opt['definition']}")

        try:
            ans = input(f"\n  Your answer (1-4) › ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if ans == str(correct_idx):
            print(c("  ✓ Correct!", GREEN))
            score += 1
        else:
            print(c(f"  ✗ Wrong. Correct: {correct_idx}. {entry['definition']}", RED))

        # Show example on wrong answers
        if ans != str(correct_idx):
            print(c(f"    e.g. {entry['example']}", DIM))
        print()

    pct = round(score / total * 100)
    bar = c("█" * (pct // 10), GREEN) + c("░" * (10 - pct // 10), DIM)
    print(f"  Score: {c(f'{score}/{total}', BOLD)}  [{bar}]  {c(f'{pct}%', YELLOW)}")
    progress.setdefault("quiz_scores", []).append({"score": score, "total": total, "date": str(date.today())})
    save_progress(progress)
    print()


def stats_mode(progress):
    words    = all_words(progress)
    seen     = progress.get("seen", {})
    scores   = progress.get("quiz_scores", [])
    streak   = progress.get("streak", 0)
    custom   = len(progress.get("custom_words", []))

    avg_quiz = round(sum(s["score"] / s["total"] * 100 for s in scores) / len(scores)) if scores else 0

    print(c("\n  ── Your stats ──\n", CYAN))
    print(f"  {c('Words in library:', DIM)}  {len(words)}  ({custom} custom)")
    print(f"  {c('Words seen:',       DIM)}  {len(seen)}/{len(words)}")
    print(f"  {c('Quizzes taken:',    DIM)}  {len(scores)}")
    print(f"  {c('Average score:',    DIM)}  {avg_quiz}%")
    print(f"  {c('Current streak:',   DIM)}  {streak} day{'s' if streak != 1 else ''} 🔥")

    if seen:
        top = sorted(seen.items(), key=lambda x: -x[1])[:5]
        print(f"\n  {c('Most reviewed words:', YELLOW)}")
        for word, times in top:
            print(f"    {word}  {c(f'× {times}', DIM)}")
    print()


def add_mode(progress):
    print(c("\n  ── Add a custom word ──", CYAN))
    print("  (Press Ctrl+C to cancel)\n")
    try:
        word  = input("  Word › ").strip().lower()
        if not word:
            return
        defn  = input("  Definition › ").strip()
        ex    = input("  Example sentence › ").strip()
        syns  = input("  Synonyms (comma-separated) › ").strip()
        etym  = input("  Etymology (optional) › ").strip()
        lvl   = input("  Difficulty 1-3 › ").strip()

        entry = {
            "word": word,
            "pronunciation": "",
            "definition": defn,
            "example": ex,
            "etymology": etym or "—",
            "synonyms": [s.strip() for s in syns.split(",") if s.strip()],
            "level": int(lvl) if lvl in ("1", "2", "3") else 2,
        }
        progress.setdefault("custom_words", []).append(entry)
        save_progress(progress)
        print(c(f"\n  '{word}' added to your library!\n", GREEN))
    except (KeyboardInterrupt, EOFError):
        print("\n  Cancelled.\n")


def menu(progress):
    banner()
    streak = progress.get("streak", 0)
    seen   = len(progress.get("seen", {}))
    total  = len(all_words(progress))

    if streak:
        print(f"  🔥 Streak: {c(str(streak), BOLD)} day{'s' if streak != 1 else ''}")
    print(f"  Words seen: {c(f'{seen}/{total}', BOLD)}\n")

    options = {
        "1": ("Learn new words", learn_mode),
        "2": ("Take a quiz",     quiz_mode),
        "3": ("View stats",      stats_mode),
        "4": ("Add a word",      add_mode),
        "q": ("Quit",            None),
    }

    for key, (label, _) in options.items():
        print(f"  {c(key, YELLOW)}  {label}")

    print()
    try:
        choice = input("  › ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        return

    if choice == "q":
        print(c("\n  See you tomorrow! Keep building. 👋\n", CYAN))
        return

    fn = options.get(choice, (None, None))[1]
    if fn:
        fn(progress)
    else:
        print(c("  Unknown option.\n", RED))

    # Loop back to menu unless quit
    if choice != "q":
        menu(progress)


def main():
    progress = load_progress()
    update_streak(progress)
    save_progress(progress)

    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        dispatch = {"learn": learn_mode, "quiz": quiz_mode, "stats": stats_mode, "add": add_mode}
        fn = dispatch.get(cmd)
        if fn:
            banner()
            fn(progress)
        else:
            print(f"Unknown command: {cmd}. Use learn, quiz, stats, or add.")
    else:
        menu(progress)


if __name__ == "__main__":
    main()
