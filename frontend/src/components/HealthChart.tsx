import type { Project } from '../types';
export function HealthChart({ projects }: { projects: Project[] }) {
  const items = projects.slice(0, 6);
  return <div className="chart-card"><div className="section-head"><div><h2>Saúde dos projetos</h2><p>Score calculado por atividade e sinais do repositório</p></div></div><div className="bars">{items.map(p => <div className="bar-row" key={p.github_id}><span>{p.name}</span><div className="bar"><i style={{ width: `${p.health_score}%` }} /></div><b>{p.health_score}</b></div>)}</div></div>;
}
