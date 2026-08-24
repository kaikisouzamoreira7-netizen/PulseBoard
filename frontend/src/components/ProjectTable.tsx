import type { Project } from '../types';

export function ProjectTable({ projects }: { projects: Project[] }) {
  return <div className="table-card"><div className="section-head"><div><h2>Repositórios</h2><p>Projetos públicos sincronizados do GitHub</p></div></div><div className="table-wrap"><table><thead><tr><th>Projeto</th><th>Linguagem</th><th>Stars</th><th>Forks</th><th>Issues</th><th>Saúde</th></tr></thead><tbody>{projects.map(p => <tr key={p.github_id}><td><a href={p.url} target="_blank" rel="noreferrer"><strong>{p.name}</strong></a><span>{p.description}</span></td><td>{p.language || '—'}</td><td>{p.stars}</td><td>{p.forks}</td><td>{p.open_issues}</td><td><span className={`score ${p.health_score >= 70 ? 'good' : p.health_score >= 45 ? 'warn' : 'bad'}`}>{p.health_score}</span></td></tr>)}</tbody></table></div></div>;
}
