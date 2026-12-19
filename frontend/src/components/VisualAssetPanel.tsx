import { useEffect, useState } from 'react';
import {
  Box,
  CheckCircle2,
  Cpu,
  Eye,
  Film,
  History,
  Image as ImageIcon,
  Pause,
  Play,
  RefreshCw,
  RotateCcw,
  Save,
  ShieldCheck,
  SlidersHorizontal,
  Smartphone,
  Sparkles,
  Upload,
} from 'lucide-react';
import { api } from '../api';
import { previewAssetUrl } from '../previewUrl';
import type {
  MediaAdapterStatus,
  ProjectVersion,
  VisualAssetItem,
  VisualProductionJob,
  VisualProjectBundle,
} from '../types';

interface Props {
  promptId: string;
  previewSlug: string | null;
  onPreviewMutated?: () => void;
}

const QUALITY_META: Record<string, { label: string; cls: string }> = {
  visually_approved: {
    label: 'Aprobado visualmente',
    cls: 'bg-emerald-500/20 text-emerald-300 ring-1 ring-emerald-400/30',
  },
  technically_integrated: {
    label: 'Integrado técnicamente',
    cls: 'bg-cyan-500/20 text-cyan-200 ring-1 ring-cyan-400/30',
  },
  pending_human_review: {
    label: 'Pendiente revisión humana',
    cls: 'bg-amber-500/20 text-amber-200 ring-1 ring-amber-400/30',
  },
};

function formatBytes(bytes: number): string {
  if (!bytes || bytes <= 0) return '0 B';
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

export function VisualAssetPanel({ promptId, previewSlug, onPreviewMutated }: Props) {
  const [bundle, setBundle] = useState<VisualProjectBundle | null>(null);
  const [versions, setVersions] = useState<ProjectVersion[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');
  const [busyId, setBusyId] = useState<string | null>(null);
  const [cacheBust, setCacheBust] = useState(0);
  const [compareMode, setCompareMode] = useState<'split' | 'before' | 'after' | 'mobile'>('split');
  const [adapters, setAdapters] = useState<MediaAdapterStatus[]>([]);
  const [queuePaused, setQueuePaused] = useState(false);
  const [queuePending, setQueuePending] = useState(0);
  const [queueJobs, setQueueJobs] = useState<VisualProductionJob[]>([]);

  // Editable artistic specification fields
  const [lightingType, setLightingType] = useState('');
  const [perspective, setPerspective] = useState('');
  const [composition, setComposition] = useState('');
  const [cameraMovement, setCameraMovement] = useState('');
  const [realismLevel, setRealismLevel] = useState('');
  const [scrollBehavior, setScrollBehavior] = useState('');
  const [materialsText, setMaterialsText] = useState('');
  const [savingSpec, setSavingSpec] = useState(false);

  const lookupKey = previewSlug || promptId;

  const loadData = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await api.getVisualProjectBundle(lookupKey);
      setBundle(data);
      const spec = data.specification || {};
      setLightingType(spec.lighting_type || '');
      setPerspective(spec.perspective || '');
      setComposition(spec.composition || '');
      setCameraMovement(spec.camera_movement || '');
      setRealismLevel(spec.realism_level || '');
      setScrollBehavior(spec.scroll_behavior || '');
      setMaterialsText((spec.materials || []).join(', '));
      if (data.project_slug) {
        try {
          const vres = await api.getProjectVersions(data.project_slug);
          setVersions(vres.versions || []);
        } catch {
          setVersions([]);
        }
      }
      try {
        const [adRes, qRes] = await Promise.all([
          api.getVisualAdapters(),
          api.listVisualQueue(20),
        ]);
        setAdapters(adRes.adapters || []);
        setQueuePaused(Boolean(qRes.paused));
        setQueuePending(qRes.pending_projects_without_assets || 0);
        setQueueJobs(qRes.items || []);
      } catch {
        // Non-blocking telemetry
      }
    } catch (e) {
      setError(e instanceof Error ? e.message : 'No se pudo cargar la ficha visual');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [lookupKey]);

  const handleSaveSpec = async () => {
    if (!bundle) return;
    setSavingSpec(true);
    setNotice('');
    setError('');
    try {
      const materials = materialsText
        .split(',')
        .map((m) => m.trim())
        .filter(Boolean);
      const updated = await api.updateVisualSpec(lookupKey, {
        lighting_type: lightingType.trim(),
        perspective: perspective.trim(),
        composition: composition.trim(),
        camera_movement: cameraMovement.trim(),
        realism_level: realismLevel.trim(),
        scroll_behavior: scrollBehavior.trim(),
        materials,
      });
      setBundle(updated);
      setNotice('Especificación artística actualizada y registrada.');
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Error guardando especificación');
    } finally {
      setSavingSpec(false);
    }
  };

  const handleRegenerate = async (asset: VisualAssetItem) => {
    setBusyId(asset.id);
    setNotice('');
    setError('');
    try {
      await api.regenerateVisualAsset(asset.id);
      setCacheBust((n) => n + 1);
      await loadData();
      onPreviewMutated?.();
      setNotice(`Activo "${asset.id}" regenerado (${asset.format}).`);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'No se pudo regenerar el activo');
    } finally {
      setBusyId(null);
    }
  };

  const handleReplaceImage = async (asset: VisualAssetItem, file: File) => {
    setBusyId(asset.id);
    setNotice('');
    setError('');
    try {
      const b64 = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => {
          const res = String(reader.result || '');
          resolve(res.includes(',') ? res.split(',')[1] : res);
        };
        reader.onerror = () => reject(new Error('No se pudo leer el archivo'));
        reader.readAsDataURL(file);
      });
      await api.replaceVisualAssetImage(asset.id, {
        filename: file.name,
        content_base64: b64,
      });
      setCacheBust((n) => n + 1);
      await loadData();
      onPreviewMutated?.();
      setNotice(`Imagen "${asset.id}" sustituida y optimizada a WebP.`);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Error sustituyendo la imagen');
    } finally {
      setBusyId(null);
    }
  };

  const handleQualityChange = async (asset: VisualAssetItem, qualityStatus: string) => {
    setBusyId(asset.id);
    setNotice('');
    setError('');
    try {
      await api.updateVisualAssetQuality(asset.id, qualityStatus);
      await loadData();
      setNotice(`Estado de calidad actualizado a "${qualityStatus}".`);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Error actualizando calidad');
    } finally {
      setBusyId(null);
    }
  };

  const handleRestoreVersion = async (versionNum: number) => {
    if (!bundle?.project_slug) return;
    setBusyId(`ver-${versionNum}`);
    setNotice('');
    setError('');
    try {
      await api.restoreProjectVersion(bundle.project_slug, versionNum);
      await loadData();
      onPreviewMutated?.();
      setNotice(`Versión v${versionNum} recuperada en ${bundle.project_slug}.`);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Error restaurando versión');
    } finally {
      setBusyId(null);
    }
  };

  if (loading) {
    return (
      <div className="flex min-h-[320px] items-center justify-center rounded-xl border border-white/10 bg-white/[0.02] p-6 text-sm text-slate-400">
        Cargando especificación artística y catálogo de activos propios...
      </div>
    );
  }

  if (!bundle) {
    return (
      <div className="rounded-xl border border-amber-500/30 bg-amber-500/10 p-4 text-xs text-amber-200">
        {error || 'Este recurso aún no tiene especificación visual registrada.'}
      </div>
    );
  }

  const slug = bundle.project_slug;
  const beforePath = bundle.before_after?.before_poster || 'assets/posters/before-snapshot.webp';
  const afterPath = bundle.before_after?.after_poster || 'assets/posters/after-snapshot.webp';
  const mobilePath = bundle.before_after?.after_mobile_poster || '';
  const hasComparison = Boolean(slug && (bundle.before_after?.before_poster || bundle.before_after?.after_poster));

  const handleToggleQueuePause = async () => {
    try {
      const res = queuePaused ? await api.resumeVisualQueue() : await api.pauseVisualQueue();
      setQueuePaused(Boolean(res.paused));
      setNotice(res.paused ? 'Cola multimedia pausada.' : 'Cola multimedia reanudada.');
    } catch (e) {
      setError(e instanceof Error ? e.message : 'No se pudo cambiar estado de la cola');
    }
  };

  const handleEnqueueNext = async () => {
    try {
      const res = await api.enqueueNextVisualBatch(5, 'progressive_ui_batch');
      setNotice(`Encolados ${res.enqueued_count} proyectos prioritarios pendientes.`);
      await loadData();
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Error encolando lote');
    }
  };

  const handleRetryJob = async (jobId: string) => {
    try {
      await api.retryVisualJob(jobId);
      setNotice(`Trabajo ${jobId} reencolado.`);
      await loadData();
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Error reintentando trabajo');
    }
  };

  return (
    <div className="flex flex-col gap-5">
      {notice && (
        <div className="flex items-center gap-2 rounded-xl border border-emerald-500/30 bg-emerald-500/10 px-3.5 py-2.5 text-xs text-emerald-200">
          <CheckCircle2 className="h-4 w-4 shrink-0" />
          <span>{notice}</span>
        </div>
      )}
      {error && (
        <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 px-3.5 py-2.5 text-xs text-rose-200">
          {error}
        </div>
      )}

      {/* Before / After visual comparison */}
      {hasComparison && slug && (
        <section className="rounded-xl border border-white/10 bg-white/[0.02] p-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-cyan-300">
              <Eye className="h-4 w-4" /> Comparación Visual Antes y Después
            </div>
            <div className="flex items-center gap-1 rounded-lg border border-white/10 bg-black/40 p-1 text-xs">
              {(['split', 'before', 'after', ...(mobilePath ? ['mobile'] : [])] as ('split' | 'before' | 'after' | 'mobile')[]).map((m) => (
                <button
                  key={m}
                  type="button"
                  onClick={() => setCompareMode(m)}
                  className={`inline-flex items-center gap-1 rounded-md px-2.5 py-1 transition ${
                    compareMode === m
                      ? 'bg-cyan-400/20 font-medium text-cyan-200'
                      : 'text-slate-400 hover:text-white'
                  }`}
                >
                  {m === 'mobile' && <Smartphone className="h-3 w-3" />}
                  {m === 'split' ? 'Lado a lado' : m === 'before' ? 'Antes' : m === 'after' ? 'Después' : 'Móvil 390px'}
                </button>
              ))}
            </div>
          </div>

          <div
            className={`mt-3 grid gap-3 ${
              compareMode === 'split'
                ? mobilePath
                  ? 'grid-cols-1 md:grid-cols-3'
                  : 'grid-cols-1 md:grid-cols-2'
                : 'grid-cols-1'
            }`}
          >
            {(compareMode === 'split' || compareMode === 'before') && (
              <figure className="overflow-hidden rounded-xl border border-white/10 bg-black/50">
                <figcaption className="border-b border-white/10 px-3 py-1.5 font-mono text-[11px] text-slate-300">
                  ANTES · Versión original preservada
                </figcaption>
                <img
                  src={previewAssetUrl(slug, String(beforePath), cacheBust)}
                  alt="Captura antes de mejora visual"
                  className="aspect-video w-full object-cover"
                  loading="lazy"
                />
              </figure>
            )}
            {(compareMode === 'split' || compareMode === 'after') && (
              <figure className="overflow-hidden rounded-xl border border-cyan-400/30 bg-black/50">
                <figcaption className="border-b border-cyan-400/20 px-3 py-1.5 font-mono text-[11px] text-cyan-200">
                  DESPUÉS · Escritorio 1440×900
                </figcaption>
                <img
                  src={previewAssetUrl(slug, String(afterPath), cacheBust)}
                  alt="Captura después de mejora visual"
                  className="aspect-video w-full object-cover"
                  loading="lazy"
                />
              </figure>
            )}
            {mobilePath && (compareMode === 'split' || compareMode === 'mobile') && (
              <figure className="overflow-hidden rounded-xl border border-violet-400/30 bg-black/50">
                <figcaption className="border-b border-violet-400/20 px-3 py-1.5 font-mono text-[11px] text-violet-200">
                  DESPUÉS · Vista Móvil 390×844
                </figcaption>
                <div className="flex justify-center bg-[#05060a] p-2">
                  <img
                    src={previewAssetUrl(slug, String(mobilePath), cacheBust)}
                    alt="Captura móvil después de mejora visual"
                    className="max-h-56 rounded-md object-contain"
                    loading="lazy"
                  />
                </div>
              </figure>
            )}
          </div>
        </section>
      )}

      {/* Assets catalog */}
      <section className="rounded-xl border border-white/10 bg-white/[0.02] p-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-cyan-300">
            <Sparkles className="h-4 w-4" /> Activos Propios Registrados ({bundle.assets.length})
          </div>
          <span className="rounded-full bg-white/5 px-2.5 py-0.5 font-mono text-[11px] text-slate-300">
            Prioridad: {bundle.priority_tier}
          </span>
        </div>

        {bundle.assets.length === 0 ? (
          <div className="mt-3 rounded-lg border border-dashed border-white/15 bg-black/30 p-4 text-xs text-slate-400">
            <p>
              Este diseño tiene su especificación artística extraída y necesita:{' '}
              <strong className="text-slate-200">
                {(bundle.required_assets || []).join(', ') || 'recursos visuales básicos'}
              </strong>
              . Aún está pendiente en la cola de producción multimedia.
            </p>
          </div>
        ) : (
          <div className="mt-3 grid grid-cols-1 gap-3 md:grid-cols-2">
            {bundle.assets.map((asset) => {
              const assetUrl = slug
                ? previewAssetUrl(slug, asset.local_path, cacheBust)
                : '';
              const isVideo = asset.asset_type === 'video' || asset.format === 'MP4' || asset.format === 'WEBM';
              const is3D = asset.asset_type === 'model_3d' || asset.format === 'GLB' || asset.format === 'GLTF';
              const isImg =
                !isVideo &&
                !is3D &&
                ['WEBP', 'PNG', 'JPG', 'JPEG', 'AVIF', 'SVG'].includes(
                  (asset.format || '').toUpperCase()
                );
              const qMeta = QUALITY_META[asset.quality_status] || {
                label: asset.quality_status,
                cls: 'bg-white/10 text-slate-200',
              };
              const isBusy = busyId === asset.id;

              return (
                <div
                  key={asset.id}
                  className="flex flex-col justify-between gap-3 rounded-xl border border-white/10 bg-black/40 p-3"
                >
                  <div>
                    <div className="flex flex-wrap items-center justify-between gap-1.5">
                      <span className="inline-flex items-center gap-1 rounded-md bg-white/10 px-2 py-0.5 font-mono text-[10px] uppercase text-slate-200">
                        {isVideo ? (
                          <Film className="h-3 w-3 text-cyan-300" />
                        ) : is3D ? (
                          <Box className="h-3 w-3 text-violet-300" />
                        ) : (
                          <ImageIcon className="h-3 w-3 text-emerald-300" />
                        )}
                        {asset.asset_type} · {asset.format}
                      </span>
                      <span className={`rounded-full px-2 py-0.5 text-[10px] font-medium ${qMeta.cls}`}>
                        {qMeta.label}
                      </span>
                    </div>

                    {/* Visual media preview */}
                    <div className="mt-2.5 overflow-hidden rounded-lg border border-white/10 bg-[#05060a]">
                      {isImg && assetUrl && (
                        <img
                          src={assetUrl}
                          alt={asset.generation_prompt}
                          className="h-36 w-full object-cover"
                          loading="lazy"
                        />
                      )}
                      {isVideo && assetUrl && (
                        <video
                          src={assetUrl}
                          controls
                          muted
                          playsInline
                          preload="metadata"
                          className="h-36 w-full object-cover"
                        />
                      )}
                      {is3D && (
                        <div className="flex h-36 flex-col items-center justify-center gap-1.5 p-3 text-center">
                          <Box className="h-8 w-8 text-violet-300" />
                          <span className="font-mono text-[11px] text-slate-200">
                            {asset.local_path}
                          </span>
                          <span className="text-[11px] text-slate-400">
                            Modelo 3D binario glTF 2.0 PBR ({formatBytes(asset.size_bytes)})
                          </span>
                        </div>
                      )}
                    </div>

                    <p className="mt-2 text-xs text-slate-200">{asset.generation_prompt}</p>
                    <div className="mt-1.5 flex flex-wrap gap-x-3 gap-y-1 font-mono text-[10px] text-slate-400">
                      <span>Motor: {asset.engine_used}</span>
                      <span>Modelo: {asset.model_used}</span>
                      {asset.resolution && <span>Res: {asset.resolution}</span>}
                      {asset.duration_sec > 0 && <span>Dur: {asset.duration_sec}s</span>}
                      <span>Peso: {formatBytes(asset.size_bytes)}</span>
                    </div>
                    <p className="mt-1 flex items-center gap-1 text-[10px] text-emerald-300/80">
                      <ShieldCheck className="h-3 w-3 shrink-0" />
                      {asset.provenance_and_rights}
                    </p>
                  </div>

                  {/* Asset Actions */}
                  <div className="flex flex-wrap items-center justify-between gap-2 border-t border-white/10 pt-2.5">
                    <div className="flex items-center gap-1.5">
                      <button
                        type="button"
                        disabled={isBusy}
                        onClick={() => handleRegenerate(asset)}
                        className="inline-flex items-center gap-1 rounded-lg border border-white/15 bg-white/5 px-2.5 py-1 text-[11px] text-slate-200 hover:bg-white/10 disabled:opacity-50"
                      >
                        <RefreshCw className={`h-3 w-3 ${isBusy ? 'animate-spin' : ''}`} />
                        Regenerar
                      </button>

                      {isImg && asset.format !== 'SVG' && (
                        <label className="inline-flex cursor-pointer items-center gap-1 rounded-lg border border-cyan-400/30 bg-cyan-500/10 px-2.5 py-1 text-[11px] text-cyan-200 hover:bg-cyan-500/20">
                          <Upload className="h-3 w-3" />
                          Sustituir
                          <input
                            type="file"
                            accept="image/png,image/jpeg,image/webp"
                            className="hidden"
                            disabled={isBusy}
                            onChange={(e) => {
                              const file = e.target.files?.[0];
                              if (file) handleReplaceImage(asset, file);
                              e.target.value = '';
                            }}
                          />
                        </label>
                      )}
                    </div>

                    <select
                      aria-label={`Estado de calidad para ${asset.id}`}
                      value={asset.quality_status}
                      disabled={isBusy}
                      onChange={(e) => handleQualityChange(asset, e.target.value)}
                      className="rounded-lg border border-white/15 bg-slate-950 px-2 py-1 text-[11px] text-slate-200"
                    >
                      <option value="technically_integrated">Integrado técnicamente</option>
                      <option value="pending_human_review">Pendiente revisión humana</option>
                      <option value="visually_approved">Aprobado visualmente</option>
                    </select>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </section>

      {/* Artistic Specification Editor */}
      <section className="rounded-xl border border-white/10 bg-white/[0.02] p-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-sky-300">
            <SlidersHorizontal className="h-4 w-4" /> Especificación Artística Editable
          </div>
          <button
            type="button"
            disabled={savingSpec}
            onClick={handleSaveSpec}
            className="inline-flex items-center gap-1.5 rounded-lg bg-cyan-400 px-3 py-1.5 text-xs font-semibold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
          >
            <Save className="h-3.5 w-3.5" />
            {savingSpec ? 'Guardando...' : 'Guardar especificación'}
          </button>
        </div>

        <div className="mt-3 grid grid-cols-1 gap-3 sm:grid-cols-2">
          <label className="flex flex-col gap-1 text-[11px] text-slate-300">
            Iluminación
            <input
              value={lightingType}
              onChange={(e) => setLightingType(e.target.value)}
              className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1.5 text-xs text-white"
            />
          </label>
          <label className="flex flex-col gap-1 text-[11px] text-slate-300">
            Perspectiva / Encuadre
            <input
              value={perspective}
              onChange={(e) => setPerspective(e.target.value)}
              className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1.5 text-xs text-white"
            />
          </label>
          <label className="flex flex-col gap-1 text-[11px] text-slate-300">
            Composición
            <input
              value={composition}
              onChange={(e) => setComposition(e.target.value)}
              className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1.5 text-xs text-white"
            />
          </label>
          <label className="flex flex-col gap-1 text-[11px] text-slate-300">
            Movimiento de cámara
            <input
              value={cameraMovement}
              onChange={(e) => setCameraMovement(e.target.value)}
              className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1.5 text-xs text-white"
            />
          </label>
          <label className="flex flex-col gap-1 text-[11px] text-slate-300">
            Nivel de realismo
            <input
              value={realismLevel}
              onChange={(e) => setRealismLevel(e.target.value)}
              className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1.5 text-xs text-white"
            />
          </label>
          <label className="flex flex-col gap-1 text-[11px] text-slate-300">
            Comportamiento al scroll
            <input
              value={scrollBehavior}
              onChange={(e) => setScrollBehavior(e.target.value)}
              className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1.5 text-xs text-white"
            />
          </label>
          <label className="flex flex-col gap-1 text-[11px] text-slate-300 sm:col-span-2">
            Materiales (separados por coma)
            <input
              value={materialsText}
              onChange={(e) => setMaterialsText(e.target.value)}
              className="rounded-lg border border-white/10 bg-black/50 px-2.5 py-1.5 text-xs text-white"
            />
          </label>
        </div>
      </section>

      {/* Version History & Restore */}
      {versions.length > 0 && (
        <section className="rounded-xl border border-white/10 bg-white/[0.02] p-4">
          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-300">
            <History className="h-4 w-4 text-cyan-300" /> Versiones Preservadas ({versions.length})
          </div>
          <div className="mt-2.5 flex flex-col gap-2">
            {versions.slice(0, 6).map((v) => (
              <div
                key={v.id}
                className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-white/10 bg-black/40 px-3 py-2 text-xs"
              >
                <div className="min-w-0">
                  <span className="font-mono font-semibold text-cyan-300">v{v.version}</span>
                  <span className="ml-2 text-slate-300">{v.instruction || v.engine_used}</span>
                  <span className="ml-2 font-mono text-[10px] text-slate-500">
                    ({formatBytes(v.bytes)})
                  </span>
                </div>
                <button
                  type="button"
                  disabled={busyId === `ver-${v.version}`}
                  onClick={() => handleRestoreVersion(v.version)}
                  className="inline-flex items-center gap-1 rounded-lg border border-white/15 bg-white/5 px-2.5 py-1 text-[11px] text-slate-200 hover:bg-white/10"
                >
                  <RotateCcw className="h-3 w-3" /> Recuperar v{v.version}
                </button>
              </div>
            ))}
          </div>
        </section>
      )}
      {/* Adapters & Multimedia Production Queue (Engine 2.0) */}
      {adapters.length > 0 && (
        <section className="rounded-xl border border-white/10 bg-white/[0.02] p-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-violet-300">
              <Cpu className="h-4 w-4" /> Motores Verificados y Cola Multimedia ({queuePending} pendientes)
            </div>
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={handleToggleQueuePause}
                className="inline-flex items-center gap-1 rounded-lg border border-white/15 bg-white/5 px-2.5 py-1 text-[11px] text-slate-200 hover:bg-white/10"
              >
                {queuePaused ? <Play className="h-3 w-3 text-emerald-300" /> : <Pause className="h-3 w-3 text-amber-300" />}
                {queuePaused ? 'Reanudar cola' : 'Pausar cola'}
              </button>
              <button
                type="button"
                onClick={handleEnqueueNext}
                className="inline-flex items-center gap-1 rounded-lg border border-cyan-400/30 bg-cyan-500/10 px-2.5 py-1 text-[11px] text-cyan-200 hover:bg-cyan-500/20"
              >
                Encolar +5 prioritarios
              </button>
            </div>
          </div>

          <div className="mt-3 grid grid-cols-1 gap-2 sm:grid-cols-2">
            {adapters.map((ad) => (
              <div key={ad.id} className="rounded-lg border border-white/10 bg-black/35 p-2.5 text-[11px]">
                <div className="flex items-center justify-between gap-2">
                  <span className="font-semibold text-slate-100">{ad.name}</span>
                  <span
                    className={`rounded-full px-2 py-0.5 font-mono text-[10px] ${
                      ad.verified_working
                        ? 'bg-emerald-500/20 text-emerald-300'
                        : 'bg-slate-600/30 text-slate-400'
                    }`}
                  >
                    {ad.status}
                  </span>
                </div>
                <p className="mt-1 text-slate-400">{ad.details}</p>
              </div>
            ))}
          </div>

          {queueJobs.length > 0 && (
            <div className="mt-3 space-y-1.5">
              <p className="font-mono text-[10px] uppercase tracking-wider text-slate-400">
                Últimos trabajos de producción ({queueJobs.length})
              </p>
              {queueJobs.slice(0, 5).map((jb) => (
                <div
                  key={jb.id}
                  className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-[11px]"
                >
                  <span className="font-mono text-slate-200">
                    {jb.project_slug} · <span className="text-cyan-300">{jb.status}</span> · {jb.duration_ms}ms · {jb.files_produced.length} archivos
                  </span>
                  {jb.status === 'error' && (
                    <button
                      type="button"
                      onClick={() => handleRetryJob(jb.id)}
                      className="rounded border border-amber-400/30 bg-amber-500/10 px-2 py-0.5 text-[10px] text-amber-200"
                    >
                      Reintentar
                    </button>
                  )}
                </div>
              ))}
            </div>
          )}
        </section>
      )}
    </div>
  );
}
