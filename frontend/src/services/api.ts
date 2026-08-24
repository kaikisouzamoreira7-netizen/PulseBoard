import type { Metrics, Profile, Project } from '../types';

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  });
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.detail || `Erro HTTP ${response.status}`);
  }
  return response.json();
}

export const api = {
  health: () => request<{ status: string }>('/health'),
  profile: (username: string) => request<Profile>(`/github/${encodeURIComponent(username)}/profile`),
  sync: (username: string) => request<Project[]>('/github/sync', { method: 'POST', body: JSON.stringify({ username }) }),
  projects: () => request<Project[]>('/projects'),
  metrics: () => request<Metrics>('/metrics'),
  alerts: () => request<Array<{ id: number; project: string; message: string; severity: string }>>('/alerts'),
};
