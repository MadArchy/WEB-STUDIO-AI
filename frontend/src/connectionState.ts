export type ConnectionPhase = 'checking' | 'offline' | 'login' | 'ready';

export function connectionPhase(input: {
  liveOk: boolean;
  authenticated: boolean;
}): ConnectionPhase {
  if (!input.liveOk) return 'offline';
  if (!input.authenticated) return 'login';
  return 'ready';
}
