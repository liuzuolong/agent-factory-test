def normalize_labels(labels):
    """Return trimmed, nonempty labels in first-occurrence order."""
    normalized = []
    seen = set()
    for label in labels:
        cleaned = label.strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            normalized.append(cleaned)
    return normalized
