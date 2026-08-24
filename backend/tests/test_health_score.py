from datetime import datetime

from backend.services.health_score import calculate_health_score


def test_health_score_is_bounded():
    score = calculate_health_score(1000, 500, 0, datetime.utcnow())
    assert 0 <= score <= 100
