import { useCallback, useEffect, useState } from 'react';
import {
  AlertTriangle,
  Bot,
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  Code2,
  Cpu,
  Pause,
  Play,
  RefreshCw,
  RotateCcw,
  ShieldCheck,
} from 'lucide-react';
import { api } from '../api';
import type { GenerationJob } from '../types';

interface Props {
  onOpenInEditor: (slug: string) => void;
  onJobsChanged: () => void;
}

const STATE_LABELS: { key: string; label: string; color: string }[] = [
  { key: 'pending', label: 'Pendiente', color: 'text-slate-300 bg-slate-500/15' },
  { key: 'queued', label: 'En cola', color: 'text-amber-300 bg-amber-500/15' },
  { key: 'generating', label: 'Generando', color: 'text-cyan-300 bg-cyan-500/15' },
  { key: 'compiling', label: 'Compilando', color: 'text-sky-300 bg-sky-500/15' },
  { key: 'validating', label: 'Validando', color: 'text-indigo-300 bg-indigo-500/15' },
  { key: 'available', label: 'Disponible', color: 'text-emerald-300 bg-emerald-500/15' },
  { key: 'error', label: 'Error', color: 'text-rose-300 bg-rose-500/15' },
];

const MODE_LABELS: Record<string, { label: string; badge: string }> = {
  ai_ollama: { label: 'IA Local (Ollama)', badge: 'bg-emerald-500/15 text-emerald-300' },
  programmatic_composition: { label: 'Composición Programática', badge: 'bg-cyan-500/15 text-cyan-200' },
  template_blueprint: { label: 'Plantilla Base', badge: 'bg-slate-500/20 text-slate-300' },
};

export function ProductionView({ onOpenInEditor, onJobsChanged }: Props) {
  const [jobs, setJobs] = useState<GenerationJob[]>([]);
  const [counts, setCounts] = useState<Record<string, number>>({});
  const [paused, setPaused] = useState(false);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [expandedId, setExpandedId] = useState<string | null>(null);

  const loadJobs = useCallback(async () => {
    setLoading(true);
    try {
      const res = await api.listJobs(60);
      setJobs(res.items);
      setCounts(res.counts);
      setPaused(res.paused);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadJobs();
  }, [loadJobs]);

  useEffect(() => {
    const active = jobs.some((job) =>
      ['pending', 'queued', 'generating', 'compiling', 'validating'].includes(job.status)
    );
    if (!active || paused) return;
    const timer = window.setInterval(() => {
      loadJobs();
    }, 2000);
    return () => window.clearInterval(timer);
  }, [jobs, paused, loadJobs]);

  const handlePauseResume = async () => {
    setBusy(true);
    try {
      if (paused) {
        await api.resumeJobs();
      } else {
        await api.pauseJobs();
      }
      await loadJobs();
    } finally {
      setBusy(false);
    }
  };

  const handleProcessQueue = async () => {
    setBusy(true);
    try {
      await api.processJobs(10);
      await loadJobs();
      onJobsChanged();
    } finally {
      setBusy(false);
    }
  };

  const handleRetry = async (jobId: string) => {
    setBusy(true);
    try {
      await api.retryJob(jobId);
      await api.runJob(jobId);
      await loadJobs();
      onJobsChanged();
    } finally {
      setBusy(false);
    }
  };

  const failedJobs = jobs.filter((j) => j.status === 'error');

  const handleRetryAllFailed = async () => {
    setBusy(true);
    try {
      for (const j of failedJobs) {
        await api.retryJob(j.id);
      }
      await api.processJobs(failedJobs.length || 5);
      await loadJobs();
      onJobsChanged();
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="font-mono text-xs uppercase tracking-widest text-cyan-400">
            Motor de Producción · Fase 02
          </p>
          <h1 className="mt-1 font-display text-2xl font-bold tracking-tight text-white sm:text-3xl">
            Administrador de Trabajos de Generación
          </h1>
          <p className="mt-1 text-sm text-slate-400">
            Controla la cola de producción, inspecciona registros y evidencias de validación
            responsive, y gestiona pausas o reintentos sin perder proyectos completados.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={handlePauseResume}
            disabled={busy}
            className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-semibold transition ${
              paused
                ? 'bg-emerald-400 text-slate-950 hover:bg-emerald-300'
                : 'border border-amber-400/30 bg-amber-500/15 text-amber-200 hover:bg-amber-500/25'
            }`}
          >
            {paused ? <Play className="h-3.5 w-3.5" /> : <Pause className="h-3.5 w-3.5" />}
            {paused ? 'Reanudar Cola' : 'Detener / Pausar Cola'}
          </button>

          <button
            type="button"
            onClick={handleProcessQueue}
            disabled={busy || paused || (counts.queued || 0) === 0}
            className="inline-flex items-center gap-1.5 rounded-xl bg-cyan-400 px-3.5 py-2 text-xs font-bold text-slate-950 hover:bg-cyan-300 disabled:opacity-40"
          >
            <Play className="h-3.5 w-3.5" />
            Procesar Cola ({counts.queued || 0})
          </button>

          {failedJobs.length > 0 && (
            <button
              type="button"
              onClick={handleRetryAllFailed}
              disabled={busy}
              className="inline-flex items-center gap-1.5 rounded-xl border border-rose-400/30 bg-rose-500/15 px-3.5 py-2 text-xs font-semibold text-rose-200 hover:bg-rose-500/25"
            >
              <RotateCcw className="h-3.5 w-3.5" /> Reintentar Fallidos ({failedJobs.length})
            </button>
          )}

          <button
            type="button"
            onClick={loadJobs}
            className="rounded-xl border border-white/10 bg-white/5 p-2 text-slate-300 hover:bg-white/10"
            title="Refrescar trabajos"
          >
            <RefreshCw className={`h-4 w-4 ${loading ? 'animate-spin' : ''}`} />
          </button>
        </div>
      </div>

      {/* 7-State Counters */}
      <div className="grid grid-cols-2 gap-2.5 sm:grid-cols-4 lg:grid-cols-7">
        {STATE_LABELS.map((st) => (
          <div
            key={st.key}
            className="glass-panel flex flex-col justify-between rounded-xl p-3"
          >
            <span className="text-[11px] font-medium text-slate-400">{st.label}</span>
            <div className="mt-1.5 flex items-center justify-between">
              <strong className="font-display text-xl font-bold text-white">
                {counts[st.key] || 0}
              </strong>
              <span className={`rounded-full px-2 py-0.5 font-mono text-[10px] ${st.color}`}>
                {st.key}
              </span>
            </div>
          </div>
        ))}
      </div>

      {/* Jobs Table */}
      <div className="glass-panel overflow-hidden rounded-2xl">
        <div className="border-b border-white/10 px-5 py-3.5 flex items-center justify-between">
          <h2 className="font-display text-sm font-bold text-white">
            Historial y Cola de Producción ({jobs.length} trabajos)
          </h2>
          <span className="font-mono text-[11px] text-slate-400">
            Estado de cola: {paused ? 'PAUSADA' : 'ACTIVA'}
          </span>
        </div>

        <div className="divide-y divide-white/10">
          {jobs.length === 0 ? (
            <div className="p-10 text-center text-sm text-slate-400">
              No hay trabajos registrados todavía. Encola cualquier prompt pendiente desde la Biblioteca.
            </div>
          ) : (
            jobs.map((job) => {
              const stMeta = STATE_LABELS.find((s) => s.key === job.status) || STATE_LABELS[0];
              const modeMeta = MODE_LABELS[job.generation_mode] || {
                label: job.generation_mode,
                badge: 'bg-white/10 text-slate-200',
              };
              const expanded = expandedId === job.id;
              const vps = job.evidence?.viewports;

              return (
                <div key={job.id} className="p-4 transition hover:bg-white/[0.02]">
                  <div className="flex flex-wrap items-center justify-between gap-3">
                    <div className="min-w-0 flex-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <span className={`rounded-full px-2.5 py-0.5 text-[11px] font-semibold ${stMeta.color}`}>
                          {stMeta.label}
                        </span>
                        <span className={`inline-flex items-center gap-1 rounded-full px-2 py-0.5 font-mono text-[10px] ${modeMeta.badge}`}>
                          {job.generation_mode === 'ai_ollama' ? (
                            <Bot className="h-3 w-3" />
                          ) : (
                            <Cpu className="h-3 w-3" />
                          )}
                          {modeMeta.label}
                        </span>
                        <span className="rounded-md bg-white/5 px-2 py-0.5 font-mono text-[10px] text-slate-300">
                          {job.prompt_resource_type || 'Recurso'} · v{job.version}
                        </span>
                        {job.duration_ms > 0 && (
                          <span className="font-mono text-[10px] text-slate-400">
                            {(job.duration_ms / 1000).toFixed(2)}s
                          </span>
                        )}
                      </div>
                      <h3 className="mt-1.5 font-display text-sm font-bold text-white">
                        {job.prompt_name || job.prompt_id}{' '}
                        <span className="font-mono text-xs font-normal text-slate-400">
                          ({job.prompt_category})
                        </span>
                      </h3>
                      <p className="mt-0.5 font-mono text-[11px] text-slate-500">
                        Job: {job.id} · Origen: {job.prompt_id}
                        {job.project_slug ? ` → ${job.project_slug}` : ''}
                      </p>
                    </div>

                    <div className="flex flex-wrap items-center gap-2">
                      {job.evidence?.ok && vps && (
                        <span className="inline-flex items-center gap-1 rounded-lg bg-emerald-500/10 px-2.5 py-1 font-mono text-[10px] text-emerald-300">
                          <ShieldCheck className="h-3.5 w-3.5" />
                          1440/768/390 OK · {Math.round((job.evidence.thumbnail_bytes || 0) / 1024)} KB
                        </span>
                      )}

                      {job.status === 'error' && (
                        <button
                          type="button"
                          onClick={() => handleRetry(job.id)}
                          disabled={busy}
                          className="inline-flex items-center gap-1 rounded-xl bg-rose-500/20 px-3 py-1.5 text-xs font-semibold text-rose-200 hover:bg-rose-500/30"
                        >
                          <RotateCcw className="h-3.5 w-3.5" /> Reintentar
                        </button>
                      )}

                      {job.project_slug && job.status === 'available' && (
                        <button
                          type="button"
                          onClick={() => onOpenInEditor(job.project_slug!)}
                          className="inline-flex items-center gap-1.5 rounded-xl bg-cyan-400/15 px-3 py-1.5 text-xs font-semibold text-cyan-200 hover:bg-cyan-400 hover:text-slate-950"
                        >
                          <Code2 className="h-3.5 w-3.5" /> Ver / Editar
                        </button>
                      )}

                      <button
                        type="button"
                        onClick={() => setExpandedId(expanded ? null : job.id)}
                        className="rounded-lg border border-white/10 p-1.5 text-slate-400 hover:bg-white/10 hover:text-white"
                        aria-label="Ver registros del trabajo"
                      >
                        {expanded ? <ChevronUp className="h-4 w-4" /> : <ChevronDown className="h-4 w-4" />}
                      </button>
                    </div>
                  </div>

                  {expanded && (
                    <div className="mt-3 rounded-xl border border-white/10 bg-black/45 p-3.5 font-mono text-[11px] text-slate-300">
                      <div className="mb-2 flex flex-wrap gap-1.5">
                        {job.technologies.map((t) => (
                          <span key={t} className="rounded bg-white/5 px-2 py-0.5 text-[10px] text-cyan-200">
                            {t}
                          </span>
                        ))}
                      </div>
                      {job.error_message && (
                        <div className="mb-2 flex items-start gap-2 rounded-lg bg-rose-500/10 p-2 text-rose-200">
                          <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                          <span>{job.error_message}</span>
                        </div>
                      )}
                      <ul className="space-y-1">
                        {job.logs.map((l, idx) => (
                          <li key={idx} className="flex gap-2">
                            <CheckCircle2 className="mt-0.5 h-3 w-3 shrink-0 text-cyan-400" />
                            <span className="text-slate-500">{l.ts.slice(11, 19)}</span>
                            <span>{l.msg}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>
      </div>
    </div>
  );
}
