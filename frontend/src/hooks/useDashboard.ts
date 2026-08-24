import { useCallback, useEffect, useState } from 'react';
import { api } from '../services/api';
import type { Metrics, Profile, Project } from '../types';

export function useDashboard() {
  const [username, setUsername] = useState('octocat');
  const [profile, setProfile] = useState<Profile | null>(null);
  const [projects, setProjects] = useState<Project[]>([]);
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const load = useCallback(async (user: string) => {
    setLoading(true); setError('');
    try {
      const [p, synced] = await Promise.all([api.profile(user), api.sync(user)]);
      setProfile(p); setProjects(synced); setMetrics(await api.metrics());
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Não foi possível carregar os dados.');
    } finally { setLoading(false); }
  }, []);

  useEffect(() => { load(username); }, []);

  return { username, setUsername, profile, projects, metrics, loading, error, load };
}
