from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProjectRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    github_id: int
    name: str
    full_name: str
    description: str
    url: str
    language: str | None
    stars: int
    forks: int
    open_issues: int
    health_score: float
    pushed_at: datetime | None
    synced_at: datetime


class SyncRequest(BaseModel):
    username: str
