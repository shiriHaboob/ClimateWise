"""A owns paired evaluation. Each method uses the same original denominator."""

def retention(kept, requested):
    """Count qualifying substitutes as fulfilled, including missing slots in total."""
    if requested <= 0 or not 0 <= kept <= requested:
        raise ValueError("Invalid request counts.")
    return kept / requested
