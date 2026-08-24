def calculate_health_score(stars: int, forks: int, open_issues: int, pushed_at) -> float:
    score = 50.0
    score += min(stars, 100) * 0.15
    score += min(forks, 50) * 0.25
    score -= min(open_issues, 20) * 1.2
    if pushed_at:
        from datetime import datetime, timezone
        value = pushed_at
        if value.tzinfo is not None:
            now = datetime.now(timezone.utc)
            days = (now - value).days
        else:
            days = (datetime.utcnow() - value).days
        if days <= 7:
            score += 15
        elif days <= 30:
            score += 8
        elif days > 180:
            score -= 15
    return round(max(0, min(100, score)), 1)
