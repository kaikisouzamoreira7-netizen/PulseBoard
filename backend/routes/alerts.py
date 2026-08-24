from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Project

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("")
def alerts(db: Session = Depends(get_db)):
    projects = db.scalars(select(Project).where(Project.open_issues > 0).order_by(Project.open_issues.desc())).all()
    return [
        {
            "id": project.id,
            "project": project.name,
            "message": f"{project.open_issues} issue(s) aberto(s)",
            "severity": "high" if project.open_issues >= 10 else "medium",
        }
        for project in projects[:10]
    ]
