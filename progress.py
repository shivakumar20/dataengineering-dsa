"""Run all tests, then update README.md and PROBLEMS.md.

Usage: uv run python progress.py
"""

import re
from collections import Counter, defaultdict
from pathlib import Path

import pytest

ROOT = Path(__file__).parent
START, END = "<!-- progress:start -->", "<!-- progress:end -->"
TRACKS = {"Core track": range(1, 23), "More patterns": range(23, 100)}


class Results:
    """Pytest plugin that collects the outcomes of every problem, by topic."""

    def __init__(self):
        self.topics = defaultdict(lambda: defaultdict(set))

    def pytest_runtest_logreport(self, report):
        if report.when == "call" or report.outcome == "failed":
            path, test = report.nodeid.split("::", 1)
            problem = re.sub(r"\[.*", "", test, flags=re.DOTALL)
            self.topics[Path(path).parent.name][problem].add(report.outcome)

    def solved(self, topic):
        """Return the names of the tests in a topic that passed completely."""
        return {name for name, outcomes in self.topics[topic].items() if outcomes == {"passed"}}


def test_name(function):
    """two_sum -> test_two_sum, HitCounter -> test_hit_counter, LRUCache -> test_lru_cache"""
    words = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", function)
    return "test_" + words.lower()


def update_problem_list(text, solved):
    """Fill in the "Here" column of PROBLEMS.md.

    Return the new text and the number of "[x]" marks per topic. Everything else on a line,
    such as those marks, stays as it is.
    """
    lines, submitted, topic = [], Counter(), None
    for line in text.splitlines():
        if line.startswith("## "):
            topic = line[3:5]
        function = re.match(r"\|[^|]*\|[^|`]*`(\w+)`", line)
        if function:
            cells = line.split("|")
            cells[1] = " ✅ " if test_name(function[1]) in solved else "  "
            submitted[topic] += "x" in cells[-2].lower()
            line = "|".join(cells)
        lines.append(line)
    return "\n".join(lines) + "\n", submitted


def bar(done, total, width=10):
    filled = done * width // total
    return "█" * filled + "░" * (width - filled)


def read_topic_page(topic):
    """Return a topic's title and its priority, which its page gives as "For data engineering: high."."""
    text = (ROOT / "topics" / topic / "README.md").read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ")
    priority = re.search(r"\*\*For data engineering: ([\w ]+)", text)
    return title, priority[1].capitalize() if priority else ""


def build_tables(results, submitted):
    blocks, all_done, all_total = [], 0, 0
    for track, numbers in TRACKS.items():
        rows = []
        for topic in sorted(results.topics):
            if int(topic[:2]) not in numbers:
                continue
            title, priority = read_topic_page(topic)
            done, total = len(results.solved(topic)), len(results.topics[topic])
            all_done += done
            all_total += total
            rows.append(
                {
                    "Topic": f"{topic[:2]}. [{title}](topics/{topic}/)",
                    "Priority": priority,
                    "Progress": bar(done, total),
                    "Solved": f"{done}/{total}",
                    "Submitted online": str(submitted[topic[:2]]),
                }
            )
        if not rows:
            continue
        # Leave out a column that is empty for the whole track: core topics have no priority.
        columns = [name for name in rows[0] if any(row[name] for row in rows)]
        table = [columns, ["---"] * len(columns)] + [[row[name] for name in columns] for row in rows]
        lines = ["| " + " | ".join(cells) + " |" for cells in table]
        blocks.append("\n".join([f"### {track}", "", *lines]))
    total_line = f"**Total: {all_done} of {all_total} solved, {submitted.total()} submitted online**"
    return "\n\n".join([total_line, *blocks])


def main():
    results = Results()
    code = pytest.main(["--tb=no", "--no-header", str(ROOT / "topics")], plugins=[results])
    if code not in (pytest.ExitCode.OK, pytest.ExitCode.TESTS_FAILED):
        raise SystemExit("The tests could not run; nothing was changed.")

    problems = ROOT / "PROBLEMS.md"
    solved = set().union(*(results.solved(topic) for topic in list(results.topics)))
    text, submitted = update_problem_list(problems.read_text(encoding="utf-8"), solved)
    problems.write_text(text, encoding="utf-8")

    readme = ROOT / "README.md"
    before, rest = readme.read_text(encoding="utf-8").split(START)
    after = rest.split(END)[1]
    tables = build_tables(results, submitted)
    readme.write_text(f"{before}{START}\n{tables}\n{END}{after}", encoding="utf-8")
    print(f"\n{tables}")


if __name__ == "__main__":
    main()
