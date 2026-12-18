import { useEffect, useState } from 'react';
import {
  Check,
  CopyX,
  Eye,
  Filter,
  Play,
  Plus,
  RefreshCw,
  Search,
  Sparkles,
} from 'lucide-react';
import { api } from '../api';
import type { HealthResponse, PromptItem, SelectedReference } from '../types';
import { PromptDetailModal } from './PromptDetailModal';

interface Props {
  health: HealthResponse | null;
  selectedRefs: SelectedReference[];
  onToggleRef: (prompt: PromptItem) => void;
  onOpenInEditor: (slug: string) => void;
  onReindexed: () => void;
  onEnqueuedJob?: () => void;
}

export function LibraryView({
  health,
  selectedRefs,
  onToggleRef,
  onOpenInEditor,
  onReindexed,
  onEnqueuedJob,
}: Props) {
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState('all');
  const [resourceType, setResourceType] = useState('all');
  const [collection, setCollection] = useState('all');
  const [status, setStatus] = useState('all');
  const [hideDuplicates, setHideDuplicates] = useState(true);
  const [prompts, setPrompts] = useState<PromptItem[]>([]);
  const [total, setTotal] = useState(0);
  const [limit, setLimit] = useState(36);
  const [loading, setLoading] = useState(true);
  const [reindexing, setReindexing] = useState(false);
  const [activePrompt, setActivePrompt] = useState<PromptItem | null>(null);
  const [enqueuingId, setEnqueuingId] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    const timer = setTimeout(() => {
      api
        .listPrompts({
          q: query,
          category,
          resource_type: resourceType,
          collection,
          status,
          hide_duplicates: hideDuplicates,
          limit,
          offset: 0,
        })
        .then((res) => {
          if (!cancelled) {
            setPrompts(res.items);
            setTotal(res.total);
          }
        })
        .finally(() => {
          if (!cancelled) setLoading(false);
        });
    }, 150);
    return () => {
      cancelled = true;
      clearTimeout(timer);
    };
  }, [query, category, resourceType, collection, status, hideDuplicates, limit]);

  const handleReindex = async () => {
    setReindexing(true);
    try {
      await api.reindex();
      onReindexed();
      const res = await api.listPrompts({
        q: query,
        category,
        resource_type: resourceType,
        collection,
        status,
        hide_duplicates: hideDuplicates,
        limit,
      });
      setPrompts(res.items);
      setTotal(res.total);
    } finally {
      setReindexing(false);
    }
  };

  const handleQuickEnqueue = async (promptId: string) => {
    setEnqueuingId(promptId);
    try {
      await api.enqueueJob({ prompt_id: promptId, generation_mode: 'ai_ollama', run_now: false });
      onEnqueuedJob?.();
    } finally {
      setEnqueuingId(null);
    }
  };

  const selectedIds = new Set(selectedRefs.map((r) => r.prompt.id));
  const canSelectMore = selectedRefs.length < 5;

  return (
    <div className="space-y-6">
      {/* Header & KPI strip */}
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="font-mono text-xs uppercase tracking-widest text-cyan-400">
            Biblioteca Visual Privada · SQLite + Embeddings Locales
          </p>
          <h1 className="mt-1 font-display text-2xl font-bold tracking-tight text-white sm:text-3xl">
            Catálogo de Prompts &amp; Recursos Ejecutables
          </h1>
          <p className="mt-1 text-sm text-slate-400">
            {health?.total_prompts ?? 394} prompts clasificados en 7 tipos de recurso ·{' '}
            <strong className="text-emerald-300">{health?.generated_prompts ?? 15} ejecutables</strong>{' '}
            · {health?.duplicates_count ?? 6} duplicados detectados.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <label className="inline-flex cursor-pointer items-center gap-1.5 rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-xs text-slate-300">
            <input
              type="checkbox"
              checked={hideDuplicates}
              onChange={(e) => setHideDuplicates(e.target.checked)}
              className="accent-cyan-400"
            />
            Ocultar duplicados ({health?.duplicates_count ?? 6})
          </label>
          <button
            type="button"
            onClick={handleReindex}
            disabled={reindexing}
            className="inline-flex items-center gap-2 rounded-xl border border-white/10 bg-white/5 px-3.5 py-2 text-xs font-medium text-slate-200 hover:bg-white/10 disabled:opacity-50"
          >
            <RefreshCw className={`h-3.5 w-3.5 text-cyan-300 ${reindexing ? 'animate-spin' : ''}`} />
            {reindexing ? 'Reindexando...' : 'Reindexar'}
          </button>
        </div>
      </div>

      {/* Filters bar */}
      <div className="glass-panel grid grid-cols-1 gap-3 rounded-2xl p-4 sm:grid-cols-2 lg:grid-cols-12">
        <div className="relative lg:col-span-3">
          <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" />
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Buscar nombre, estilo, tech..."
            aria-label="Buscar prompts"
            className="w-full rounded-xl border border-white/10 bg-black/40 py-2.5 pl-9 pr-3 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
          />
        </div>

        <div className="lg:col-span-3">
          <select
            value={resourceType}
            onChange={(e) => setResourceType(e.target.value)}
            aria-label="Filtrar por tipo de recurso"
            className="w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2.5 text-sm text-slate-200 focus:border-cyan-400 focus:outline-none"
          >
            <option value="all">Todos los tipos de recurso (7)</option>
            {health?.resource_types?.map((rt) => (
              <option key={rt.resource_type} value={rt.resource_type}>
                {rt.resource_type} ({rt.count})
              </option>
            ))}
          </select>
        </div>

        <div className="lg:col-span-3">
          <select
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            aria-label="Filtrar por categoría"
            className="w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2.5 text-sm text-slate-200 focus:border-cyan-400 focus:outline-none"
          >
            <option value="all">Todas las categorías ({health?.categories.length ?? 15})</option>
            {health?.categories.map((c) => (
              <option key={c.category} value={c.category}>
                {c.category} ({c.count})
              </option>
            ))}
          </select>
        </div>

        <div className="lg:col-span-2">
          <select
            value={collection}
            onChange={(e) => setCollection(e.target.value)}
            aria-label="Filtrar por colección"
            className="w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2.5 text-sm text-slate-200 focus:border-cyan-400 focus:outline-none"
          >
            <option value="all">Colecciones</option>
            <option value="01-sites">01-sites (316)</option>
            <option value="03-sections">03-sections (59)</option>
            <option value="02-dashboards-apps">02-dashboards-apps (14)</option>
            <option value="04-academy">04-academy (5)</option>
          </select>
        </div>

        <div className="lg:col-span-1">
          <select
            value={status}
            onChange={(e) => setStatus(e.target.value)}
            aria-label="Filtrar por estado"
            className="w-full rounded-xl border border-white/10 bg-black/40 px-2 py-2.5 text-sm text-slate-200 focus:border-cyan-400 focus:outline-none"
          >
            <option value="all">Estado</option>
            <option value="generated">Listos ({health?.generated_prompts ?? 15})</option>
            <option value="indexed">Pendientes</option>
          </select>
        </div>
      </div>

      {/* Results count */}
      <div className="flex items-center justify-between text-xs text-slate-400">
        <span className="inline-flex items-center gap-1.5">
          <Filter className="h-3.5 w-3.5 text-cyan-400" />
          Mostrando <strong className="text-white">{prompts.length}</strong> de{' '}
          <strong className="text-white">{total}</strong> resultados
        </span>
        <span>
          Referencias seleccionadas:{' '}
          <strong className="text-cyan-300">{selectedRefs.length} / 5</strong>
        </span>
      </div>

      {/* Grid */}
      {loading ? (
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 6 }).map((_, idx) => (
            <div
              key={idx}
              className="h-72 animate-pulse rounded-2xl border border-white/5 bg-white/[0.03]"
            />
          ))}
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {prompts.map((item) => {
            const isSel = selectedIds.has(item.id);
            const isGenerated = item.generation_status === 'generated';
            const swatchA = item.colors[0] || '#0B0F1A';
            const swatchB = item.colors[1] || '#22D3EE';

            return (
              <article
                key={item.id}
                className={`group flex flex-col overflow-hidden rounded-2xl border transition ${
                  isSel
                    ? 'border-emerald-400/50 bg-[#0B121F] shadow-lg shadow-emerald-500/10'
                    : 'border-white/10 bg-[#0B0F1A]/85 hover:border-cyan-400/40'
                }`}
              >
                {/* Thumbnail */}
                <div className="relative aspect-[16/10] w-full overflow-hidden border-b border-white/10 bg-[#05060A]">
                  {isGenerated && item.thumbnail_url ? (
                    <img
                      src={item.thumbnail_url}
                      alt={`Miniatura de ${item.name}`}
                      loading="lazy"
                      className="h-full w-full object-cover transition duration-500 group-hover:scale-[1.03]"
                    />
                  ) : (
                    <div
                      className="flex h-full w-full flex-col justify-between p-4"
                      style={{
                        background: `radial-gradient(circle at 80% 20%, ${swatchB}33, transparent 55%), linear-gradient(135deg, #05060A 0%, ${swatchA} 100%)`,
                      }}
                    >
                      <div className="flex items-center justify-between">
                        <span className="rounded-md bg-black/50 px-2 py-0.5 font-mono text-[10px] text-slate-300 backdrop-blur">
                          {item.resource_type}
                        </span>
                        <div className="flex gap-1">
                          {(item.colors.length ? item.colors : ['#05060A', '#22D3EE'])
                            .slice(0, 4)
                            .map((c) => (
                              <span
                                key={c}
                                className="h-3 w-3 rounded-full border border-white/25"
                                style={{ backgroundColor: c }}
                              />
                            ))}
                        </div>
                      </div>
                      <div>
                        <p className="font-mono text-[10px] uppercase tracking-wider text-cyan-300/90">
                          {item.style.slice(0, 2).join(' · ') || 'Modern UI'}
                        </p>
                        <p className="mt-0.5 line-clamp-1 font-display text-lg font-bold text-white">
                          {item.name}
                        </p>
                      </div>
                    </div>
                  )}

                  {/* Badges */}
                  <div className="absolute left-3 top-3 flex flex-wrap items-center gap-1.5">
                    {isGenerated && (
                      <span className="inline-flex items-center gap-1 rounded-full bg-emerald-500/90 px-2.5 py-0.5 text-[11px] font-semibold text-slate-950 shadow">
                        <Sparkles className="h-3 w-3" /> Disponible
                      </span>
                    )}
                    <span className="rounded-full bg-black/75 px-2 py-0.5 font-mono text-[10px] text-cyan-200 backdrop-blur">
                      {item.resource_type}
                    </span>
                    {item.duplicate_of && (
                      <span className="inline-flex items-center gap-1 rounded-full bg-amber-500/90 px-2 py-0.5 text-[10px] font-bold text-slate-950">
                        <CopyX className="h-3 w-3" /> Duplicado
                      </span>
                    )}
                  </div>
                </div>

                {/* Card Body */}
                <div className="flex flex-1 flex-col p-4">
                  <div className="flex items-center justify-between gap-2">
                    <span className="truncate text-xs font-medium text-cyan-300">
                      {item.category}
                    </span>
                    <span className="font-mono text-[10px] text-slate-500">
                      {item.technologies[0] || 'Web'}
                    </span>
                  </div>

                  <h3 className="mt-1 line-clamp-1 font-display text-base font-bold text-white">
                    {item.name}
                  </h3>
                  <p className="mt-1 line-clamp-2 flex-1 text-xs leading-relaxed text-slate-400">
                    {item.description || 'Especificación visual indexada desde la biblioteca local.'}
                  </p>

                  {/* Actions */}
                  <div className="mt-4 flex items-center gap-1.5 border-t border-white/10 pt-3">
                    <button
                      type="button"
                      onClick={() => setActivePrompt(item)}
                      className="inline-flex flex-1 items-center justify-center gap-1.5 rounded-xl border border-white/10 bg-white/5 px-2.5 py-2 text-xs font-medium text-white hover:bg-white/10"
                    >
                      <Eye className="h-3.5 w-3.5 text-cyan-300" />
                      {isGenerated ? 'Vista Previa' : 'Ver Ficha'}
                    </button>
                    {!isGenerated && !item.duplicate_of && (
                      <button
                        type="button"
                        onClick={() => handleQuickEnqueue(item.id)}
                        disabled={enqueuingId === item.id}
                        title="Encolar en el Motor de Producción"
                        className="inline-flex items-center justify-center gap-1 rounded-xl border border-cyan-400/25 bg-cyan-500/10 px-2.5 py-2 text-xs font-medium text-cyan-200 hover:bg-cyan-400 hover:text-slate-950"
                      >
                        <Play className="h-3 w-3" />
                      </button>
                    )}
                    <button
                      type="button"
                      onClick={() => onToggleRef(item)}
                      disabled={!isSel && !canSelectMore}
                      className={`inline-flex items-center justify-center gap-1 rounded-xl px-2.5 py-2 text-xs font-semibold transition ${
                        isSel
                          ? 'bg-emerald-500/20 text-emerald-300 ring-1 ring-emerald-400/40'
                          : canSelectMore
                          ? 'bg-cyan-400/15 text-cyan-200 hover:bg-cyan-400 hover:text-slate-950'
                          : 'cursor-not-allowed bg-white/5 text-slate-500'
                      }`}
                    >
                      {isSel ? <Check className="h-3.5 w-3.5" /> : <Plus className="h-3.5 w-3.5" />}
                      {isSel ? 'Elegida' : 'Ref'}
                    </button>
                  </div>
                </div>
              </article>
            );
          })}
        </div>
      )}

      {prompts.length < total && (
        <div className="flex justify-center pt-2">
          <button
            type="button"
            onClick={() => setLimit((prev) => prev + 36)}
            className="rounded-xl border border-white/15 bg-white/5 px-5 py-2.5 text-xs font-semibold text-white hover:bg-white/10"
          >
            Cargar más prompts ({total - prompts.length} restantes)
          </button>
        </div>
      )}

      {activePrompt && (
        <PromptDetailModal
          prompt={activePrompt}
          isSelected={selectedIds.has(activePrompt.id)}
          canSelectMore={canSelectMore}
          onToggleSelect={onToggleRef}
          onOpenInEditor={onOpenInEditor}
          onClose={() => setActivePrompt(null)}
        />
      )}
    </div>
  );
}
