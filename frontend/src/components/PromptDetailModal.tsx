import { useState } from 'react';
import {
  Check,
  Code2,
  ExternalLink,
  Layers,
  Monitor,
  Palette,
  Plus,
  ShieldCheck,
  Smartphone,
  Sparkles,
  Type,
  X,
} from 'lucide-react';
import { previewPageUrl } from '../previewUrl';
import type { PromptItem } from '../types';
import { VisualAssetPanel } from './VisualAssetPanel';

interface Props {
  prompt: PromptItem;
  isSelected: boolean;
  canSelectMore: boolean;
  onToggleSelect: (prompt: PromptItem) => void;
  onOpenInEditor: (slug: string) => void;
  onClose: () => void;
}

export function PromptDetailModal({
  prompt,
  isSelected,
  canSelectMore,
  onToggleSelect,
  onOpenInEditor,
  onClose,
}: Props) {
  const [viewport, setViewport] = useState<'desktop' | 'mobile'>('desktop');
  const [activeTab, setActiveTab] = useState<'overview' | 'visual'>('overview');
  const [previewKey, setPreviewKey] = useState(0);
  const hasPreview = prompt.generation_status === 'generated' && !!prompt.preview_slug;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/80 p-3 sm:p-6 backdrop-blur-md"
      role="dialog"
      aria-modal="true"
      aria-label={`Detalle de ${prompt.name}`}
    >
      <div className="glass-panel flex max-h-[92vh] w-full max-w-6xl flex-col overflow-hidden rounded-2xl shadow-2xl">
        {/* Header */}
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-white/10 px-5 py-4">
          <div className="min-w-0">
            <div className="flex flex-wrap items-center gap-2">
              <span className="rounded-full bg-cyan-500/15 px-2.5 py-0.5 text-xs font-medium text-cyan-300">
                {prompt.category}
              </span>
              <span className="rounded-full bg-white/5 px-2.5 py-0.5 font-mono text-[11px] text-slate-300">
                {prompt.collection}
              </span>
              {hasPreview ? (
                <span className="rounded-full bg-emerald-500/15 px-2.5 py-0.5 text-xs font-medium text-emerald-300">
                  Demo ejecutable generada
                </span>
              ) : (
                <span className="rounded-full bg-slate-500/20 px-2.5 py-0.5 text-xs text-slate-300">
                  Indexado ({prompt.prompt_length.toLocaleString()} chars)
                </span>
              )}
            </div>
            <h2 className="mt-1 truncate font-display text-xl font-bold text-white">
              {prompt.name}
            </h2>
          </div>

          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => onToggleSelect(prompt)}
              disabled={!isSelected && !canSelectMore}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-semibold transition ${
                isSelected
                  ? 'bg-emerald-500/20 text-emerald-300 ring-1 ring-emerald-400/40'
                  : canSelectMore
                  ? 'bg-cyan-400 text-slate-950 hover:bg-cyan-300'
                  : 'cursor-not-allowed bg-white/5 text-slate-500'
              }`}
            >
              {isSelected ? <Check className="h-3.5 w-3.5" /> : <Plus className="h-3.5 w-3.5" />}
              {isSelected ? 'En tus referencias' : 'Agregar referencia'}
            </button>

            {hasPreview && prompt.preview_slug && (
              <button
                type="button"
                onClick={() => {
                  onClose();
                  onOpenInEditor(prompt.preview_slug!);
                }}
                className="inline-flex items-center gap-1.5 rounded-xl border border-white/15 bg-white/5 px-3.5 py-2 text-xs font-medium text-white hover:bg-white/10"
              >
                <Code2 className="h-3.5 w-3.5 text-cyan-300" />
                Abrir en Editor
              </button>
            )}

            <button
              type="button"
              onClick={onClose}
              aria-label="Cerrar modal"
              className="rounded-xl border border-white/10 p-2 text-slate-400 hover:bg-white/10 hover:text-white"
            >
              <X className="h-4 w-4" />
            </button>
          </div>
        </div>

        {/* Section Tabs */}
        <div className="flex items-center gap-2 border-b border-white/10 bg-black/20 px-5 py-2.5">
          <button
            type="button"
            onClick={() => setActiveTab('overview')}
            className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
              activeTab === 'overview'
                ? 'bg-cyan-400/20 text-cyan-200 ring-1 ring-cyan-400/30'
                : 'text-slate-400 hover:bg-white/5 hover:text-white'
            }`}
          >
            Vista previa y Ficha Técnica
          </button>
          <button
            type="button"
            onClick={() => setActiveTab('visual')}
            className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
              activeTab === 'visual'
                ? 'bg-cyan-400/20 text-cyan-200 ring-1 ring-cyan-400/30'
                : 'text-slate-400 hover:bg-white/5 hover:text-white'
            }`}
          >
            <Sparkles className="h-3.5 w-3.5" /> Motor Visual · Activos y Antes/Después
          </button>
        </div>

        {/* Body */}
        {activeTab === 'visual' ? (
          <div className="flex-1 overflow-y-auto p-5">
            <VisualAssetPanel
              promptId={prompt.id}
              previewSlug={prompt.preview_slug}
              onPreviewMutated={() => setPreviewKey((k) => k + 1)}
            />
          </div>
        ) : (
        <div className="grid flex-1 grid-cols-1 gap-5 overflow-y-auto p-5 lg:grid-cols-12">
          {/* Left: Interactive Preview or Visual Spec Sheet */}
          <div className="flex flex-col gap-3 lg:col-span-7">
            {hasPreview && prompt.preview_slug ? (
              <>
                <div className="flex items-center justify-between rounded-xl border border-white/10 bg-black/40 px-3 py-2">
                  <span className="font-mono text-xs text-slate-400">
                    origen aislado 127.0.0.1:8001
                  </span>
                  <div className="flex items-center gap-1.5">
                    <button
                      type="button"
                      onClick={() => setViewport('desktop')}
                      className={`inline-flex items-center gap-1 rounded-lg px-2.5 py-1 text-xs font-medium transition ${
                        viewport === 'desktop'
                          ? 'bg-cyan-400/20 text-cyan-300'
                          : 'text-slate-400 hover:text-white'
                      }`}
                    >
                      <Monitor className="h-3.5 w-3.5" /> Escritorio
                    </button>
                    <button
                      type="button"
                      onClick={() => setViewport('mobile')}
                      className={`inline-flex items-center gap-1 rounded-lg px-2.5 py-1 text-xs font-medium transition ${
                        viewport === 'mobile'
                          ? 'bg-cyan-400/20 text-cyan-300'
                          : 'text-slate-400 hover:text-white'
                      }`}
                    >
                      <Smartphone className="h-3.5 w-3.5" /> Móvil
                    </button>
                    <a
                      href={previewPageUrl(prompt.preview_slug)}
                      target="_blank"
                      rel="noreferrer noopener"
                      className="inline-flex items-center gap-1 rounded-lg px-2 py-1 text-xs text-slate-400 hover:text-white"
                      title="Abrir en pestaña aislada"
                    >
                      <ExternalLink className="h-3.5 w-3.5" />
                    </a>
                  </div>
                </div>
                <div className="flex min-h-[430px] items-center justify-center rounded-xl border border-white/10 bg-[#040508] p-2">
                  <iframe
                    title={`Vista previa ${prompt.name}`}
                    src={previewPageUrl(prompt.preview_slug, previewKey)}
                    sandbox="allow-scripts"
                    referrerPolicy="no-referrer"
                    className={`h-[430px] rounded-lg border border-white/10 bg-black transition-all duration-300 ${
                      viewport === 'mobile' ? 'w-[390px] max-w-full' : 'w-full'
                    }`}
                  />
                </div>
              </>
            ) : (
              <div className="flex min-h-[360px] flex-col justify-between rounded-xl border border-white/10 bg-gradient-to-br from-[#0B0F1A] via-[#070A12] to-[#05060A] p-6">
                <div>
                  <span className="font-mono text-xs uppercase tracking-widest text-cyan-400">
                    Ficha técnica privada (Prompt protegido)
                  </span>
                  <h3 className="mt-2 font-display text-2xl font-bold text-white">
                    {prompt.name}
                  </h3>
                  <p className="mt-3 text-sm leading-relaxed text-slate-300">
                    {prompt.description || 'Especificación indexada lista para usarse como referencia de diseño y arquitectura en el Creador de Proyectos.'}
                  </p>
                </div>

                <div className="mt-6">
                  <p className="mb-2 text-xs font-medium uppercase tracking-wider text-slate-400">
                    Paleta detectada en el prompt
                  </p>
                  <div className="flex flex-wrap gap-2">
                    {(prompt.colors.length ? prompt.colors : ['#05060A', '#0B0F1A', '#22D3EE']).map(
                      (c) => (
                        <div
                          key={c}
                          className="flex items-center gap-2 rounded-lg border border-white/10 bg-black/40 px-2.5 py-1.5"
                        >
                          <span
                            className="h-4 w-4 rounded-full border border-white/20"
                            style={{ backgroundColor: c }}
                          />
                          <span className="font-mono text-xs text-slate-200">{c}</span>
                        </div>
                      )
                    )}
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Right: 11 Indexed Metadata Fields */}
          <div className="flex flex-col gap-4 lg:col-span-5">
            <div className="rounded-xl border border-white/10 bg-white/[0.02] p-4">
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-cyan-300">
                <Layers className="h-3.5 w-3.5" /> Tecnologías y Dependencias
              </div>
              <div className="mt-2.5 flex flex-wrap gap-1.5">
                {prompt.technologies.map((t) => (
                  <span
                    key={t}
                    className="rounded-md bg-cyan-500/10 px-2 py-0.5 font-mono text-[11px] text-cyan-200"
                  >
                    {t}
                  </span>
                ))}
                {prompt.dependencies.map((d) => (
                  <span
                    key={d}
                    className="rounded-md bg-white/5 px-2 py-0.5 font-mono text-[11px] text-slate-300"
                  >
                    {d}
                  </span>
                ))}
              </div>
            </div>

            <div className="rounded-xl border border-white/10 bg-white/[0.02] p-4">
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-sky-300">
                <Sparkles className="h-3.5 w-3.5" /> Componentes Visuales y Animaciones
              </div>
              <div className="mt-2.5 flex flex-wrap gap-1.5">
                {prompt.visual_components.map((vc) => (
                  <span
                    key={vc}
                    className="rounded-md bg-white/5 px-2 py-0.5 text-xs text-slate-200"
                  >
                    {vc}
                  </span>
                ))}
                {prompt.animations.map((a) => (
                  <span
                    key={a}
                    className="rounded-md bg-sky-500/10 px-2 py-0.5 text-xs text-sky-200"
                  >
                    {a}
                  </span>
                ))}
              </div>
            </div>

            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
              <div className="rounded-xl border border-white/10 bg-white/[0.02] p-3.5">
                <div className="flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-slate-300">
                  <Type className="h-3.5 w-3.5 text-cyan-300" /> Tipografía
                </div>
                <p className="mt-1.5 text-xs text-slate-300">
                  {prompt.typography.join(', ') || 'No especificada'}
                </p>
              </div>
              <div className="rounded-xl border border-white/10 bg-white/[0.02] p-3.5">
                <div className="flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-slate-300">
                  <Palette className="h-3.5 w-3.5 text-cyan-300" /> Estilo
                </div>
                <p className="mt-1.5 text-xs text-slate-300">
                  {prompt.style.join(', ') || 'Moderno'}
                </p>
              </div>
            </div>

            <div className="rounded-xl border border-emerald-500/20 bg-emerald-500/[0.06] p-3.5">
              <div className="flex items-center gap-1.5 text-xs font-semibold text-emerald-300">
                <ShieldCheck className="h-4 w-4" /> Procedencia y Permisos de Uso
              </div>
              <p className="mt-1.5 text-xs leading-relaxed text-emerald-100/80">
                {prompt.provenance_and_rights}
              </p>
              <p className="mt-1.5 font-mono text-[11px] text-slate-400">
                Archivo local: {prompt.source_file}
              </p>
            </div>
          </div>
        </div>
        )}
      </div>
    </div>
  );
}
