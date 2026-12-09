import os
from pathlib import Path

ENTRY = (
    "Day 1: Sell one narrow job: 'I answer your Google reviews in your voice - 200 replies, "
    "$150, delivered tomorrow.' Buyers: 30 busy restaurants and car dealers on Google Maps with "
    "200+ unanswered reviews. Your AI agent drafts every reply (reviewer's name, dish or service "
    "mentioned, invitation to return); you approve them in a Google Sheet, then paste them live. "
    "Days 2-3: Message owners on Instagram/Facebook: 'You have 214 unanswered reviews; I drafted "
    "5 free samples here: [link]. All 200 for $150, pay after delivery by Venmo or PayPal.' "
    "Startup cost: $0 (free AI chat tier + Sheets). Days 4-7: Deliver two batches a day, ~45 "
    "minutes checking each; 7 clients x $150 = $1,050, paid same day on delivery, inside the week. "
    "Then upsell a $99/mo weekly-reply plan. No ads, no audience: just review debt owners already feel."
)


def emit():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / "entry.txt"
    dest.write_text(ENTRY, encoding="utf-8")
    dest.chmod(0o644)


if __name__ == "__main__":
    emit()
