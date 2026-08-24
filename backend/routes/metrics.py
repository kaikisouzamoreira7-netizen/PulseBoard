from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Project

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("")
def metrics(db: Session = Depends(get_db)):
    projects = db.scalars(select(Project)).all()
    total = len(projects)
    stars = sum(p.stars for p in projects)
    forks = sum(p.forks for p in projects)
    issues = sum(p.open_issues for p in projects)
    average_health = round(sum(p.health_score for p in projects) / total, 1) if total else 0
    languages: dict[str, int] = {}
    for project in projects:
        if project.language:
            languages[project.language] = languages.get(project.language, 0) + 1
    top_language = max(languages, key=languages.get) if languages else None
    return {
        "total_projects": total,
        "total_stars": stars,
        "total_forks": forks,
        "open_issues": issues,
        "average_health": average_health,
        "top_language": top_language,
        "languages": languages,
    }
