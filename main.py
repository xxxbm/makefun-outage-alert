"""Three-Word Outage Alert entry: alert plus parenthetical reason.

Form first, as the brief demands: exactly three words of alert,
then the reason in brackets. The Friday deploy meeting its final
boss is the laugh every on-call engineer recognises.
"""
from pathlib import Path

ALERT_WORDS = ("Prod", "Is", "Down")
REASON = "the Friday deploy finally met consequences"

LINE = f"{' '.join(ALERT_WORDS)} ({REASON})"
LIMIT = 140


def pager_worthy(text: str) -> str:
    """Three alert words, one bracketed reason, inside 140 chars."""
    if len(text) > LIMIT:
        raise ValueError(f"alert is {len(text)} chars, limit {LIMIT}")
    head, _, tail = text.partition(" (")
    if len(head.split()) != 3:
        raise ValueError("the alert itself must be exactly three words")
    if not tail.endswith(")"):
        raise ValueError("the reason belongs in parentheses")
    return text


def page_the_team(text: str) -> Path:
    """Write the alert to the judge folder or a local fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            page = folder / "entry.txt"
            page.write_text(text + "\n", encoding="utf-8")
            return page
        except OSError:
            continue
    raise OSError("no writable folder for the outage alert")


if __name__ == "__main__":
    alert = pager_worthy(LINE)
    print(page_the_team(alert))
    print(alert)
