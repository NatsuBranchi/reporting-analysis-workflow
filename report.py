"""Reproducible report with no dependencies and entirely synthetic inputs."""
import csv
from collections import Counter
from pathlib import Path
from statistics import median

DATA = Path(__file__).parent / "data"

def read_rows(path, key, required):
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not required <= set(reader.fieldnames or []):
            raise ValueError("Missing required columns")
        rows = list(reader)
    ids = [row[key] for row in rows]
    if not rows or any(not item for item in ids) or len(ids) != len(set(ids)):
        raise ValueError("Missing or duplicate IDs")
    return rows

def number(raw):
    value = int(raw)
    if value < 0:
        raise ValueError("Negative value")
    return value

def report(data=DATA):
    tickets = read_rows(data / "support.csv", "ticket_id", {"ticket_id", "category", "channel", "first_reply_min", "status"})
    products = read_rows(data / "buying.csv", "sku", {"sku", "units_sold_30d", "on_hand"})
    counts = Counter()
    for row in tickets:
        if row["category"] not in {"booking", "cancellation", "faq", "billing"} or row["channel"] not in {"web", "chat", "email"}:
            raise ValueError("Unknown category or channel")
        if row["status"] not in {"resolved", "escalated"}:
            raise ValueError("Unknown status")
        if row["status"] == "escalated":
            counts[row["category"]] += 1
    times = [number(row["first_reply_min"]) for row in tickets]
    lines = ["# Synthetic operations report", "", "Illustrative data only; not business results.", "",
             f"- Tickets: {len(tickets)}", f"- Median first reply: {median(times):g} min",
             f"- Escalations: {sum(counts.values())}/{len(tickets)}", "", "## Escalations by category"]
    lines.extend(f"- {name}: {count}" for name, count in sorted(counts.items()))
    lines.extend(["", "## Inventory review", "", "Flag for review when estimated coverage is under 10 days. No automatic purchase."])
    for row in products:
        sold = number(row["units_sold_30d"])
        stock = number(row["on_hand"])
        if sold and 30 * stock / sold < 10:
            lines.append(f"- {row['sku']}: {30 * stock / sold:.1f} days at the illustrative sales rate")
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    print(report(), end="")
