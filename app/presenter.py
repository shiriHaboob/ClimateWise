"""D owns display logic. The engine alone decides the eligible rows and order."""


def result_cards(rows):
    """Format copies for display. Preserve the full precision for comparisons."""
    return [
        {
            "listing_id": row.listing_id,
            "cost_usd": row.cost_usd,
            "score": row.score,
            "headline": (f"Stay {row.listing_id} | USD {row.cost_usd:.2f} lodging "
                         f"| Resilience {row.score:.1f}/100"),
            "explanation": row.explanation,
            "backups": ", ".join(row.alternatives) or "None selected",
        }
        for row in rows
    ]
