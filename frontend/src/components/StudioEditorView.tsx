import { useCallback, useEffect, useState } from 'react';
import {
  Bot,
  Check,
  Code2,
  Copy,
  Download,
  ExternalLink,
  FileText,
  History,
  Monitor,
  RotateCcw,
  Save,
  Smartphone,
  Sparkles,
  Terminal,
  Wand2,
} from 'lucide-react';
import { api } from '../api';
import { previewPageUrl } from '../previewUrl';
import type { ProjectItem, ProjectVersion } from '../types';

interface Props {
  projects: ProjectItem[];
  activeSlug: string | null;
  onSelectSlug: (slug: string) => void;
}

const QUICK_INSTRUCTIONS = [
  'Cambiar los colores a identidad corporativa verde esmeralda (#10B981) y dorado',
  'Incorporar una galería de productos destacados',
  'Agregar transiciones cinematográficas y micro-interacciones suaves',
  'Mejorar el diseño del menú superior con Liquid Glass',
];

export function StudioEditorView({ projects, activeSlug, onSelectSlug }: Props) {
  const slug = activeSlug || projects[0]?.slug || '';
  const [html, setHtml] = useState('');
  const [spec, setSpec] = useState('');
  const [agPrompt, setAgPrompt] = useState('');
  const [versions, setVersions] = useState<ProjectVersion[]>([]);
  const [activeTab, setActiveTab] = useState<'code' | 'spec' | 'prompt' | 'versions'>('code');
  const [viewport, setViewport] = useState<'desktop' | 'mobile'>('desktop');
  const [iframeKey, setIframeKey] = useState(0);
  const [saving, setSaving] = useState(false);
  const [savedNotice, setSavedNotice] = useState(false);
  const [copied, setCopied] = useState(false);
  const [loading, setLoading] = useState(false);

  // Smart Natural-Language Editor state
  const [instruction, setInstruction] = useState('');
  const [aiEngine, setAiEngine] = useState<'ollama_coder' | 'ollama_gemma' | 'programmatic_editor'>(
    'ollama_coder'
  );
  const [aiApplying, setAiApplying] = useState(false);
  const [aiFeedback, setAiFeedback] = useState('');

  const loadVersions = useCallback(async (targetSlug: string) => {
    try {
      const vRes = await api.getProjectVersions(targetSlug);
      setVersions(vRes.versions);
    } catch {
      setVersions([]);
    }
  }, []);

  useEffect(() => {
    if (!slug) return;
    let cancelled = false;
    setLoading(true);
    setAiFeedback('');
    Promise.all([api.getProjectCode(slug), api.getProjectVersions(slug)])
      .then(([codeRes, verRes]) => {
        if (!cancelled) {
          setHtml(codeRes.html);
          setSpec(codeRes.specification);
          setAgPrompt(codeRes.antigravity_prompt);
          setVersions(verRes.versions);
          setIframeKey((k) => k + 1);
        }
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [slug]);

  const handleSave = async () => {
    if (!slug) return;
    setSaving(true);
    try {
      await api.updateProjectCode(slug, html);
      await loadVersions(slug);
      setIframeKey((k) => k + 1);
      setSavedNotice(true);
      setTimeout(() => setSavedNotice(false), 2000);
    } finally {
      setSaving(false);
    }
  };

  const handleAiEdit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!slug || instruction.trim().length < 4) return;
    setAiApplying(true);
    setAiFeedback('');
    try {
      const res = await api.aiEditProject(slug, {
        instruction: instruction.trim(),
        engine: aiEngine,
        model: aiEngine === 'ollama_coder' ? 'qwen2.5-coder:1.5b' : 'gemma4:e2b',
      });
      setHtml(res.html);
      setVersions(res.versions);
      setIframeKey((k) => k + 1);
      setAiFeedback(`v${res.version} aplicada [${res.engine_used}]: ${res.summary}`);
      setInstruction('');
    } catch (err) {
      setAiFeedback(err instanceof Error ? `Error: ${err.message}` : 'Error aplicando modificación');
    } finally {
      setAiApplying(false);
    }
  };

  const handleRestore = async (targetVersion: number) => {
    if (!slug) return;
    setAiApplying(true);
    try {
      const res = await api.restoreProjectVersion(slug, targetVersion);
      setHtml(res.html);
      await loadVersions(slug);
      setIframeKey((k) => k + 1);
      setAiFeedback(`Restaurado desde v${targetVersion} → nueva versión activa v${res.version}`);
    } finally {
      setAiApplying(false);
    }
  };

  const handleCopy = (text: string) => {
    navigator.clipboard?.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 1800);
  };

  if (!slug) {
    return (
      <div className="glass-panel rounded-2xl p-10 text-center text-sm text-slate-400">
        No hay proyectos generados todavía. Crea uno desde el Creador de Proyectos.
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {/* Toolbar */}
      <div className="glass-panel flex flex-wrap items-center justify-between gap-3 rounded-2xl px-4 py-3">
        <div className="flex flex-wrap items-center gap-3">
          <label className="text-xs font-medium text-slate-400">Proyecto activo:</label>
          <select
            value={slug}
            onChange={(e) => onSelectSlug(e.target.value)}
            aria-label="Seleccionar proyecto en editor"
            className="max-w-full rounded-xl border border-white/10 bg-black/50 px-3 py-1.5 text-xs font-semibold text-white focus:border-cyan-400 focus:outline-none"
          >
            {projects.map((p) => (
              <option key={p.slug} value={p.slug}>
                {p.name} ({p.slug})
              </option>
            ))}
          </select>
          <span className="rounded-full bg-cyan-500/15 px-2.5 py-0.5 font-mono text-[10px] text-cyan-200">
            v{versions[0]?.version ?? 1} · {versions.length} versiones
          </span>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <div className="flex items-center rounded-xl border border-white/10 bg-black/40 p-0.5">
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
          </div>

          <a
            href={previewPageUrl(slug)}
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-1.5 rounded-xl border border-white/10 bg-white/5 px-3 py-1.5 text-xs font-medium text-slate-200 hover:bg-white/10"
          >
            <ExternalLink className="h-3.5 w-3.5 text-cyan-300" /> Abrir Aislado
          </a>

          <a
            href={api.getExportUrl(slug)}
            download={`${slug}.zip`}
            className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-400 px-3.5 py-1.5 text-xs font-bold text-slate-950 hover:bg-emerald-300"
          >
            <Download className="h-3.5 w-3.5" /> Exportar ZIP
          </a>
        </div>
      </div>

      {/* Smart Natural-Language Editor Bar */}
      <form
        onSubmit={handleAiEdit}
        className="glass-panel space-y-3 rounded-2xl border-cyan-400/25 p-4"
      >
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <Sparkles className="h-4 w-4 text-cyan-300" />
            <span className="font-display text-sm font-bold text-white">
              Editor Inteligente por Lenguaje Natural
            </span>
          </div>
          <select
            value={aiEngine}
            onChange={(e) =>
              setAiEngine(e.target.value as 'ollama_coder' | 'ollama_gemma' | 'programmatic_editor')
            }
            aria-label="Motor del editor inteligente"
            className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1 font-mono text-[11px] text-cyan-200 focus:border-cyan-400 focus:outline-none"
          >
            <option value="ollama_coder">Ollama Código (qwen2.5-coder:1.5b)</option>
            <option value="ollama_gemma">Ollama Copy/HTML (gemma4:e2b)</option>
            <option value="programmatic_editor">Transformador Programático Instantáneo</option>
          </select>
        </div>

        <div className="flex flex-col gap-2 sm:flex-row">
          <input
            type="text"
            name="ai_instruction"
            value={instruction}
            onChange={(e) => setInstruction(e.target.value)}
            placeholder="Ej: Cambiar colores a verde esmeralda #10B981, incorporar galería de productos, agregar transiciones cinematográficas..."
            className="flex-1 rounded-xl border border-white/10 bg-black/45 px-3.5 py-2.5 text-xs text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
          />
          <button
            type="submit"
            disabled={aiApplying || instruction.trim().length < 4}
            className="inline-flex items-center justify-center gap-1.5 rounded-xl bg-gradient-to-r from-cyan-400 to-emerald-400 px-4 py-2.5 text-xs font-bold text-slate-950 hover:brightness-110 disabled:opacity-40"
          >
            <Wand2 className="h-3.5 w-3.5" />
            {aiApplying ? 'Aplicando cambio...' : 'Aplicar con IA'}
          </button>
        </div>

        <div className="flex flex-wrap gap-1.5">
          {QUICK_INSTRUCTIONS.map((q) => (
            <button
              key={q}
              type="button"
              onClick={() => setInstruction(q)}
              className="rounded-lg border border-white/10 bg-white/5 px-2.5 py-1 text-[11px] text-slate-300 hover:border-cyan-400/40 hover:text-white"
            >
              {q}
            </button>
          ))}
        </div>

        {aiFeedback && (
          <p className="flex items-center gap-1.5 rounded-xl border border-emerald-400/25 bg-emerald-500/10 px-3 py-2 font-mono text-[11px] text-emerald-200">
            <Bot className="h-3.5 w-3.5 shrink-0" />
            {aiFeedback}
          </p>
        )}
      </form>

      {/* Split Preview + Editor/Versions */}
      <div className="grid grid-cols-1 gap-4 xl:grid-cols-12">
        {/* Sandboxed Live Preview */}
        <div className="glass-panel flex flex-col overflow-hidden rounded-2xl xl:col-span-7">
          <div className="flex items-center justify-between border-b border-white/10 px-4 py-2.5">
            <span className="font-mono text-xs text-slate-400">
              Vista previa aislada · origen 127.0.0.1:8001
            </span>
            <span className="rounded-full bg-emerald-500/15 px-2 py-0.5 font-mono text-[10px] text-emerald-300">
              sandbox="allow-scripts"
            </span>
          </div>
          <div className="flex min-h-[560px] flex-1 items-center justify-center bg-[#040508] p-3">
            <iframe
              key={`${slug}-${iframeKey}`}
              title={`Preview ${slug}`}
              src={previewPageUrl(slug, iframeKey)}
              sandbox="allow-scripts"
              referrerPolicy="no-referrer"
              className={`h-[560px] rounded-xl border border-white/10 bg-black transition-all duration-300 ${
                viewport === 'mobile' ? 'w-[390px] max-w-full' : 'w-full'
              }`}
            />
          </div>
        </div>

        {/* Code / Spec / Prompt / Versions */}
        <div className="glass-panel flex flex-col overflow-hidden rounded-2xl xl:col-span-5">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-white/10 px-3 py-2">
            <div className="flex flex-wrap items-center gap-1">
              <button
                type="button"
                onClick={() => setActiveTab('code')}
                className={`inline-flex items-center gap-1 rounded-lg px-2 py-1.5 text-xs font-medium ${
                  activeTab === 'code'
                    ? 'bg-cyan-400/20 text-cyan-200'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                <Code2 className="h-3.5 w-3.5" /> HTML
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('versions')}
                className={`inline-flex items-center gap-1 rounded-lg px-2 py-1.5 text-xs font-medium ${
                  activeTab === 'versions'
                    ? 'bg-cyan-400/20 text-cyan-200'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                <History className="h-3.5 w-3.5" /> Versiones ({versions.length})
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('spec')}
                className={`inline-flex items-center gap-1 rounded-lg px-2 py-1.5 text-xs font-medium ${
                  activeTab === 'spec'
                    ? 'bg-cyan-400/20 text-cyan-200'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                <FileText className="h-3.5 w-3.5" /> Spec
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('prompt')}
                className={`inline-flex items-center gap-1 rounded-lg px-2 py-1.5 text-xs font-medium ${
                  activeTab === 'prompt'
                    ? 'bg-cyan-400/20 text-cyan-200'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                <Terminal className="h-3.5 w-3.5" /> Prompt
              </button>
            </div>

            {activeTab === 'code' ? (
              <button
                type="button"
                onClick={handleSave}
                disabled={saving || loading}
                className="inline-flex items-center gap-1.5 rounded-lg bg-cyan-400 px-3 py-1.5 text-xs font-bold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
              >
                {savedNotice ? <Check className="h-3.5 w-3.5" /> : <Save className="h-3.5 w-3.5" />}
                {saving ? 'Guardando...' : savedNotice ? 'Guardado' : 'Guardar'}
              </button>
            ) : activeTab === 'spec' || activeTab === 'prompt' ? (
              <button
                type="button"
                onClick={() => handleCopy(activeTab === 'spec' ? spec : agPrompt)}
                className="inline-flex items-center gap-1.5 rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 text-xs font-medium text-slate-200 hover:bg-white/10"
              >
                {copied ? <Check className="h-3.5 w-3.5 text-emerald-400" /> : <Copy className="h-3.5 w-3.5" />}
                {copied ? 'Copiado' : 'Copiar'}
              </button>
            ) : null}
          </div>

          <div className="flex-1 p-3">
            {loading ? (
              <div className="flex h-[540px] items-center justify-center text-xs text-slate-400">
                Cargando archivos del proyecto...
              </div>
            ) : activeTab === 'code' ? (
              <textarea
                value={html}
                onChange={(e) => setHtml(e.target.value)}
                spellCheck={false}
                aria-label="Editor de código HTML"
                className="h-[540px] w-full resize-none rounded-xl border border-white/10 bg-[#05070E] p-3 font-mono text-xs leading-relaxed text-cyan-100 focus:border-cyan-400 focus:outline-none"
              />
            ) : activeTab === 'versions' ? (
              <div className="h-[540px] space-y-2.5 overflow-y-auto pr-1">
                {versions.map((v, idx) => (
                  <div
                    key={v.id}
                    className={`rounded-xl border p-3 ${
                      idx === 0
                        ? 'border-emerald-400/40 bg-emerald-500/10'
                        : 'border-white/10 bg-black/40'
                    }`}
                  >
                    <div className="flex items-center justify-between gap-2">
                      <div className="flex items-center gap-2">
                        <span className="rounded-md bg-cyan-500/20 px-2 py-0.5 font-mono text-xs font-bold text-cyan-200">
                          v{v.version}
                        </span>
                        <span className="font-mono text-[10px] text-slate-400">
                          {v.engine_used}
                        </span>
                      </div>
                      {idx > 0 ? (
                        <button
                          type="button"
                          onClick={() => handleRestore(v.version)}
                          disabled={aiApplying}
                          className="inline-flex items-center gap-1 rounded-lg border border-white/15 bg-white/5 px-2.5 py-1 text-[11px] font-semibold text-white hover:bg-white/15"
                        >
                          <RotateCcw className="h-3 w-3" /> Restaurar v{v.version}
                        </button>
                      ) : (
                        <span className="font-mono text-[10px] font-semibold text-emerald-300">
                          ACTIVA
                        </span>
                      )}
                    </div>
                    <p className="mt-1.5 text-xs text-slate-200">{v.instruction}</p>
                    <p className="mt-1 font-mono text-[10px] text-slate-500">
                      {v.created_at.slice(0, 19).replace('T', ' ')} · {v.bytes.toLocaleString()} bytes
                    </p>
                  </div>
                ))}
              </div>
            ) : (
              <pre className="h-[540px] overflow-auto whitespace-pre-wrap rounded-xl border border-white/10 bg-[#05070E] p-4 font-mono text-xs leading-relaxed text-slate-200">
                {activeTab === 'spec' ? spec : agPrompt}
              </pre>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
