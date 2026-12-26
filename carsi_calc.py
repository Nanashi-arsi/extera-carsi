"""Pure calculator logic for the CArsi plugin.

No exteragram SDK imports — safe to unit-test without the SDK installed.
Input lines look like: ``Name: buy 400, sell 800, qty 10``
"""
import re
from dataclasses import dataclass

LINE_RE = re.compile(
    r"^\s*(?P<item>[^:]+?)\s*:\s*buy\s+(?P<buy>\d+(?:\.\d+)?)\s*,"
    r"\s*sell\s+(?P<sell>\d+(?:\.\d+)?)\s*,\s*qty\s+(?P<qty>\d+)\s*$",
    re.IGNORECASE,
)


@dataclass
class Item:
    name: str
    buy: float
    sell: float
    qty: int
    cost: float = 0.0
    revenue: float = 0.0
    profit: float = 0.0
    margin: float = 0.0


def parse_input(text: str) -> list[Item]:
    """Parse multiline reseller input into Items; skip unparseable lines."""
    items: list[Item] = []
    for line in text.splitlines():
        m = LINE_RE.match(line)
        if not m:
            continue
        buy = float(m.group("buy"))
        sell = float(m.group("sell"))
        qty = int(m.group("qty"))
        cost = buy * qty
        revenue = sell * qty
        profit = revenue - cost
        margin = (profit / revenue * 100.0) if revenue else 0.0
        items.append(
            Item(
                name=m.group("item").strip(),
                buy=buy,
                sell=sell,
                qty=qty,
                cost=cost,
                revenue=revenue,
                profit=profit,
                margin=margin,
            )
        )
    return items


def compute_totals(items: list[Item], balance: float = 0.0) -> dict:
    """Aggregate items with balance-derived metrics.

    remaining  = balance - totalCost
    profit     = totalRevenue - totalCost
    final_bal  = balance + profit
    """
    total_cost = sum(i.cost for i in items)
    total_revenue = sum(i.revenue for i in items)
    total_profit = total_revenue - total_cost
    if not items:
        return {
            "balance": balance,
            "total_cost": 0.0,
            "total_revenue": 0.0,
            "total_profit": 0.0,
            "remaining": balance,
            "final_balance": balance,
            "avg_margin": 0.0,
            "best": None,
        }
    avg_margin = sum(i.margin for i in items) / len(items)
    best = max(items, key=lambda i: i.profit)
    remaining = balance - total_cost
    final_balance = balance + total_profit
    return {
        "balance": balance,
        "total_cost": total_cost,
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "remaining": remaining,
        "final_balance": final_balance,
        "avg_margin": avg_margin,
        "best": best,
    }


def format_markdown(items: list[Item], totals: dict) -> str:
    """Render the per-item table plus a balance summary for the BottomSheet."""
    if not items:
        return "_No valid items parsed. Use: Name: buy 400, sell 800, qty 10_"
    lines = [
        "| Item | Buy | Sell | Qty | Cost | Revenue | Profit | Margin |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for i in items:
        lines.append(
            f"| {i.name} | {i.buy} | {i.sell} | {i.qty} | {i.cost:.2f} |"
            f" {i.revenue:.2f} | {i.profit:.2f} | {i.margin:.2f}% |"
        )
    best = totals["best"]
    lines += [
        "",
        "**Summary**",
        f"- Balance: `{totals['balance']:.2f}`",
        f"- Cost: `{totals['total_cost']:.2f}`",
        f"- Revenue: `{totals['total_revenue']:.2f}`",
        f"- Profit: `{totals['total_profit']:.2f}`",
        f"- Remaining: `{totals['remaining']:.2f}`",
        f"- Final balance: `{totals['final_balance']:.2f}`",
        f"- Avg margin: `{totals['avg_margin']:.2f}%`",
        f"- Best item: **{best.name}** (`{best.profit:.2f}`)",
    ]
    return "\n".join(lines)
