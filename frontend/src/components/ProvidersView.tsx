import { useEffect, useState } from 'react';
import {
  Bot,
  CheckCircle2,
  Code2,
  Image as ImageIcon,
  KeyRound,
  Loader2,
  RefreshCw,
  ShieldCheck,
  Sparkles,
  Trash2,
  Wifi,
  XCircle,
} from 'lucide-react';
import { api } from '../api';
import type { HealthResponse, ProjectItem } from '../types';

interface ProviderConfig {
  provider_id: string;
  display_name: string;
  supports_code: boolean;
  supports_images: boolean;
  base_url: string;
  code_model: string;
  image_model: string;
  has_key: boolean;
  masked_key: string;
  enabled: boolean;
  code_models: string[];
  image_models: string[];
  updated_at: string;
}

interface ProvidersViewProps {
  health: HealthResponse | null;
  projects: ProjectItem[];
  onOpenInEditor: (slug: string) => void;
}

export function ProvidersView({ health, projects, onOpenInEditor }: ProvidersViewProps) {
  const [providers, setProviders] = useState<ProviderConfig[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  // Per-provider draft inputs
  const [draftKeys, setDraftKeys] = useState<Record<string, string>>({});
  const [draftCodeModels, setDraftCodeModels] = useState<Record<string, string>>({});
  const [draftImgModels, setDraftImgModels] = useState<Record<string, string>>({});
  const [draftBaseUrls, setDraftBaseUrls] = useState<Record<string, string>>({});
  const [savingId, setSavingId] = useState<string | null>(null);
  const [testingId, setTestingId] = useState<string | null>(null);
  const [statusMap, setStatusMap] = useState<Record<string, { ok: boolean; text: string }>>({});

  // Code Enhancement studio
  const [enhanceSlug, setEnhanceSlug] = useState(projects[0]?.slug || '');
  const [enhanceProvider, setEnhanceProvider] = useState('');
  const [enhanceInstruction, setEnhanceInstruction] = useState(
    'Eleva la calidad cinematográfica del Hero, refina las micro-interacciones y mejora la jerarquía tipográfica editorial manteniendo todos los assets locales.'
  );
  const [enhancing, setEnhancing] = useState(false);
  const [enhanceMsg, setEnhanceMsg] = useState<{ ok: boolean; text: string } | null>(null);

  // Image Generation studio
  const [imgSlug, setImgSlug] = useState(projects[0]?.slug || '');
  const [imgProvider, setImgProvider] = useState('');
  const [imgFilename, setImgFilename] = useState('editorial-hero.png');
  const [imgPrompt, setImgPrompt] = useState(
    'Editorial architectural photography, warm golden-hour rim light, minimalist dark concrete and glass facade, ultra crisp 8k commercial look, no text or watermarks'
  );
  const [generatingImg, setGeneratingImg] = useState(false);
  const [imgResult, setImgResult] = useState<{
    ok: boolean;
    text: string;
    previewUrl?: string;
    relativePath?: string;
  } | null>(null);

  const loadProviders = async () => {
    setLoading(true);
    setError('');
    try {
      const res = await api.listProviders();
      setProviders(res.items);
      const cm: Record<string, string> = {};
      const im: Record<string, string> = {};
      const bu: Record<string, string> = {};
      for (const p of res.items) {
        cm[p.provider_id] = p.code_model;
        im[p.provider_id] = p.image_model;
        bu[p.provider_id] = p.base_url;
      }
      setDraftCodeModels(cm);
      setDraftImgModels(im);
      setDraftBaseUrls(bu);

      const firstEnabledCode = res.items.find((p) => p.enabled && p.supports_code);
      if (firstEnabledCode && !enhanceProvider) setEnhanceProvider(firstEnabledCode.provider_id);
      const firstEnabledImg = res.items.find((p) => p.enabled && p.supports_images);
      if (firstEnabledImg && !imgProvider) setImgProvider(firstEnabledImg.provider_id);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'No se pudieron cargar los proveedores.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadProviders();
  }, []);

  useEffect(() => {
    if (!enhanceSlug && projects[0]) setEnhanceSlug(projects[0].slug);
    if (!imgSlug && projects[0]) setImgSlug(projects[0].slug);
  }, [projects, enhanceSlug, imgSlug]);

  const handleSave = async (p: ProviderConfig, clearKey = false) => {
    setSavingId(p.provider_id);
    try {
      const updated = await api.saveProvider({
        provider_id: p.provider_id,
        api_key: clearKey ? undefined : draftKeys[p.provider_id] || undefined,
        clear_key: clearKey,
        code_model: draftCodeModels[p.provider_id],
        image_model: draftImgModels[p.provider_id],
        base_url: draftBaseUrls[p.provider_id],
        enabled: clearKey ? false : undefined,
      });
      setProviders((prev) => prev.map((x) => (x.provider_id === updated.provider_id ? updated : x)));
      setDraftKeys((prev) => ({ ...prev, [p.provider_id]: '' }));
      setStatusMap((prev) => ({
        ...prev,
        [p.provider_id]: {
          ok: true,
          text: clearKey
            ? 'API Key eliminada del almacenamiento local.'
            : updated.has_key
              ? `Configuración guardada (${updated.masked_key}).`
              : 'Modelos y endpoint actualizados (aún sin API Key).',
        },
      }));
    } catch (err) {
      setStatusMap((prev) => ({
        ...prev,
        [p.provider_id]: {
          ok: false,
          text: err instanceof Error ? err.message : 'Error al guardar.',
        },
      }));
    } finally {
      setSavingId(null);
    }
  };

  const handleTest = async (providerId: string) => {
    setTestingId(providerId);
    try {
      const res = await api.testProvider(providerId);
      setStatusMap((prev) => ({
        ...prev,
        [providerId]: { ok: res.ok, text: res.message },
      }));
    } catch (err) {
      setStatusMap((prev) => ({
        ...prev,
        [providerId]: {
          ok: false,
          text: err instanceof Error ? err.message : 'Error al probar conexión.',
        },
      }));
    } finally {
      setTestingId(null);
    }
  };

  const handleEnhance = async () => {
    if (!enhanceSlug || !enhanceProvider || !enhanceInstruction.trim()) return;
    setEnhancing(true);
    setEnhanceMsg(null);
    try {
      const res = await api.enhanceProjectExternal(enhanceSlug, {
        provider_id: enhanceProvider,
        instruction: enhanceInstruction.trim(),
      });
      setEnhanceMsg({
        ok: true,
        text: `Versión v${res.version} creada con ${enhanceProvider}. Abre el Editor para inspeccionar o revertir.`,
      });
    } catch (err) {
      setEnhanceMsg({
        ok: false,
        text: err instanceof Error ? err.message : 'No se pudo potenciar el proyecto.',
      });
    } finally {
      setEnhancing(false);
    }
  };

  const handleGenerateImage = async () => {
    if (!imgSlug || !imgProvider || !imgPrompt.trim()) return;
    setGeneratingImg(true);
    setImgResult(null);
    try {
      const res = await api.generateImageExternal(imgSlug, {
        provider_id: imgProvider,
        prompt: imgPrompt.trim(),
        filename: imgFilename.trim() || 'editorial-hero.png',
      });
      setImgResult({
        ok: true,
        text: `Imagen guardada en ${res.relative_asset_path} (${Math.round(res.bytes / 1024)} KB).`,
        previewUrl: res.preview_url,
        relativePath: res.relative_asset_path,
      });
    } catch (err) {
      setImgResult({
        ok: false,
        text: err instanceof Error ? err.message : 'No se pudo generar la imagen.',
      });
    } finally {
      setGeneratingImg(false);
    }
  };

  const enabledCodeProviders = providers.filter((p) => p.enabled && p.supports_code);
  const enabledImageProviders = providers.filter((p) => p.enabled && p.supports_images);

  return (
    <div className="space-y-6">
      {/* Header & Security Notice */}
      <div className="flex flex-wrap items-start justify-between gap-4 rounded-2xl border border-white/10 bg-[#0B0F1A] p-5">
        <div className="max-w-2xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-cyan-400/25 bg-cyan-500/10 px-3 py-1 font-mono text-[11px] text-cyan-300">
            <KeyRound className="h-3.5 w-3.5" /> BYOK · BRING YOUR OWN KEY
          </div>
          <h1 className="mt-3 font-display text-2xl font-extrabold tracking-tight text-white">
            Proveedores de IA Externos (Código + Imágenes)
          </h1>
          <p className="mt-1.5 text-sm text-slate-300">
            Conecta tus propias API Keys de Google Gemini, Anthropic Claude, OpenAI, DeepSeek u OpenRouter para
            elevar la calidad del código HTML/CSS/JS y generar fotografía editorial original dentro de cada proyecto.
          </p>
        </div>

        <div className="flex flex-col items-end gap-2">
          <div className="inline-flex items-center gap-2 rounded-xl border border-emerald-400/25 bg-emerald-500/10 px-3 py-2 text-xs text-emerald-200">
            <ShieldCheck className="h-4 w-4 shrink-0 text-emerald-400" />
            <span>Keys locales en SQLite · Nunca en ZIPs ni respuestas GET</span>
          </div>
          <button
            type="button"
            onClick={loadProviders}
            className="inline-flex items-center gap-1.5 rounded-xl border border-white/10 bg-white/5 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-white/10"
          >
            <RefreshCw className="h-3.5 w-3.5" /> Actualizar estado
          </button>
        </div>
      </div>

      {/* Local Ollama GPU Baseline Card */}
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-white/10 bg-white/[0.03] px-5 py-4">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-emerald-500/15 text-emerald-300 ring-1 ring-emerald-400/30">
            <Bot className="h-5 w-5" />
          </div>
          <div>
            <p className="text-sm font-bold text-white">Motor Local Gratuito · Ollama GPU</p>
            <p className="text-xs text-slate-400">
              {health?.ollama.online
                ? `Activo en local (${health.ollama.models.slice(0, 3).join(', ') || 'modelos cargados'}) · Sin costo por token`
                : 'Offline — inicia Ollama para generación local sin API Key'}
            </p>
          </div>
        </div>
        <span
          className={`rounded-full px-3 py-1 font-mono text-[11px] font-semibold ${
            health?.ollama.online
              ? 'bg-emerald-500/15 text-emerald-300 ring-1 ring-emerald-400/30'
              : 'bg-white/5 text-slate-400 ring-1 ring-white/10'
          }`}
        >
          {health?.ollama.online ? 'ONLINE · LOCAL' : 'OFFLINE'}
        </span>
      </div>

      {error && (
        <div className="rounded-xl border border-rose-400/30 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">
          {error}
        </div>
      )}

      {/* Provider Cards Grid */}
      {loading ? (
        <div className="flex items-center gap-2 rounded-2xl border border-white/10 bg-[#0B0F1A] p-6 text-sm text-slate-300">
          <Loader2 className="h-4 w-4 animate-spin text-cyan-400" /> Cargando proveedores...
        </div>
      ) : (
        <div className="grid gap-4 md:grid-cols-2">
          {providers.map((p) => {
            const st = statusMap[p.provider_id];
            return (
              <div
                key={p.provider_id}
                className="flex flex-col justify-between rounded-2xl border border-white/10 bg-[#0B0F1A] p-5"
              >
                <div className="space-y-4">
                  <div className="flex items-start justify-between gap-3">
                    <div>
                      <h2 className="font-display text-base font-bold text-white">
                        {p.display_name}
                      </h2>
                      <div className="mt-1.5 flex flex-wrap gap-1.5">
                        {p.supports_code && (
                          <span className="inline-flex items-center gap-1 rounded-md bg-cyan-500/10 px-2 py-0.5 font-mono text-[10px] text-cyan-300 ring-1 ring-cyan-400/20">
                            <Code2 className="h-3 w-3" /> Código HTML/CSS/JS
                          </span>
                        )}
                        {p.supports_images && (
                          <span className="inline-flex items-center gap-1 rounded-md bg-amber-500/10 px-2 py-0.5 font-mono text-[10px] text-amber-300 ring-1 ring-amber-400/20">
                            <ImageIcon className="h-3 w-3" /> Imágenes HD
                          </span>
                        )}
                      </div>
                    </div>

                    <span
                      className={`rounded-full px-2.5 py-1 font-mono text-[10px] font-semibold ${
                        p.enabled
                          ? 'bg-emerald-500/15 text-emerald-300 ring-1 ring-emerald-400/30'
                          : 'bg-white/5 text-slate-400 ring-1 ring-white/10'
                      }`}
                    >
                      {p.enabled ? `ACTIVO (${p.masked_key})` : 'SIN KEY'}
                    </span>
                  </div>

                  {/* API Key Input */}
                  <div>
                    <label className="mb-1 block text-xs font-medium text-slate-300">
                      API Key {p.has_key ? `(guardada: ${p.masked_key})` : '(pega tu clave aquí)'}
                    </label>
                    <input
                      type="password"
                      autoComplete="off"
                      placeholder={p.has_key ? 'Dejar vacío para mantener la key actual' : 'sk-... / AIza...'}
                      value={draftKeys[p.provider_id] || ''}
                      onChange={(e) =>
                        setDraftKeys((prev) => ({ ...prev, [p.provider_id]: e.target.value }))
                      }
                      className="w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2 font-mono text-xs text-white placeholder:text-slate-500 focus:border-cyan-400/50 focus:outline-none"
                    />
                  </div>

                  {/* Models */}
                  <div className="grid gap-3 sm:grid-cols-2">
                    <div>
                      <label className="mb-1 block text-xs font-medium text-slate-300">
                        Modelo de Código
                      </label>
                      <select
                        value={draftCodeModels[p.provider_id] || p.code_model}
                        onChange={(e) =>
                          setDraftCodeModels((prev) => ({
                            ...prev,
                            [p.provider_id]: e.target.value,
                          }))
                        }
                        className="w-full rounded-xl border border-white/10 bg-black/50 px-2.5 py-2 font-mono text-xs text-white focus:border-cyan-400/50 focus:outline-none"
                      >
                        {p.code_models.map((m) => (
                          <option key={m} value={m} className="bg-slate-950">
                            {m}
                          </option>
                        ))}
                      </select>
                    </div>

                    {p.supports_images ? (
                      <div>
                        <label className="mb-1 block text-xs font-medium text-slate-300">
                          Modelo de Imágenes
                        </label>
                        <select
                          value={draftImgModels[p.provider_id] || p.image_model}
                          onChange={(e) =>
                            setDraftImgModels((prev) => ({
                              ...prev,
                              [p.provider_id]: e.target.value,
                            }))
                          }
                          className="w-full rounded-xl border border-white/10 bg-black/50 px-2.5 py-2 font-mono text-xs text-white focus:border-cyan-400/50 focus:outline-none"
                        >
                          {p.image_models.map((m) => (
                            <option key={m} value={m} className="bg-slate-950">
                              {m}
                            </option>
                          ))}
                        </select>
                      </div>
                    ) : (
                      <div>
                        <label className="mb-1 block text-xs font-medium text-slate-300">
                          Endpoint Base
                        </label>
                        <input
                          type="text"
                          value={draftBaseUrls[p.provider_id] || p.base_url}
                          onChange={(e) =>
                            setDraftBaseUrls((prev) => ({
                              ...prev,
                              [p.provider_id]: e.target.value,
                            }))
                          }
                          className="w-full rounded-xl border border-white/10 bg-black/40 px-2.5 py-2 font-mono text-xs text-slate-200 focus:border-cyan-400/50 focus:outline-none"
                        />
                      </div>
                    )}
                  </div>

                  {st && (
                    <div
                      className={`flex items-start gap-2 rounded-xl border px-3 py-2 text-xs ${
                        st.ok
                          ? 'border-emerald-400/30 bg-emerald-500/10 text-emerald-200'
                          : 'border-rose-400/30 bg-rose-500/10 text-rose-200'
                      }`}
                    >
                      {st.ok ? (
                        <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-emerald-400" />
                      ) : (
                        <XCircle className="mt-0.5 h-3.5 w-3.5 shrink-0 text-rose-400" />
                      )}
                      <span>{st.text}</span>
                    </div>
                  )}
                </div>

                <div className="mt-4 flex flex-wrap items-center gap-2 border-t border-white/10 pt-4">
                  <button
                    type="button"
                    disabled={savingId === p.provider_id}
                    onClick={() => handleSave(p, false)}
                    className="inline-flex items-center gap-1.5 rounded-xl bg-cyan-400 px-3.5 py-2 text-xs font-bold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
                  >
                    {savingId === p.provider_id ? (
                      <Loader2 className="h-3.5 w-3.5 animate-spin" />
                    ) : (
                      <KeyRound className="h-3.5 w-3.5" />
                    )}
                    Guardar
                  </button>

                  <button
                    type="button"
                    disabled={!p.has_key || testingId === p.provider_id}
                    onClick={() => handleTest(p.provider_id)}
                    className="inline-flex items-center gap-1.5 rounded-xl border border-white/15 bg-white/5 px-3 py-2 text-xs font-semibold text-white hover:bg-white/10 disabled:opacity-40"
                  >
                    {testingId === p.provider_id ? (
                      <Loader2 className="h-3.5 w-3.5 animate-spin" />
                    ) : (
                      <Wifi className="h-3.5 w-3.5 text-cyan-300" />
                    )}
                    Probar Conexión
                  </button>

                  {p.has_key && (
                    <button
                      type="button"
                      disabled={savingId === p.provider_id}
                      onClick={() => handleSave(p, true)}
                      className="ml-auto inline-flex items-center gap-1 rounded-xl border border-rose-400/25 bg-rose-500/10 px-2.5 py-2 text-xs font-semibold text-rose-200 hover:bg-rose-500/20"
                      title="Eliminar API Key guardada"
                    >
                      <Trash2 className="h-3.5 w-3.5" /> Limpiar Key
                    </button>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Action Studios: Enhance Code & Generate Images */}
      <div className="grid gap-4 lg:grid-cols-2">
        {/* Studio 1: Enhance Project Code */}
        <div className="rounded-2xl border border-white/10 bg-[#0B0F1A] p-5">
          <div className="flex items-center gap-2">
            <Sparkles className="h-4 w-4 text-cyan-400" />
            <h2 className="font-display text-base font-bold text-white">
              Potenciar Código de un Proyecto
            </h2>
          </div>
          <p className="mt-1 text-xs text-slate-400">
            Envía el HTML actual del proyecto a tu API externa elegida para refinar diseño,
            interacciones y layout. Cada ejecución guarda una nueva versión reversible.
          </p>

          <div className="mt-4 space-y-3">
            <div className="grid gap-3 sm:grid-cols-2">
              <div>
                <label className="mb-1 block text-xs font-medium text-slate-300">Proyecto</label>
                <select
                  value={enhanceSlug}
                  onChange={(e) => setEnhanceSlug(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/50 px-2.5 py-2 text-xs text-white"
                >
                  {projects.map((pr) => (
                    <option key={pr.slug} value={pr.slug} className="bg-slate-950">
                      {pr.name} ({pr.slug})
                    </option>
                  ))}
                </select>
              </div>
              <div>
                <label className="mb-1 block text-xs font-medium text-slate-300">
                  Proveedor IA Activo
                </label>
                <select
                  value={enhanceProvider}
                  onChange={(e) => setEnhanceProvider(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/50 px-2.5 py-2 text-xs text-white"
                >
                  <option value="" className="bg-slate-950">
                    {enabledCodeProviders.length
                      ? 'Selecciona proveedor...'
                      : 'Configura una API Key arriba'}
                  </option>
                  {enabledCodeProviders.map((ep) => (
                    <option key={ep.provider_id} value={ep.provider_id} className="bg-slate-950">
                      {ep.display_name} ({ep.code_model})
                    </option>
                  ))}
                </select>
              </div>
            </div>

            <div>
              <label className="mb-1 block text-xs font-medium text-slate-300">
                Instrucción de mejora
              </label>
              <textarea
                rows={3}
                value={enhanceInstruction}
                onChange={(e) => setEnhanceInstruction(e.target.value)}
                className="w-full rounded-xl border border-white/10 bg-black/40 p-3 text-xs text-white focus:border-cyan-400/50 focus:outline-none"
              />
            </div>

            {enhanceMsg && (
              <div
                className={`rounded-xl border px-3 py-2 text-xs ${
                  enhanceMsg.ok
                    ? 'border-emerald-400/30 bg-emerald-500/10 text-emerald-200'
                    : 'border-rose-400/30 bg-rose-500/10 text-rose-200'
                }`}
              >
                {enhanceMsg.text}
                {enhanceMsg.ok && enhanceSlug && (
                  <button
                    type="button"
                    onClick={() => onOpenInEditor(enhanceSlug)}
                    className="ml-2 underline hover:text-white"
                  >
                    Abrir en Editor →
                  </button>
                )}
              </div>
            )}

            <button
              type="button"
              disabled={enhancing || !enhanceSlug || !enhanceProvider}
              onClick={handleEnhance}
              className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-cyan-400 to-sky-400 px-4 py-2 text-xs font-bold text-slate-950 hover:opacity-95 disabled:opacity-40"
            >
              {enhancing ? (
                <Loader2 className="h-3.5 w-3.5 animate-spin" />
              ) : (
                <Sparkles className="h-3.5 w-3.5" />
              )}
              {enhancing ? 'Potenciando con IA externa...' : 'Potenciar Código ahora'}
            </button>
          </div>
        </div>

        {/* Studio 2: Generate Editorial Image */}
        <div className="rounded-2xl border border-white/10 bg-[#0B0F1A] p-5">
          <div className="flex items-center gap-2">
            <ImageIcon className="h-4 w-4 text-amber-300" />
            <h2 className="font-display text-base font-bold text-white">
              Generar Fotografía Editorial (assets/)
            </h2>
          </div>
          <p className="mt-1 text-xs text-slate-400">
            Crea imágenes originales con OpenAI (`gpt-image-1`) o Google Gemini (`imagen-3.0`) y
            guárdalas directamente en la carpeta `assets/` del proyecto.
          </p>

          <div className="mt-4 space-y-3">
            <div className="grid gap-3 sm:grid-cols-3">
              <div>
                <label className="mb-1 block text-xs font-medium text-slate-300">Proyecto</label>
                <select
                  value={imgSlug}
                  onChange={(e) => setImgSlug(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/50 px-2.5 py-2 text-xs text-white"
                >
                  {projects.map((pr) => (
                    <option key={pr.slug} value={pr.slug} className="bg-slate-950">
                      {pr.name}
                    </option>
                  ))}
                </select>
              </div>
              <div>
                <label className="mb-1 block text-xs font-medium text-slate-300">
                  Proveedor Imagen
                </label>
                <select
                  value={imgProvider}
                  onChange={(e) => setImgProvider(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/50 px-2.5 py-2 text-xs text-white"
                >
                  <option value="" className="bg-slate-950">
                    {enabledImageProviders.length
                      ? 'Selecciona...'
                      : 'Activa Gemini u OpenAI'}
                  </option>
                  {enabledImageProviders.map((ep) => (
                    <option key={ep.provider_id} value={ep.provider_id} className="bg-slate-950">
                      {ep.display_name}
                    </option>
                  ))}
                </select>
              </div>
              <div>
                <label className="mb-1 block text-xs font-medium text-slate-300">Archivo</label>
                <input
                  type="text"
                  value={imgFilename}
                  onChange={(e) => setImgFilename(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-2.5 py-2 font-mono text-xs text-white"
                />
              </div>
            </div>

            <div>
              <label className="mb-1 block text-xs font-medium text-slate-300">
                Prompt fotográfico (dirección de arte)
              </label>
              <textarea
                rows={3}
                value={imgPrompt}
                onChange={(e) => setImgPrompt(e.target.value)}
                className="w-full rounded-xl border border-white/10 bg-black/40 p-3 text-xs text-white focus:border-amber-400/50 focus:outline-none"
              />
            </div>

            {imgResult && (
              <div
                className={`rounded-xl border px-3 py-2 text-xs ${
                  imgResult.ok
                    ? 'border-emerald-400/30 bg-emerald-500/10 text-emerald-200'
                    : 'border-rose-400/30 bg-rose-500/10 text-rose-200'
                }`}
              >
                <p>{imgResult.text}</p>
                {imgResult.previewUrl && (
                  <img
                    src={imgResult.previewUrl}
                    alt="Imagen generada"
                    className="mt-2 max-h-40 rounded-lg border border-white/10 object-cover"
                  />
                )}
              </div>
            )}

            <button
              type="button"
              disabled={generatingImg || !imgSlug || !imgProvider}
              onClick={handleGenerateImage}
              className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-4 py-2 text-xs font-bold text-slate-950 hover:bg-amber-300 disabled:opacity-40"
            >
              {generatingImg ? (
                <Loader2 className="h-3.5 w-3.5 animate-spin" />
              ) : (
                <ImageIcon className="h-3.5 w-3.5" />
              )}
              {generatingImg ? 'Generando imagen HD...' : 'Generar Imagen en assets/'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
