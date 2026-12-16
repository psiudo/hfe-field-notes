"""A fictional demonstration of what gets lost when we save scores alone."""

from datetime import time

BOARDS = {
    "original": (("Oak", "08:05"), ("Bay", "08:15")),
    "times exchanged": (("Oak", "08:15"), ("Bay", "08:05")),
    "rows exchanged": (("Bay", "08:15"), ("Oak", "08:05")),
}
# Hand-written guesses, in the same A, B, C order for each board.
GUESSES = {
    "original": ("Bay", "Bay", "Bay"),
    "times exchanged": ("Oak", "Bay", "Bay"),
    "rows exchanged": ("Oak", "Bay", "Oak"),
}


def earliest(board):
    if not board:
        raise ValueError("Supply at least one departure")
    times = [(time.fromisoformat(t), name) for name, t in board]
    first = min(t for t, _ in times)
    matches = [name for t, name in times if t == first]
    if len(matches) != 1:
        raise ValueError("Earliest departure is tied")
    return matches[0]


def check(key_before, key_after, before, after):
    """Score a pair. The relation checks equality only."""
    changed = before != after
    return {
        "original_correct": before == key_before,
        "edit_correct": after == key_after,
        "both_correct": before == key_before and after == key_after,
        "answer_changed": changed,
        "relation_held": changed == (key_before != key_after),
    }


def compare(edit):
    key = earliest(BOARDS["original"])
    target = earliest(BOARDS[edit])
    before, after = GUESSES["original"], GUESSES[edit]
    if len(before) != len(after) or not before:
        raise ValueError("Pair guesses from the same respondents")
    return [check(key, target, a, b) for a, b in zip(before, after)]


if __name__ == "__main__":
    for title, board in BOARDS.items():
        print(f"{title:18} {board}   earliest = {earliest(board)}")
    for edit in list(BOARDS)[1:]:
        scores = compare(edit)
        print(f"\n{edit.upper()}")
        for i, row in enumerate(scores):
            changed = "switched" if row["answer_changed"] else "repeated"
            correct = "right" if row["edit_correct"] else "wrong"
            relation = "yes" if row["relation_held"] else "no"
            print(f"{chr(65+i)}  {changed:8}  edit {correct:5}  relation holds? {relation}")
        total = sum(r["edit_correct"] for r in scores)
        paired = sum(r["both_correct"] for r in scores)
        print(f"Edit correct {total}/{len(scores)}   both correct {paired}/{len(scores)}")
