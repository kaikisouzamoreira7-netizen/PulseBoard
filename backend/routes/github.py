from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Project
from ..schemas.project import ProjectRead, SyncRequest
from ..services.github_service import GitHubError, GitHubService, parse_github_datetime
from ..services.health_score import calculate_health_score

router = APIRouter(prefix="/github", tags=["github"])


@router.get("/{username}/profile")
def profile(username: str):
    service = GitHubService()
    try:
        user = service.get_user(username.strip())
        return {
            "login": user["login"],
            "name": user.get("name"),
            "avatar_url": user["avatar_url"],
            "html_url": user["html_url"],
            "bio": user.get("bio"),
            "public_repos": user.get("public_repos", 0),
            "followers": user.get("followers", 0),
            "following": user.get("following", 0),
        }
    except GitHubError as exc:
        raise HTTPException(502, detail=str(exc))
    finally:
        service.close()


@router.post("/sync", response_model=list[ProjectRead])
def sync(username: SyncRequest, db: Session = Depends(get_db)):
    username_value = username.username.strip()
    if not username_value:
        raise HTTPException(400, detail="Informe um usuário do GitHub.")

    service = GitHubService()
    try:
        _, repos = service.get_profile_and_repositories(username_value)
    except GitHubError as exc:
        raise HTTPException(502, detail=str(exc))
    finally:
        service.close()

    incoming_ids = set()
    for repo in repos:
        if repo.get("fork"):
            continue
        github_id = repo["id"]
        incoming_ids.add(github_id)
        pushed_at = parse_github_datetime(repo.get("pushed_at"))
        project = db.scalar(select(Project).where(Project.github_id == github_id))
        if project is None:
            project = Project(github_id=github_id, name=repo["name"], full_name=repo["full_name"], url=repo["html_url"])
            db.add(project)
        project.name = repo["name"]
        project.full_name = repo["full_name"]
        project.description = repo.get("description") or "Sem descrição"
        project.url = repo["html_url"]
        project.language = repo.get("language")
        project.stars = repo.get("stargazers_count", 0)
        project.forks = repo.get("forks_count", 0)
        project.open_issues = repo.get("open_issues_count", 0)
        project.pushed_at = pushed_at
        project.health_score = calculate_health_score(project.stars, project.forks, project.open_issues, pushed_at)
        project.synced_at = datetime.utcnow()

    if incoming_ids:
        db.execute(delete(Project).where(Project.github_id.not_in(incoming_ids)))
    else:
        db.execute(delete(Project))
    db.commit()
    return db.scalars(select(Project).order_by(Project.stars.desc(), Project.name)).all()
