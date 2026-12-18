import { useState } from 'react';
import {
  AlertCircle,
  Bot,
  Check,
  Cpu,
  FileText,
  Layers,
  RefreshCw,
  Sparkles,
  Trash2,
  Upload,
  Wand2,
} from 'lucide-react';
import { api } from '../api';
import {
  REFERENCE_TRAITS,
  type HealthResponse,
  type IngestAnalysisResponse,
  type ProjectItem,
  type PromptItem,
  type RecommendationItem,
  type SelectedReference,
  type UploadedDoc,
} from '../types';

interface Props {
  health: HealthResponse | null;
  selectedRefs: SelectedReference[];
  onToggleTrait: (promptId: string, traitId: string) => void;
  onRemoveRef: (promptId: string) => void;
  onReplaceRefs: (refs: SelectedReference[]) => void;
  onGoToLibrary: () => void;
  onProjectCreated: (project: ProjectItem) => void;
}

export function ComposerView({
  health,
  selectedRefs,
  onToggleTrait,
  onRemoveRef,
  onReplaceRefs,
  onGoToLibrary,
  onProjectCreated,
}: Props) {
  const [companyName, setCompanyName] = useState('');
  const [industry, setIndustry] = useState('Tecnología & Software');
  const [tagline, setTagline] = useState('');
  const [description, setDescription] = useState('');
  const [targetAudience, setTargetAudience] = useState('Empresas B2B y directivos técnicos');
  const [visualIdentity, setVisualIdentity] = useState('Dark Luxury, Liquid Glass, Minimalist');
  const [requiredFeatures, setRequiredFeatures] = useState('Dashboard, Hero, Pricing, Form');
  const [preferredTech, setPreferredTech] = useState('React, Tailwind CSS, HTML5 Canvas');
  const [animationPref, setAnimationPref] = useState('Scroll-Scrubbing, Hover Micro-interactions');
  const [servicesText, setServicesText] = useState(
    'Arquitectura Digital\nAutomatización con IA\nExperiencias Web Interactivas'
  );
  const [contactEmail, setContactEmail] = useState('contacto@empresa.com');
  const [contactPhone, setContactPhone] = useState('+57 300 000 0000');
  const [primaryColor, setPrimaryColor] = useState('#05060A');
  const [accentColor, setAccentColor] = useState('#22D3EE');
  const [language, setLanguage] = useState<'es' | 'en'>('es');
  const [engine, setEngine] = useState<'ollama' | 'antigravity_local' | 'template_blueprint'>(
    'antigravity_local'
  );
  const preferredModel =
    health?.ollama.models.find((m) => m.includes('qwen2.5-coder')) ||
    health?.ollama.models.find((m) => m.includes('gemma')) ||
    health?.ollama.models[0] ||
    'gemma4:e2b';
  const [ollamaModel, setOllamaModel] = useState(preferredModel);
  const [documents, setDocuments] = useState<UploadedDoc[]>([]);
  const [ingestResult, setIngestResult] = useState<IngestAnalysisResponse | null>(null);
  const [ingesting, setIngesting] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');

  // Intelligent Recommendations state
  const [recScope, setRecScope] = useState<'all' | 'pages' | 'components'>('all');
  const [recLoading, setRecLoading] = useState(false);
  const [recs, setRecs] = useState<RecommendationItem[]>([]);
  const [alternatives, setAlternatives] = useState<RecommendationItem[]>([]);
  const [recModel, setRecModel] = useState<string>('');

  const handleSmartIngestUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files || []).slice(0, 6);
    if (!files.length) return;
    setIngesting(true);
    setError('');
    try {
      const encoded = await Promise.all(
        files.map(
          (file) =>
            new Promise<{ filename: string; content_base64: string }>((resolve, reject) => {
              const reader = new FileReader();
              reader.onload = () => {
                const res = String(reader.result || '');
                const b64 = res.includes(',') ? res.split(',', 2)[1] : res;
                resolve({ filename: file.name, content_base64: b64 });
              };
              reader.onerror = () => reject(new Error(`No se pudo leer ${file.name}`));
              reader.readAsDataURL(file);
            })
        )
      );

      const analysis = await api.analyzeDocuments(encoded);
      setIngestResult(analysis);

      // Auto-populate ONLY detected fields (never invent missing fields)
      const st = analysis.structured;
      if (st.brand_identity.company_name) setCompanyName(st.brand_identity.company_name);
      if (st.brand_identity.tagline) setTagline(st.brand_identity.tagline);
      if (st.brand_identity.colors.length) setAccentColor(st.brand_identity.colors[0]);
      if (st.sector) setIndustry(st.sector);
      if (st.services.length) setServicesText(st.services.join('\n'));
      if (st.target_audience.length) setTargetAudience(st.target_audience.join(', '));
      if (st.functional_requirements.length) setRequiredFeatures(st.functional_requirements.join(', '));
      if (st.contact_info.emails.length) setContactEmail(st.contact_info.emails[0]);
      if (st.contact_info.phones.length) setContactPhone(st.contact_info.phones[0]);
      if (st.page_content.length && !description) {
        setDescription(st.page_content.slice(0, 3).join(' '));
      }

      if (analysis.raw_excerpt) {
        const docNames = analysis.files_processed.map((f) => f.filename).join(', ');
        setDocuments((prev) => [
          ...prev,
          { filename: docNames || files[0].name, content: analysis.raw_excerpt },
        ]);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error analizando documentos');
    } finally {
      setIngesting(false);
      e.target.value = '';
    }
  };

  const handleRecommend = async () => {
    setError('');
    const desc = description.trim() || `${companyName || 'Empresa moderna'} en el sector ${industry}`;
    setRecLoading(true);
    try {
      const res = await api.getRecommendations({
        description: desc,
        sector: industry,
        target_audience: targetAudience,
        visual_identity: visualIdentity,
        required_features: requiredFeatures.split(',').map((s) => s.trim()).filter(Boolean),
        technologies: preferredTech.split(',').map((s) => s.trim()).filter(Boolean),
        animation_preference: animationPref,
        scope: recScope,
        top_k: 5,
      });
      setRecs(res.recommendations);
      setAlternatives(res.alternatives);
      setRecModel(res.embedding_model);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error consultando recomendaciones IA');
    } finally {
      setRecLoading(false);
    }
  };

  const handleSwapRecommendation = (idx: number) => {
    if (alternatives.length === 0) return;
    const [nextAlt, ...restAlts] = alternatives;
    const oldRec = recs[idx];
    const nextRecs = [...recs];
    nextRecs[idx] = nextAlt;
    setRecs(nextRecs);
    setAlternatives([...restAlts, oldRec]);
  };

  const handleApplyRecommendations = (count = 4) => {
    const chosen: SelectedReference[] = recs.slice(0, Math.min(5, count)).map((r) => ({
      prompt: r.prompt as PromptItem,
      traits: r.suggested_traits.length ? r.suggested_traits : ['cover', 'colors', 'overall_style'],
    }));
    onReplaceRefs(chosen);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    if (companyName.trim().length < 2) {
      setError('Ingresa el nombre de la empresa (mínimo 2 caracteres).');
      return;
    }
    if (description.trim().length < 10) {
      setError('Describe brevemente la propuesta de valor (mínimo 10 caracteres).');
      return;
    }
    setSubmitting(true);
    try {
      const services = servicesText
        .split('\n')
        .map((s) => s.trim())
        .filter(Boolean);

      const res = await api.composeProject({
        company_name: companyName.trim(),
        industry: industry.trim(),
        tagline: tagline.trim(),
        description: description.trim(),
        services,
        contact_email: contactEmail.trim(),
        contact_phone: contactPhone.trim(),
        primary_color: primaryColor,
        accent_color: accentColor,
        language,
        engine,
        ollama_model: engine === 'ollama' ? ollamaModel : undefined,
        references: selectedRefs.map((r) => ({
          prompt_id: r.prompt.id,
          traits: r.traits,
        })),
        documents,
      });
      onProjectCreated(res.project);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error generando el proyecto');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <p className="font-mono text-xs uppercase tracking-widest text-cyan-400">
          Ingesta Inteligente &amp; Compositor IA · Fase 03
        </p>
        <h1 className="mt-1 font-display text-2xl font-bold tracking-tight text-white sm:text-3xl">
          Crear Nuevo Proyecto Web Empresarial
        </h1>
        <p className="mt-1 text-sm text-slate-400">
          Importa PDF, DOCX, Markdown, TXT, JSON, CSV o logotipos; extrae automáticamente la
          estructura empresarial sin inventar datos faltantes y combina hasta 5 referencias.
        </p>
      </div>

      {/* Phase 03: Smart Content Ingestion Panel */}
      <div className="glass-panel space-y-4 rounded-2xl border-emerald-400/20 p-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="flex items-center gap-2 font-display text-base font-bold text-white">
              <FileText className="h-4 w-4 text-emerald-300" />
              Ingesta Inteligente de Contenido (PDF, DOCX, MD, TXT, JSON, CSV, Imágenes/Logos)
            </h2>
            <p className="text-xs text-slate-400">
              Estructura los 9 bloques corporativos y señala exactamente qué datos faltan sin inventar información.
            </p>
          </div>
          <label className="inline-flex cursor-pointer items-center gap-2 rounded-xl bg-emerald-400 px-4 py-2 text-xs font-bold text-slate-950 hover:bg-emerald-300">
            <Upload className="h-3.5 w-3.5" />
            {ingesting ? 'Analizando archivos...' : 'Importar y Analizar Documentos'}
            <input
              type="file"
              accept=".pdf,.docx,.md,.txt,.json,.csv,.png,.jpg,.jpeg,.webp,.svg"
              multiple
              onChange={handleSmartIngestUpload}
              className="hidden"
            />
          </label>
        </div>

        {ingestResult && (
          <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
            <div className="space-y-2 rounded-xl border border-white/10 bg-black/40 p-3.5 lg:col-span-7">
              <p className="font-mono text-[11px] font-semibold uppercase text-emerald-300">
                Información Extraída ({ingestResult.files_processed.length} docs · {ingestResult.assets.length} imágenes)
              </p>
              <div className="grid grid-cols-1 gap-2 text-xs text-slate-300 sm:grid-cols-2">
                <div>
                  <span className="text-slate-500">Marca:</span>{' '}
                  <strong className="text-white">
                    {ingestResult.structured.brand_identity.company_name || 'No detectado'}
                  </strong>
                </div>
                <div>
                  <span className="text-slate-500">Sector:</span>{' '}
                  <strong className="text-white">{ingestResult.structured.sector || 'No detectado'}</strong>
                </div>
                <div>
                  <span className="text-slate-500">Servicios:</span>{' '}
                  {ingestResult.structured.services.length} detectados
                </div>
                <div>
                  <span className="text-slate-500">Productos:</span>{' '}
                  {ingestResult.structured.products.length} detectados
                </div>
                <div>
                  <span className="text-slate-500">Contacto:</span>{' '}
                  {ingestResult.structured.contact_info.emails[0] || 'Sin correo'} ·{' '}
                  {ingestResult.structured.contact_info.phones[0] || 'Sin teléfono'}
                </div>
                <div>
                  <span className="text-slate-500">Requisitos:</span>{' '}
                  {ingestResult.structured.functional_requirements.length} detectados
                </div>
              </div>
              {ingestResult.assets.length > 0 && (
                <div className="flex flex-wrap items-center gap-2 pt-1">
                  {ingestResult.assets.map((a) => (
                    <div
                      key={a.filename}
                      className="flex items-center gap-2 rounded-lg border border-white/10 bg-white/5 px-2 py-1 text-[11px]"
                    >
                      <img src={a.data_uri} alt={a.filename} className="h-5 w-5 rounded object-contain" />
                      <span>{a.filename}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>

            <div className="rounded-xl border border-amber-400/30 bg-amber-500/10 p-3.5 lg:col-span-5">
              <p className="flex items-center gap-1.5 font-mono text-[11px] font-semibold uppercase text-amber-300">
                <AlertCircle className="h-3.5 w-3.5" />
                Datos Faltantes (Sin Inventar · {ingestResult.missing_fields.length})
              </p>
              {ingestResult.missing_fields.length === 0 ? (
                <p className="mt-2 text-xs text-emerald-200">
                  Documentación completa: todos los campos empresariales fueron detectados.
                </p>
              ) : (
                <ul className="mt-2 max-h-28 space-y-1 overflow-y-auto text-[11px] text-amber-100/90">
                  {ingestResult.missing_fields.map((mf) => (
                    <li key={mf}>• {mf}</li>
                  ))}
                </ul>
              )}
            </div>
          </div>
        )}
      </div>

      {/* Intelligent Recommendations Panel */}
      <div className="glass-panel space-y-4 rounded-2xl border-cyan-400/20 p-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="flex items-center gap-2 font-display text-base font-bold text-white">
              <Sparkles className="h-4 w-4 text-cyan-300" />
              Recomendaciones Inteligentes (Páginas y Componentes · Embeddings)
            </h2>
            <p className="text-xs text-slate-400">
              Extrae Navbar, Hero, Colores, Tipografías, Animaciones, Galerías, Formularios, Dashboards y Layout.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <select
              value={recScope}
              onChange={(e) => setRecScope(e.target.value as 'all' | 'pages' | 'components')}
              aria-label="Alcance de recomendaciones"
              className="rounded-xl border border-white/10 bg-black/45 px-3 py-2 text-xs text-slate-200 focus:border-cyan-400 focus:outline-none"
            >
              <option value="all">Páginas y Componentes</option>
              <option value="pages">Solo Páginas Completas</option>
              <option value="components">Solo Componentes Individuales</option>
            </select>
            <button
              type="button"
              onClick={handleRecommend}
              disabled={recLoading}
              className="inline-flex items-center gap-2 rounded-xl bg-cyan-400 px-4 py-2 text-xs font-bold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
            >
              <Sparkles className="h-3.5 w-3.5" />
              {recLoading ? 'Calculando similitud...' : 'Recomendar 5 Diseños con IA'}
            </button>
          </div>
        </div>

        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-5">
          <input
            type="text"
            value={targetAudience}
            onChange={(e) => setTargetAudience(e.target.value)}
            placeholder="Público objetivo"
            aria-label="Público objetivo"
            className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
          />
          <input
            type="text"
            value={visualIdentity}
            onChange={(e) => setVisualIdentity(e.target.value)}
            placeholder="Identidad visual"
            aria-label="Identidad visual"
            className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
          />
          <input
            type="text"
            value={requiredFeatures}
            onChange={(e) => setRequiredFeatures(e.target.value)}
            placeholder="Funcionalidades (coma)"
            aria-label="Funcionalidades requeridas"
            className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
          />
          <input
            type="text"
            value={preferredTech}
            onChange={(e) => setPreferredTech(e.target.value)}
            placeholder="Tecnologías (coma)"
            aria-label="Tecnologías preferidas"
            className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
          />
          <input
            type="text"
            value={animationPref}
            onChange={(e) => setAnimationPref(e.target.value)}
            placeholder="Preferencias de animación"
            aria-label="Preferencias de animación"
            className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
          />
        </div>

        {recs.length > 0 && (
          <div className="space-y-3 pt-1">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <span className="font-mono text-[11px] text-emerald-300">
                5 recomendaciones justificadas · Motor: {recModel} · Alcance: {recScope}
              </span>
              <button
                type="button"
                onClick={() => handleApplyRecommendations(4)}
                className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-400 px-3.5 py-1.5 text-xs font-bold text-slate-950 hover:bg-emerald-300"
              >
                <Check className="h-3.5 w-3.5" /> Aplicar Top 4 como Referencias
              </button>
            </div>

            <div className="grid grid-cols-1 gap-3 md:grid-cols-5">
              {recs.map((rec, idx) => (
                <div
                  key={`${rec.prompt.id}-${idx}`}
                  className="flex flex-col justify-between rounded-xl border border-white/10 bg-black/40 p-3"
                >
                  <div>
                    <div className="flex items-center justify-between gap-1">
                      <span className="rounded bg-cyan-500/15 px-1.5 py-0.5 font-mono text-[10px] text-cyan-200">
                        #{idx + 1} · {Math.round(rec.score * 100)} pts
                      </span>
                      <span className="truncate font-mono text-[10px] text-slate-400">
                        {rec.prompt.resource_type}
                      </span>
                    </div>
                    <h3 className="mt-1.5 line-clamp-1 font-display text-xs font-bold text-white">
                      {rec.prompt.name}
                    </h3>
                    <p className="mt-1 text-[11px] leading-snug text-slate-300">
                      {rec.justification}
                    </p>
                    {rec.extracted_features && (
                      <div className="mt-2 flex flex-wrap gap-1">
                        {rec.extracted_features.navbar && (
                          <span className="rounded bg-white/5 px-1.5 py-0.5 text-[9px] text-slate-300">Navbar</span>
                        )}
                        {rec.extracted_features.hero && (
                          <span className="rounded bg-white/5 px-1.5 py-0.5 text-[9px] text-slate-300">Hero</span>
                        )}
                        {rec.extracted_features.dashboards && (
                          <span className="rounded bg-cyan-500/15 px-1.5 py-0.5 text-[9px] text-cyan-200">Dashboard</span>
                        )}
                        {rec.extracted_features.galleries && (
                          <span className="rounded bg-white/5 px-1.5 py-0.5 text-[9px] text-slate-300">Galería</span>
                        )}
                      </div>
                    )}
                  </div>
                  <button
                    type="button"
                    onClick={() => handleSwapRecommendation(idx)}
                    disabled={alternatives.length === 0}
                    className="mt-2.5 inline-flex w-full items-center justify-center gap-1 rounded-lg border border-white/10 bg-white/5 py-1 text-[11px] text-slate-300 hover:bg-white/10 hover:text-white"
                  >
                    <RefreshCw className="h-3 w-3" /> Cambiar opción
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      <form onSubmit={handleSubmit} className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        {/* Left: Company Info */}
        <div className="space-y-5 lg:col-span-7">
          <div className="glass-panel space-y-4 rounded-2xl p-5">
            <h2 className="font-display text-base font-semibold text-white">
              1. Información Empresarial
            </h2>

            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              <div>
                <label className="mb-1.5 block text-xs font-medium text-slate-300">
                  Nombre de la empresa *
                </label>
                <input
                  type="text"
                  name="company_name"
                  value={companyName}
                  onChange={(e) => setCompanyName(e.target.value)}
                  placeholder="Ej: NovaSolar Industrial"
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
                  required
                />
              </div>
              <div>
                <label className="mb-1.5 block text-xs font-medium text-slate-300">
                  Industria / Sector *
                </label>
                <input
                  type="text"
                  name="industry"
                  value={industry}
                  onChange={(e) => setIndustry(e.target.value)}
                  placeholder="Ej: Energía & Ingeniería"
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
                  required
                />
              </div>
            </div>

            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">
                Titular / Tagline (opcional)
              </label>
              <input
                type="text"
                name="tagline"
                value={tagline}
                onChange={(e) => setTagline(e.target.value)}
                placeholder="Ej: Ingeniería solar de precisión para la industria"
                className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
              />
            </div>

            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">
                Descripción comercial y propuesta de valor *
              </label>
              <textarea
                name="description"
                rows={3}
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                placeholder="Describe qué hace la empresa, su público objetivo y su diferencial..."
                className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
                required
              />
            </div>

            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">
                Servicios principales (uno por línea)
              </label>
              <textarea
                name="services"
                rows={3}
                value={servicesText}
                onChange={(e) => setServicesText(e.target.value)}
                className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2.5 font-mono text-xs text-slate-200 focus:border-cyan-400 focus:outline-none"
              />
            </div>

            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              <div>
                <label className="mb-1.5 block text-xs font-medium text-slate-300">
                  Correo de contacto
                </label>
                <input
                  type="email"
                  value={contactEmail}
                  onChange={(e) => setContactEmail(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2 text-sm text-white focus:border-cyan-400 focus:outline-none"
                />
              </div>
              <div>
                <label className="mb-1.5 block text-xs font-medium text-slate-300">
                  Teléfono / WhatsApp
                </label>
                <input
                  type="text"
                  value={contactPhone}
                  onChange={(e) => setContactPhone(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2 text-sm text-white focus:border-cyan-400 focus:outline-none"
                />
              </div>
            </div>

            <div className="grid grid-cols-3 gap-3 pt-1">
              <div>
                <label className="mb-1.5 block text-xs font-medium text-slate-300">
                  Fondo principal
                </label>
                <div className="flex items-center gap-2 rounded-xl border border-white/10 bg-black/40 px-2.5 py-1.5">
                  <input
                    type="color"
                    value={primaryColor}
                    onChange={(e) => setPrimaryColor(e.target.value)}
                    className="h-6 w-8 cursor-pointer rounded border-0 bg-transparent"
                  />
                  <span className="font-mono text-xs text-slate-300">{primaryColor}</span>
                </div>
              </div>
              <div>
                <label className="mb-1.5 block text-xs font-medium text-slate-300">
                  Color de acento
                </label>
                <div className="flex items-center gap-2 rounded-xl border border-white/10 bg-black/40 px-2.5 py-1.5">
                  <input
                    type="color"
                    value={accentColor}
                    onChange={(e) => setAccentColor(e.target.value)}
                    className="h-6 w-8 cursor-pointer rounded border-0 bg-transparent"
                  />
                  <span className="font-mono text-xs text-slate-300">{accentColor}</span>
                </div>
              </div>
              <div>
                <label className="mb-1.5 block text-xs font-medium text-slate-300">Idioma</label>
                <select
                  value={language}
                  onChange={(e) => setLanguage(e.target.value as 'es' | 'en')}
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-sm text-white focus:border-cyan-400 focus:outline-none"
                >
                  <option value="es">Español (ES)</option>
                  <option value="en">English (EN)</option>
                </select>
              </div>
            </div>
          </div>
        </div>

        {/* Right: References (max 5) + AI Engine Mode + Generate */}
        <div className="space-y-5 lg:col-span-5">
          <div className="glass-panel space-y-4 rounded-2xl p-5">
            <div className="flex items-center justify-between">
              <div>
                <h2 className="font-display text-base font-semibold text-white">
                  2. Referencias Visuales ({selectedRefs.length}/5)
                </h2>
                <p className="text-xs text-slate-400">
                  Define qué componentes aprovechar de cada referencia.
                </p>
              </div>
              <button
                type="button"
                onClick={onGoToLibrary}
                className="rounded-lg border border-white/10 bg-white/5 px-2.5 py-1.5 text-xs text-cyan-300 hover:bg-white/10"
              >
                + Elegir en biblioteca
              </button>
            </div>

            {selectedRefs.length === 0 ? (
              <div className="rounded-xl border border-dashed border-white/10 p-5 text-center">
                <Sparkles className="mx-auto h-6 w-6 text-cyan-400/60" />
                <p className="mt-2 text-xs text-slate-400">
                  Usa el recomendador superior o elige hasta 5 referencias en la biblioteca.
                </p>
              </div>
            ) : (
              <div className="space-y-3">
                {selectedRefs.map((ref) => (
                  <div
                    key={ref.prompt.id}
                    className="rounded-xl border border-white/10 bg-black/35 p-3.5"
                  >
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <p className="text-xs font-semibold text-white">{ref.prompt.name}</p>
                        <p className="text-[11px] text-cyan-300">{ref.prompt.category}</p>
                      </div>
                      <button
                        type="button"
                        onClick={() => onRemoveRef(ref.prompt.id)}
                        className="text-slate-500 hover:text-rose-400"
                        aria-label={`Quitar referencia ${ref.prompt.name}`}
                      >
                        <Trash2 className="h-3.5 w-3.5" />
                      </button>
                    </div>
                    <div className="mt-2.5 flex flex-wrap gap-1.5">
                      {REFERENCE_TRAITS.map((trait) => {
                        const active = ref.traits.includes(trait.id);
                        return (
                          <button
                            key={trait.id}
                            type="button"
                            onClick={() => onToggleTrait(ref.prompt.id, trait.id)}
                            className={`rounded-lg px-2 py-1 text-[11px] font-medium transition ${
                              active
                                ? 'bg-cyan-400/20 text-cyan-200 ring-1 ring-cyan-400/40'
                                : 'bg-white/5 text-slate-400 hover:text-white'
                            }`}
                          >
                            {trait.label}
                          </button>
                        );
                      })}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          <div className="glass-panel space-y-3 rounded-2xl p-5">
            <h2 className="font-display text-base font-semibold text-white">
              3. Motor de Generación (Trazabilidad IA)
            </h2>

            <div className="grid grid-cols-1 gap-2.5">
              <label
                className={`flex cursor-pointer items-start gap-3 rounded-xl border p-3 transition ${
                  engine === 'ollama'
                    ? 'border-emerald-400/50 bg-emerald-400/10'
                    : 'border-white/10 bg-black/30 hover:border-white/20'
                }`}
              >
                <input
                  type="radio"
                  name="engine"
                  checked={engine === 'ollama'}
                  onChange={() => setEngine('ollama')}
                  disabled={!health?.ollama.online}
                  className="mt-1 accent-emerald-400"
                />
                <div className="flex-1">
                  <div className="flex items-center justify-between gap-2">
                    <span className="flex items-center gap-1.5 text-xs font-semibold text-white">
                      <Bot className="h-3.5 w-3.5 text-emerald-300" />
                      IA Local Ollama (GPU)
                    </span>
                    <span className="rounded-full bg-emerald-500/20 px-2 py-0.5 font-mono text-[10px] text-emerald-300">
                      {health?.ollama.online ? 'ONLINE' : 'OFFLINE'}
                    </span>
                  </div>
                  {health?.ollama.models.length ? (
                    <select
                      value={ollamaModel}
                      onChange={(e) => setOllamaModel(e.target.value)}
                      className="mt-2 w-full rounded-lg border border-white/10 bg-black/50 px-2.5 py-1 font-mono text-[11px] text-emerald-200"
                    >
                      {health.ollama.models
                        .filter((m) => !m.includes('embed'))
                        .map((m) => (
                          <option key={m} value={m}>
                            {m}
                          </option>
                        ))}
                    </select>
                  ) : null}
                </div>
              </label>

              <label
                className={`flex cursor-pointer items-start gap-3 rounded-xl border p-3 transition ${
                  engine === 'antigravity_local'
                    ? 'border-cyan-400/50 bg-cyan-400/10'
                    : 'border-white/10 bg-black/30 hover:border-white/20'
                }`}
              >
                <input
                  type="radio"
                  name="engine"
                  checked={engine === 'antigravity_local'}
                  onChange={() => setEngine('antigravity_local')}
                  className="mt-1 accent-cyan-400"
                />
                <div>
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-white">
                    <Cpu className="h-3.5 w-3.5 text-cyan-300" />
                    Composición Programática + Exportación Antigravity
                  </div>
                  <p className="mt-0.5 text-[11px] text-slate-400">
                    Genera el proyecto + `SPECIFICATION.md` y `ANTIGRAVITY_PROMPT.md`.
                  </p>
                </div>
              </label>

              <label
                className={`flex cursor-pointer items-start gap-3 rounded-xl border p-3 transition ${
                  engine === 'template_blueprint'
                    ? 'border-slate-400/50 bg-white/10'
                    : 'border-white/10 bg-black/30 hover:border-white/20'
                }`}
              >
                <input
                  type="radio"
                  name="engine"
                  checked={engine === 'template_blueprint'}
                  onChange={() => setEngine('template_blueprint')}
                  className="mt-1 accent-slate-300"
                />
                <div>
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-white">
                    <Layers className="h-3.5 w-3.5 text-slate-300" />
                    Plantilla Base (Blueprint)
                  </div>
                </div>
              </label>
            </div>

            {error && (
              <p className="rounded-xl border border-rose-500/30 bg-rose-500/10 px-3 py-2 text-xs text-rose-200">
                {error}
              </p>
            )}

            <button
              type="submit"
              disabled={submitting}
              className="mt-2 flex w-full items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-cyan-400 to-emerald-400 px-5 py-3 text-sm font-bold text-slate-950 shadow-lg shadow-cyan-500/20 transition hover:brightness-110 disabled:opacity-50"
            >
              <Wand2 className="h-4 w-4" />
              {submitting
                ? 'Generando sitio y especificación...'
                : 'Generar Especificación y Proyecto Web'}
            </button>
          </div>
        </div>
      </form>
    </div>
  );
}
