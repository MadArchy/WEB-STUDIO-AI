import { useCallback, useEffect, useState } from 'react';
import {
  Activity,
  Bot,
  Code2,
  Columns3,
  Database,
  FileUp,
  FolderKanban,
  KeyRound,
  Layers,
  Sparkles,
  Wand2,
} from 'lucide-react';
import { api } from './api';
import { connectionPhase, type ConnectionPhase } from './connectionState';
import { ComposerView } from './components/ComposerView';
import { DesignComposerView } from './components/DesignComposerView';
import { ImportModal } from './components/ImportModal';
import { LibraryView } from './components/LibraryView';
import { ProductionView } from './components/ProductionView';
import { ProjectsView } from './components/ProjectsView';
import { ProvidersView } from './components/ProvidersView';
import { StudioEditorView } from './components/StudioEditorView';
import type {
  HealthResponse,
  ProjectItem,
  PromptItem,
  SelectedReference,
} from './types';

type Tab = 'library' | 'design_composer' | 'production' | 'composer' | 'editor' | 'projects' | 'providers';

export default function App() {
  const [tab, setTab] = useState<Tab>('library');
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [projects, setProjects] = useState<ProjectItem[]>([]);
  const [selectedRefs, setSelectedRefs] = useState<SelectedReference[]>([]);
  const [activeEditorSlug, setActiveEditorSlug] = useState<string | null>(null);
  const [showImport, setShowImport] = useState(false);
  const [phase, setPhase] = useState<ConnectionPhase>('checking');
  const [connError, setConnError] = useState('');
  const [tokenInput, setTokenInput] = useState('');

  const loadMeta = useCallback(async () => {
    const [h, p] = await Promise.all([api.getHealth(), api.listProjects()]);
    setHealth(h);
    setProjects(p.items);
    if (!activeEditorSlug && p.items.length > 0) {
      setActiveEditorSlug(p.items[0].slug);
    }
  }, [activeEditorSlug]);

  const probe = useCallback(async () => {
    setPhase('checking');
    setConnError('');
    try {
      await api.live();
    } catch {
      setHealth(null);
      setPhase(connectionPhase({ liveOk: false, authenticated: false }));
      setConnError('No hay conexión con la API en 127.0.0.1:8000.');
      return;
    }
    try {
      const session = await api.session();
      const next = connectionPhase({ liveOk: true, authenticated: session.authenticated });
      setPhase(next);
      if (next === 'ready') {
        await loadMeta();
      } else {
        setHealth(null);
      }
    } catch (err) {
      setHealth(null);
      setPhase('offline');
      setConnError(err instanceof Error ? err.message : 'La API respondió con un error.');
    }
  }, [loadMeta]);

  useEffect(() => {
    probe();
  }, [probe]);

  const handleLogin = async () => {
    setConnError('');
    try {
      await api.login(tokenInput.trim());
      setTokenInput('');
      await probe();
    } catch (err) {
      setConnError(err instanceof Error ? err.message : 'No se pudo iniciar la sesión.');
    }
  };

  const handleToggleRef = (prompt: PromptItem) => {
    setSelectedRefs((prev) => {
      const exists = prev.some((r) => r.prompt.id === prompt.id);
      if (exists) {
        return prev.filter((r) => r.prompt.id !== prompt.id);
      }
      if (prev.length >= 5) return prev;
      return [...prev, { prompt, traits: ['cover', 'colors', 'overall_style'] }];
    });
  };

  const handleToggleTrait = (promptId: string, traitId: string) => {
    setSelectedRefs((prev) =>
      prev.map((r) => {
        if (r.prompt.id !== promptId) return r;
        const has = r.traits.includes(traitId);
        const next = has ? r.traits.filter((t) => t !== traitId) : [...r.traits, traitId];
        return { ...r, traits: next.length ? next : ['overall_style'] };
      })
    );
  };

  const handleRemoveRef = (promptId: string) => {
    setSelectedRefs((prev) => prev.filter((r) => r.prompt.id !== promptId));
  };

  const handleOpenInEditor = (slug: string) => {
    setActiveEditorSlug(slug);
    setTab('editor');
  };

  const handleProjectCreated = (project: ProjectItem) => {
    setProjects((prev) => [project, ...prev.filter((p) => p.slug !== project.slug)]);
    setActiveEditorSlug(project.slug);
    setTab('editor');
    loadMeta().catch(() => {});
  };

  return (
    <div className="min-h-screen overflow-x-hidden bg-[#05060A] text-white">
      <div
        aria-hidden="true"
        className="pointer-events-none fixed inset-0 -z-10 overflow-hidden"
      >
        <div className="absolute -top-40 left-1/4 h-96 w-96 rounded-full bg-cyan-500/10 blur-[120px]" />
        <div className="absolute bottom-0 right-1/4 h-96 w-96 rounded-full bg-sky-500/10 blur-[130px]" />
      </div>

      {/* Liquid Glass Topbar */}
      <header className="glass-nav sticky top-0 z-40">
        <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-3 px-4 py-3 sm:px-6">
          <div className="flex items-center gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-cyan-400 to-sky-500 text-slate-950 shadow-lg shadow-cyan-500/20">
              <Sparkles className="h-5 w-5" />
            </div>
            <div>
              <span className="font-display text-base font-extrabold tracking-tight text-white">
                WEB STUDIO AI
              </span>
              <p className="font-mono text-[10px] text-cyan-300/90">
                DESIGN COMPOSER · FASE 07
              </p>
            </div>
          </div>

          <nav className="flex flex-wrap items-center gap-1" aria-label="Navegación principal">
            <button
              type="button"
              onClick={() => setTab('library')}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-semibold transition ${
                tab === 'library'
                  ? 'bg-cyan-400/15 text-cyan-200 ring-1 ring-cyan-400/30'
                  : 'text-slate-300 hover:bg-white/5 hover:text-white'
              }`}
            >
              <Layers className="h-3.5 w-3.5" /> Biblioteca ({health ? health.total_prompts : '—'})
            </button>
            <button
              type="button"
              onClick={() => setTab('design_composer')}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-semibold transition ${
                tab === 'design_composer'
                  ? 'bg-cyan-400/15 text-cyan-200 ring-1 ring-cyan-400/30'
                  : 'text-slate-300 hover:bg-white/5 hover:text-white'
              }`}
            >
              <Columns3 className="h-3.5 w-3.5" /> Design Composer
            </button>
            <button
              type="button"
              onClick={() => setTab('production')}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-semibold transition ${
                tab === 'production'
                  ? 'bg-cyan-400/15 text-cyan-200 ring-1 ring-cyan-400/30'
                  : 'text-slate-300 hover:bg-white/5 hover:text-white'
              }`}
            >
              <Activity className="h-3.5 w-3.5" /> Producción
            </button>
            <button
              type="button"
              onClick={() => setTab('composer')}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-semibold transition ${
                tab === 'composer'
                  ? 'bg-cyan-400/15 text-cyan-200 ring-1 ring-cyan-400/30'
                  : 'text-slate-300 hover:bg-white/5 hover:text-white'
              }`}
            >
              <Wand2 className="h-3.5 w-3.5" /> Crear Proyecto
              {selectedRefs.length > 0 && (
                <span className="rounded-full bg-emerald-400 px-1.5 py-0.2 text-[10px] font-bold text-slate-950">
                  {selectedRefs.length}
                </span>
              )}
            </button>
            <button
              type="button"
              onClick={() => setTab('editor')}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-semibold transition ${
                tab === 'editor'
                  ? 'bg-cyan-400/15 text-cyan-200 ring-1 ring-cyan-400/30'
                  : 'text-slate-300 hover:bg-white/5 hover:text-white'
              }`}
            >
              <Code2 className="h-3.5 w-3.5" /> Editor
            </button>
            <button
              type="button"
              onClick={() => setTab('projects')}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-semibold transition ${
                tab === 'projects'
                  ? 'bg-cyan-400/15 text-cyan-200 ring-1 ring-cyan-400/30'
                  : 'text-slate-300 hover:bg-white/5 hover:text-white'
              }`}
            >
              <FolderKanban className="h-3.5 w-3.5" /> Proyectos ({projects.length})
            </button>
            <button
              type="button"
              onClick={() => setTab('providers')}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-semibold transition ${
                tab === 'providers'
                  ? 'bg-amber-400/15 text-amber-200 ring-1 ring-amber-400/30'
                  : 'text-slate-300 hover:bg-white/5 hover:text-white'
              }`}
            >
              <KeyRound className="h-3.5 w-3.5" /> APIs IA
            </button>
          </nav>

          <div className="flex items-center gap-2">
            <span
              className="hidden items-center gap-1.5 rounded-full border border-white/10 bg-white/5 px-2.5 py-1 font-mono text-[10px] text-slate-300 lg:inline-flex"
              title="Embeddings semánticos en SQLite"
            >
              <Database className="h-3 w-3 text-cyan-400" />
              {health ? health.embeddings_count : '—'} Emb
            </span>
            <span
              className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 font-mono text-[10px] ${
                health?.ollama.online
                  ? 'border-emerald-400/30 bg-emerald-500/10 text-emerald-300'
                  : 'border-white/10 bg-white/5 text-slate-400'
              }`}
            >
              <Bot className="h-3 w-3" />
              {health?.ollama.online ? 'Ollama GPU' : 'Ollama Offline'}
            </span>
            <button
              type="button"
              onClick={() => setShowImport(true)}
              className="inline-flex items-center gap-1 rounded-xl border border-white/10 bg-white/5 px-2.5 py-1.5 text-xs font-medium text-slate-200 hover:bg-white/10"
              title="Importar HTML generado externamente"
            >
              <FileUp className="h-3.5 w-3.5 text-cyan-300" />
            </button>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-7xl px-4 py-6 sm:px-6">
        {phase === 'checking' && (
          <p className="rounded-2xl border border-white/10 bg-white/5 px-4 py-6 text-sm text-slate-300">
            Comprobando la API local…
          </p>
        )}
        {phase === 'offline' && (
          <div className="rounded-2xl border border-rose-400/30 bg-rose-500/10 px-4 py-6">
            <p className="text-sm text-rose-100">{connError || 'API no disponible.'}</p>
            <button
              type="button"
              onClick={() => probe()}
              className="mt-3 rounded-xl bg-white px-3 py-1.5 text-xs font-semibold text-slate-950"
            >
              Reintentar
            </button>
          </div>
        )}
        {phase === 'login' && (
          <form
            className="max-w-md rounded-2xl border border-white/10 bg-white/5 px-4 py-6"
            onSubmit={(event) => {
              event.preventDefault();
              handleLogin();
            }}
          >
            <h1 className="font-display text-lg font-bold">Sesión del operador</h1>
            <p className="mt-2 text-sm text-slate-300">
              Introduce el token local guardado en backend/data/operator.token. No queda escrito en esta aplicación.
            </p>
            <input
              type="password"
              autoComplete="current-password"
              value={tokenInput}
              onChange={(event) => setTokenInput(event.target.value)}
              className="mt-4 w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-sm"
            />
            {connError && <p className="mt-2 text-xs text-rose-200">{connError}</p>}
            <button
              type="submit"
              className="mt-4 rounded-xl bg-cyan-400 px-3 py-1.5 text-xs font-bold text-slate-950"
            >
              Entrar
            </button>
          </form>
        )}
        {phase === 'ready' && tab === 'library' && (
          <LibraryView
            health={health}
            selectedRefs={selectedRefs}
            onToggleRef={handleToggleRef}
            onOpenInEditor={handleOpenInEditor}
            onReindexed={() => loadMeta().catch(() => {})}
            onEnqueuedJob={() => setTab('production')}
          />
        )}

        {phase === 'ready' && tab === 'design_composer' && (
          <DesignComposerView
            projects={projects}
            onProjectBuilt={(proj) => {
              setProjects((prev) => [proj, ...prev.filter((p) => p.slug !== proj.slug)]);
              loadMeta().catch(() => {});
            }}
            onOpenInEditor={handleOpenInEditor}
          />
        )}

        {phase === 'ready' && tab === 'production' && (
          <ProductionView
            onOpenInEditor={handleOpenInEditor}
            onJobsChanged={() => loadMeta().catch(() => {})}
          />
        )}

        {phase === 'ready' && tab === 'composer' && (
          <ComposerView
            health={health}
            selectedRefs={selectedRefs}
            onToggleTrait={handleToggleTrait}
            onRemoveRef={handleRemoveRef}
            onReplaceRefs={setSelectedRefs}
            onGoToLibrary={() => setTab('library')}
            onProjectCreated={handleProjectCreated}
          />
        )}

        {phase === 'ready' && tab === 'editor' && (
          <StudioEditorView
            projects={projects}
            activeSlug={activeEditorSlug}
            onSelectSlug={setActiveEditorSlug}
          />
        )}

        {phase === 'ready' && tab === 'projects' && (
          <ProjectsView
            projects={projects}
            onOpenInEditor={handleOpenInEditor}
            onOpenImport={() => setShowImport(true)}
          />
        )}

        {phase === 'ready' && tab === 'providers' && (
          <ProvidersView
            health={health}
            projects={projects}
            onOpenInEditor={handleOpenInEditor}
          />
        )}
      </main>

      {showImport && (
        <ImportModal
          onImported={(proj) => {
            setShowImport(false);
            handleProjectCreated(proj);
          }}
          onClose={() => setShowImport(false)}
        />
      )}
    </div>
  );
}
