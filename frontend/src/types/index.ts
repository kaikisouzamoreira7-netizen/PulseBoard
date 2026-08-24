export type Project = {
  id: number;
  github_id: number;
  name: string;
  full_name: string;
  description: string;
  url: string;
  language: string | null;
  stars: number;
  forks: number;
  open_issues: number;
  health_score: number;
  pushed_at: string | null;
  synced_at: string;
};

export type Profile = {
  login: string;
  name: string | null;
  avatar_url: string;
  html_url: string;
  bio: string | null;
  public_repos: number;
  followers: number;
  following: number;
};

export type Metrics = {
  total_projects: number;
  total_stars: number;
  total_forks: number;
  open_issues: number;
  average_health: number;
  top_language: string | null;
  languages: Record<string, number>;
};
