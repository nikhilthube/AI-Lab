"""Find the fewest single-letter changes between two words."""
import argparse
from collections import defaultdict, deque
from pathlib import Path

DEMO_WORDS = frozenset("hit hot dot dog cog log lot lit pit pot pig fig".split())


def normalize(word):
    word = word.strip().lower()
    if not word or not word.isascii() or not word.isalpha():
        raise ValueError("Use words containing only letters a-z.")
    return word


def patterns(word):
    for index in range(len(word)):
        yield word[:index] + "*" + word[index + 1 :]


def shortest_ladder(start, goal, dictionary):
    """Return a shortest path, or None when no valid ladder exists."""
    start, goal = normalize(start), normalize(goal)
    if len(start) != len(goal):
        raise ValueError("Start and target must have the same length.")
    if start == goal:
        return [start]

    buckets = defaultdict(list)
    words = {word.strip().lower() for word in dictionary}
    if goal not in words:
        return None
    for word in sorted(words):
        if len(word) == len(start) and word.isascii() and word.isalpha():
            for pattern in patterns(word):
                buckets[pattern].append(word)

    parents = {start: None}
    queue = deque([start])
    while queue:
        word = queue.popleft()
        if word == goal:
            ladder = []
            while word is not None:
                ladder.append(word)
                word = parents[word]
            return ladder[::-1]

        for pattern in patterns(word):
            # The first BFS visit reaches every word in this bucket at
            # minimum distance, so it never needs to be scanned again.
            for neighbor in buckets.pop(pattern, ()):
                if neighbor not in parents:
                    parents[neighbor] = word
                    queue.append(neighbor)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", nargs="?", default="hit")
    parser.add_argument("target", nargs="?", default="cog")
    parser.add_argument("--words", type=Path, help="UTF-8 file with one word per line")
    args = parser.parse_args()
    try:
        dictionary = (
            args.words.read_text(encoding="utf-8-sig").splitlines()
            if args.words is not None
            else DEMO_WORDS
        )
        ladder = shortest_ladder(args.start, args.target, dictionary)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    if ladder is None:
        print("No ladder found.")
        return 1
    print(" -> ".join(ladder))
    print(f"Changes: {len(ladder) - 1}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
