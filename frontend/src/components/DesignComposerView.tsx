import { useEffect, useState } from 'react';
import {
  AlertCircle,
  ArrowDown,
  ArrowUp,
  CheckCircle2,
  Columns3,
  Download,
  ExternalLink,
  Layers,
  Monitor,
  Palette,
  Plus,
  Search,
  ShieldCheck,
  SlidersHorizontal,
  Smartphone,
  Sparkles,
  Tablet,
  Trash2,
  Upload,
  Wand2,
} from 'lucide-react';
import { api } from '../api';
import { previewAssetUrl, previewPageUrl } from '../previewUrl';
import type { ProjectItem, ProjectVersion, VisualAssetItem } from '../types';

interface Props {
  projects: ProjectItem[];
  onProjectBuilt: (project: ProjectItem) => void;
  onOpenInEditor: (slug: string) => void;
}

interface InspectedProject {
  slug: string;
  name: string;
  category: string;
  resource_type: string;
  quality_status: string;
  technologies: string[];
  preview_url: string;
  thumbnail_url: string;
  tokens: {
    bg: string;
    surface: string;
    accent: string;
    text: string;
    is_light: boolean;
    heading_font: string;
    canvas_mode: string;
  };
  components: Record<
    string,
    {
      slot: string;
      extraction_status: 'extracted_from_code' | 'requires_new_implementation';
      origin_slug: string;
      origin_name: string;
      summary: string;
      css_dependencies: string[];
      js_dependencies: string[];
    }
  >;
}

const SLOTS: { id: string; label: string }[] = [
  { id: 'navbar', label: 'Navbar' },
  { id: 'hero', label: 'Hero' },
  { id: 'typography', label: 'Tipografía' },
  { id: 'colors', label: 'Colores' },
  { id: 'layout', label: 'Layout' },
  { id: 'services', label: 'Servicios' },
  { id: 'cards', label: 'Tarjetas' },
  { id: 'galleries', label: 'Galerías' },
  { id: 'forms', label: 'Formularios' },
  { id: 'animations', label: 'Animaciones' },
  { id: 'footer', label: 'Footer' },
];

const QUALITY_BADGE: Record<string, { label: string; cls: string }> = {
  visually_approved_auto: { label: 'Aprobado Visual Auto', cls: 'bg-emerald-500/20 text-emerald-300' },
  pending_specialized_media: { label: 'Pend. WebGL/3D/Video', cls: 'bg-amber-500/20 text-amber-300' },
  pending_human_review: { label: 'Revisión Humana', cls: 'bg-sky-500/20 text-sky-300' },
  technically_approved: { label: 'Aprobado Técnico', cls: 'bg-cyan-500/20 text-cyan-200' },
};

const SECTION_LABELS: Record<string, string> = {
  hero: 'Portada / Hero',
  services: 'Servicios y Capacidades',
  gallery: 'Catálogo y Galería',
  references: 'ADN Visual (5 Referencias)',
  contact: 'Formulario de Contacto',
};

export function DesignComposerView({ projects, onProjectBuilt, onOpenInEditor }: Props) {
  const [search, setSearch] = useState('');
  const [viewport, setViewport] = useState<'desktop' | 'tablet' | 'mobile'>('desktop');
  const [selectedSlugs, setSelectedSlugs] = useState<string[]>([]);
  const [inspectedMap, setInspectedMap] = useState<Record<string, InspectedProject>>({});
  const [componentMap, setComponentMap] = useState<Record<string, string>>({});
  const [compatReport, setCompatReport] = useState<{
    issues: string[];
    resolutions: string[];
    specialized_media_refs: { slug: string; name: string; quality_status: string }[];
  } | null>(null);

  // Corporate content + Smart Ingestion
  const [companyName, setCompanyName] = useState('');
  const [tagline, setTagline] = useState('');
  const [sector, setSector] = useState('');
  const [description, setDescription] = useState('');
  const [servicesText, setServicesText] = useState('');
  const [productsText, setProductsText] = useState('');
  const [contactEmail, setContactEmail] = useState('');
  const [contactPhone, setContactPhone] = useState('');
  const [logoDataUri, setLogoDataUri] = useState('');
  const [missingFields, setMissingFields] = useState<string[]>([]);
  const [ingesting, setIngesting] = useState(false);

  // Visual Editor controls
  const [sectionOrder, setSectionOrder] = useState<string[]>([
    'hero',
    'services',
    'gallery',
    'references',
    'contact',
  ]);
  const [accentOverride, setAccentOverride] = useState('#22D3EE');
  const [bgOverride, setBgOverride] = useState('#060913');
  const [headingFont, setHeadingFont] = useState("'Inter Tight', Inter, system-ui, sans-serif");
  const [animLevel, setAnimLevel] = useState<'cinematic' | 'subtle' | 'reduced'>('cinematic');
  const [ctaLabel, setCtaLabel] = useState('Solicitar Propuesta');
  const [ctaHref, setCtaHref] = useState('#contacto');

  // Active built project
  const [builtSlug, setBuiltSlug] = useState<string | null>(null);
  const [builtVersions, setBuiltVersions] = useState<ProjectVersion[]>([]);
  const [iframeKey, setIframeKey] = useState(0);
  const [busy, setBusy] = useState(false);
  const [statusMsg, setStatusMsg] = useState('');

  // Own reusable visual assets from Visual Asset Engine 1.0
  const [reusableAssets, setReusableAssets] = useState<VisualAssetItem[]>([]);
  const [selectedAssetId, setSelectedAssetId] = useState<string>('');

  useEffect(() => {
    api
      .listReusableVisualAssets(80)
      .then((res) => {
        const media = (res.items || []).filter((a) =>
          ['background', 'image', 'product_photo', 'video', 'model_3d'].includes(a.asset_type)
        );
        setReusableAssets(media);
      })
      .catch(() => setReusableAssets([]));
  }, []);

  // Filter executable catalog resources
  const catalogProjects = projects.filter(
    (p) =>
      p.slug.startsWith('prod-') ||
      p.slug.startsWith('demo-')
  );
  const filteredCatalog = catalogProjects
    .filter((p) => {
      if (!search.trim()) return true;
      const q = search.toLowerCase();
      return (
        p.name.toLowerCase().includes(q) ||
        p.industry.toLowerCase().includes(q) ||
        p.slug.toLowerCase().includes(q)
      );
    })
    .slice(0, 18);

  const handleToggleSelect = async (slug: string) => {
    if (selectedSlugs.includes(slug)) {
      setSelectedSlugs((prev) => prev.filter((s) => s !== slug));
      return;
    }
    if (selectedSlugs.length >= 5) return;
    const next = [...selectedSlugs, slug];
    setSelectedSlugs(next);
    if (!inspectedMap[slug]) {
      const data = (await api.inspectProjectComponents(slug)) as unknown as InspectedProject;
      setInspectedMap((prev) => ({ ...prev, [slug]: data }));
    }
  };

  // Auto-distribute slots across selected references when selection changes
  useEffect(() => {
    if (selectedSlugs.length === 0) return;
    setComponentMap((prev) => {
      const next: Record<string, string> = {};
      SLOTS.forEach((slot, idx) => {
        const current = prev[slot.id];
        next[slot.id] =
          current && selectedSlugs.includes(current)
            ? current
            : selectedSlugs[idx % selectedSlugs.length];
      });
      return next;
    });
  }, [selectedSlugs]);

  const handleCheckCompatibility = async () => {
    if (selectedSlugs.length === 0) return;
    setBusy(true);
    try {
      const res = await api.analyzeComposerCompatibility({
        reference_slugs: selectedSlugs,
        component_map: componentMap,
      });
      setCompatReport({
        issues: res.issues,
        resolutions: res.resolutions,
        specialized_media_refs: res.specialized_media_refs,
      });
      const colorRef = inspectedMap[componentMap.colors || selectedSlugs[0]];
      if (colorRef) {
        setAccentOverride(colorRef.tokens.accent);
        setBgOverride(colorRef.tokens.bg);
      }
    } finally {
      setBusy(false);
    }
  };

  const handleIngest = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files || []).slice(0, 5);
    if (!files.length) return;
    setIngesting(true);
    try {
      const encoded = await Promise.all(
        files.map(
          (file) =>
            new Promise<{ filename: string; content_base64: string }>((resolve, reject) => {
              const reader = new FileReader();
              reader.onload = () => {
                const res = String(reader.result || '');
                resolve({ filename: file.name, content_base64: res.includes(',') ? res.split(',', 2)[1] : res });
              };
              reader.onerror = () => reject(new Error(file.name));
              reader.readAsDataURL(file);
            })
        )
      );
      const res = await api.analyzeDocuments(encoded);
      const st = res.structured;
      if (st.brand_identity.company_name) setCompanyName(st.brand_identity.company_name);
      if (st.brand_identity.tagline) setTagline(st.brand_identity.tagline);
      if (st.sector) setSector(st.sector);
      if (st.services.length) setServicesText(st.services.join('\n'));
      if (st.products.length) setProductsText(st.products.join('\n'));
      if (st.contact_info.emails[0]) setContactEmail(st.contact_info.emails[0]);
      if (st.contact_info.phones[0]) setContactPhone(st.contact_info.phones[0]);
      if (st.page_content.length && !description) setDescription(st.page_content.slice(0, 3).join(' '));
      if (res.assets[0]?.data_uri) setLogoDataUri(res.assets[0].data_uri);
      setMissingFields(res.missing_fields);
    } finally {
      setIngesting(false);
      e.target.value = '';
    }
  };

  const moveSection = (idx: number, dir: -1 | 1) => {
    const target = idx + dir;
    if (target < 0 || target >= sectionOrder.length) return;
    const next = [...sectionOrder];
    [next[idx], next[target]] = [next[target], next[idx]];
    setSectionOrder(next);
  };

  const handleBuild = async (e: React.FormEvent) => {
    e.preventDefault();
    if (selectedSlugs.length === 0 || companyName.trim().length < 2 || description.trim().length < 10) {
      setStatusMsg('Selecciona al menos 1 referencia y completa empresa y descripción.');
      return;
    }
    setBusy(true);
    setStatusMsg('');
    try {
      const res = await api.buildComposedProject({
        reference_slugs: selectedSlugs,
        component_map: componentMap,
        company_name: companyName.trim(),
        tagline: tagline.trim() || `${companyName.trim()} — Soluciones en ${sector || 'Innovación'}`,
        sector: sector.trim() || 'Empresa',
        description: description.trim(),
        services: servicesText.split('\n').map((s) => s.trim()).filter(Boolean),
        products: productsText.split('\n').map((s) => s.trim()).filter(Boolean),
        cta_label: ctaLabel,
        cta_href: ctaHref,
        logo_data_uri: logoDataUri,
        contact_email: contactEmail,
        contact_phone: contactPhone,
        missing_fields: missingFields,
        visual_overrides: {
          bg: bgOverride,
          accent: accentOverride,
          heading_font: headingFont,
          animation_level: animLevel,
          section_order: sectionOrder,
          reusable_asset_id: selectedAssetId || undefined,
        },
      });
      setBuiltSlug(res.project.slug);
      setBuiltVersions(res.versions);
      setIframeKey((k) => k + 1);
      setStatusMsg(`Proyecto '${res.project.slug}' ensamblado modularmente con ${selectedSlugs.length} referencias.`);
      onProjectBuilt(res.project);
    } catch (err) {
      setStatusMsg(err instanceof Error ? `Error: ${err.message}` : 'Error ensamblando proyecto');
    } finally {
      setBusy(false);
    }
  };

  const handleApplyVisualEditor = async () => {
    if (!builtSlug) return;
    setBusy(true);
    try {
      const res = await api.applyVisualUpdate(builtSlug, {
        company_name: companyName,
        tagline,
        description,
        cta_label: ctaLabel,
        cta_href: ctaHref,
        logo_data_uri: logoDataUri,
        section_order: sectionOrder,
        animation_level: animLevel,
        tokens: { bg: bgOverride, accent: accentOverride, heading_font: headingFont },
        change_summary: `Editor Visual: orden=[${sectionOrder.join('→')}], acento=${accentOverride}, anim=${animLevel}`,
      });
      setBuiltVersions(res.versions);
      setIframeKey((k) => k + 1);
      setStatusMsg(`Editor Visual guardado como v${res.version} en el historial de versiones.`);
    } finally {
      setBusy(false);
    }
  };

  const frameWidth =
    viewport === 'mobile' ? 'w-[390px] max-w-full' : viewport === 'tablet' ? 'w-[768px] max-w-full' : 'w-full';

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="font-mono text-xs uppercase tracking-widest text-cyan-400">
            Design Composer · Fase 07
          </p>
          <h1 className="mt-1 font-display text-2xl font-bold tracking-tight text-white sm:text-3xl">
            Comparador Visual, Extractor de Componentes y Editor Visual
          </h1>
          <p className="mt-1 text-sm text-slate-400">
            Compara hasta 5 recursos ejecutables simultáneamente, extrae componentes reales de su
            código, resuelve incompatibilidades y ensambla un sitio empresarial modular.
          </p>
        </div>

        {/* Global Viewport Switcher */}
        <div className="flex items-center rounded-xl border border-white/10 bg-black/40 p-1">
          <button
            type="button"
            onClick={() => setViewport('desktop')}
            className={`inline-flex items-center gap-1 rounded-lg px-3 py-1.5 text-xs font-medium ${
              viewport === 'desktop' ? 'bg-cyan-400/20 text-cyan-200' : 'text-slate-400 hover:text-white'
            }`}
          >
            <Monitor className="h-3.5 w-3.5" /> Escritorio
          </button>
          <button
            type="button"
            onClick={() => setViewport('tablet')}
            className={`inline-flex items-center gap-1 rounded-lg px-3 py-1.5 text-xs font-medium ${
              viewport === 'tablet' ? 'bg-cyan-400/20 text-cyan-200' : 'text-slate-400 hover:text-white'
            }`}
          >
            <Tablet className="h-3.5 w-3.5" /> Tablet
          </button>
          <button
            type="button"
            onClick={() => setViewport('mobile')}
            className={`inline-flex items-center gap-1 rounded-lg px-3 py-1.5 text-xs font-medium ${
              viewport === 'mobile' ? 'bg-cyan-400/20 text-cyan-200' : 'text-slate-400 hover:text-white'
            }`}
          >
            <Smartphone className="h-3.5 w-3.5" /> Móvil
          </button>
        </div>
      </div>

      {/* 1. Reference Picker (up to 5 from 384 executable resources) */}
      <div className="glass-panel space-y-4 rounded-2xl p-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-2">
            <Columns3 className="h-4 w-4 text-cyan-300" />
            <h2 className="font-display text-base font-bold text-white">
              1. Seleccionar hasta 5 Recursos Ejecutables ({selectedSlugs.length}/5)
            </h2>
          </div>
          <div className="relative w-full sm:w-72">
            <Search className="pointer-events-none absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-slate-400" />
            <input
              type="search"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Buscar entre 384 ejecutables..."
              className="w-full rounded-xl border border-white/10 bg-black/45 py-2 pl-8 pr-3 text-xs text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
            />
          </div>
        </div>

        <div className="grid grid-cols-2 gap-2.5 sm:grid-cols-3 lg:grid-cols-6">
          {filteredCatalog.map((p) => {
            const active = selectedSlugs.includes(p.slug);
            const qb = QUALITY_BADGE[(p as ProjectItem & { quality_status?: string }).quality_status || 'visually_approved_auto'] || QUALITY_BADGE.technically_approved;
            return (
              <button
                key={p.slug}
                type="button"
                onClick={() => handleToggleSelect(p.slug)}
                disabled={!active && selectedSlugs.length >= 5}
                className={`flex flex-col overflow-hidden rounded-xl border text-left transition ${
                  active
                    ? 'border-emerald-400 bg-emerald-500/10'
                    : 'border-white/10 bg-black/35 hover:border-cyan-400/40 disabled:opacity-40'
                }`}
              >
                <div className="aspect-[16/10] w-full overflow-hidden bg-black">
                  <img
                    src={p.thumbnail_url || `/thumbnails/${p.slug}.png`}
                    alt={p.name}
                    loading="lazy"
                    className="h-full w-full object-cover"
                  />
                </div>
                <div className="p-2">
                  <p className="truncate text-xs font-bold text-white">{p.name}</p>
                  <p className="truncate text-[10px] text-slate-400">{p.industry}</p>
                  <span className={`mt-1 inline-block rounded px-1.5 py-0.5 font-mono text-[9px] ${qb.cls}`}>
                    {qb.label}
                  </span>
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* 2. Simultaneous Visual Comparator + Component Extractor */}
      {selectedSlugs.length > 0 && (
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="font-display text-base font-bold text-white">
              2. Comparador Visual Simultáneo e Inspector de Componentes ({selectedSlugs.length})
            </h2>
            <button
              type="button"
              onClick={handleCheckCompatibility}
              disabled={busy}
              className="inline-flex items-center gap-1.5 rounded-xl bg-cyan-400 px-3.5 py-2 text-xs font-bold text-slate-950 hover:bg-cyan-300"
            >
              <ShieldCheck className="h-3.5 w-3.5" /> Verificar Compatibilidad
            </button>
          </div>

          <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
            {selectedSlugs.map((slug) => {
              const info = inspectedMap[slug];
              const qb = QUALITY_BADGE[info?.quality_status || 'technically_approved'] || QUALITY_BADGE.technically_approved;
              return (
                <div key={slug} className="glass-panel flex flex-col overflow-hidden rounded-2xl">
                  <div className="flex items-center justify-between gap-2 border-b border-white/10 px-4 py-2.5">
                    <div className="min-w-0">
                      <span className="font-display text-sm font-bold text-white">
                        {info?.name || slug}
                      </span>
                      <span className={`ml-2 rounded-full px-2 py-0.5 font-mono text-[10px] ${qb.cls}`}>
                        {qb.label}
                      </span>
                    </div>
                    <button
                      type="button"
                      onClick={() => handleToggleSelect(slug)}
                      className="text-slate-400 hover:text-rose-400"
                      aria-label={`Quitar ${slug}`}
                    >
                      <Trash2 className="h-4 w-4" />
                    </button>
                  </div>

                  <div className="flex justify-center bg-[#04060D] p-2">
                    <iframe
                      title={`Comparador ${slug}`}
                      src={previewPageUrl(slug)}
                      sandbox="allow-scripts"
                      referrerPolicy="no-referrer"
                      className={`h-[300px] rounded-lg border border-white/10 bg-black transition-all ${frameWidth}`}
                    />
                  </div>

                  {info && (
                    <div className="space-y-2 border-t border-white/10 p-3 text-[11px]">
                      <div className="flex flex-wrap items-center gap-2 font-mono text-slate-300">
                        <span>Tema: {info.tokens.is_light ? 'Claro' : 'Oscuro'}</span>
                        <span>·</span>
                        <span className="inline-flex items-center gap-1">
                          Acento:
                          <span
                            className="inline-block h-3 w-3 rounded-full border border-white/30"
                            style={{ backgroundColor: info.tokens.accent }}
                          />
                          {info.tokens.accent}
                        </span>
                      </div>
                      <div className="flex flex-wrap gap-1">
                        {Object.values(info.components).map((c) => (
                          <span
                            key={c.slot}
                            title={c.summary}
                            className={`rounded px-1.5 py-0.5 font-mono text-[10px] ${
                              c.extraction_status === 'extracted_from_code'
                                ? 'bg-emerald-500/15 text-emerald-300'
                                : 'bg-white/5 text-slate-500'
                            }`}
                          >
                            {c.slot}
                            {c.extraction_status === 'extracted_from_code' ? ' ✓' : ' (nuevo)'}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* 3. Component Mapping + Compatibility + Corporate Content + Visual Editor */}
      <form onSubmit={handleBuild} className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        {/* Left: Component Matrix + Compatibility + Corporate Content */}
        <div className="space-y-5 lg:col-span-7">
          {selectedSlugs.length > 0 && (
            <div className="glass-panel space-y-4 rounded-2xl p-5">
              <h2 className="flex items-center gap-2 font-display text-base font-bold text-white">
                <Layers className="h-4 w-4 text-cyan-300" />
                3. Asignación de Componentes por Referencia
              </h2>
              <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2">
                {SLOTS.map((slot) => (
                  <div
                    key={slot.id}
                    className="flex items-center justify-between gap-2 rounded-xl border border-white/10 bg-black/35 px-3 py-2"
                  >
                    <span className="text-xs font-medium text-slate-200">{slot.label}</span>
                    <select
                      value={componentMap[slot.id] || selectedSlugs[0]}
                      onChange={(e) =>
                        setComponentMap((prev) => ({ ...prev, [slot.id]: e.target.value }))
                      }
                      aria-label={`Referencia para ${slot.label}`}
                      className="max-w-[165px] rounded-lg border border-white/10 bg-black/60 px-2 py-1 font-mono text-[11px] text-cyan-200"
                    >
                      {selectedSlugs.map((s) => (
                        <option key={s} value={s}>
                          {inspectedMap[s]?.name || s}
                        </option>
                      ))}
                    </select>
                  </div>
                ))}
              </div>

              {compatReport && (
                <div className="space-y-2 rounded-xl border border-cyan-400/25 bg-cyan-500/10 p-3.5 text-xs">
                  <p className="font-mono text-[11px] font-bold uppercase text-cyan-200">
                    Resolución de Compatibilidad ({compatReport.resolutions.length})
                  </p>
                  <ul className="space-y-1 text-slate-200">
                    {compatReport.resolutions.map((r, i) => (
                      <li key={i} className="flex items-start gap-1.5">
                        <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-emerald-300" />
                        <span>{r}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}

          {/* Corporate Content & Ingestion */}
          <div className="glass-panel space-y-4 rounded-2xl p-5">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-display text-base font-bold text-white">
                4. Contenido Empresarial (PDF/DOCX/MD/TXT/JSON/CSV/Logos)
              </h2>
              <label className="inline-flex cursor-pointer items-center gap-1.5 rounded-xl bg-emerald-400 px-3 py-1.5 text-xs font-bold text-slate-950 hover:bg-emerald-300">
                <Upload className="h-3.5 w-3.5" />
                {ingesting ? 'Analizando...' : 'Importar Documentos / Logo'}
                <input
                  type="file"
                  accept=".pdf,.docx,.md,.txt,.json,.csv,.png,.jpg,.jpeg,.webp,.svg"
                  multiple
                  onChange={handleIngest}
                  className="hidden"
                />
              </label>
            </div>

            {missingFields.length > 0 && (
              <div className="rounded-xl border border-amber-400/30 bg-amber-500/10 p-3 text-[11px] text-amber-100">
                <p className="flex items-center gap-1.5 font-mono font-bold text-amber-300">
                  <AlertCircle className="h-3.5 w-3.5" /> Datos faltantes detectados (no inventados):
                </p>
                <p className="mt-1">{missingFields.slice(0, 6).join(' · ')}</p>
              </div>
            )}

            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
              <input
                type="text"
                value={companyName}
                onChange={(e) => setCompanyName(e.target.value)}
                placeholder="Nombre de la empresa *"
                className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white"
                required
              />
              <input
                type="text"
                value={sector}
                onChange={(e) => setSector(e.target.value)}
                placeholder="Sector / Industria *"
                className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white"
                required
              />
            </div>
            <input
              type="text"
              value={tagline}
              onChange={(e) => setTagline(e.target.value)}
              placeholder="Titular / Propuesta de valor *"
              className="w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white"
            />
            <textarea
              rows={3}
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder="Descripción real de la empresa *"
              className="w-full rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white"
              required
            />
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
              <textarea
                rows={3}
                value={servicesText}
                onChange={(e) => setServicesText(e.target.value)}
                placeholder="Servicios (uno por línea)"
                className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 font-mono text-xs text-slate-200"
              />
              <textarea
                rows={3}
                value={productsText}
                onChange={(e) => setProductsText(e.target.value)}
                placeholder="Productos / Soluciones (uno por línea)"
                className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 font-mono text-xs text-slate-200"
              />
            </div>

            {reusableAssets.length > 0 && (
              <div className="rounded-xl border border-cyan-400/20 bg-cyan-500/[0.04] p-3.5">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <p className="flex items-center gap-1.5 text-xs font-semibold text-cyan-200">
                    <Sparkles className="h-3.5 w-3.5" />
                    Reutilizar Activo Propio (Imágenes, Videos y Modelos 3D GLB · {reusableAssets.length} disponibles)
                  </p>
                  {selectedAssetId && (
                    <button
                      type="button"
                      onClick={() => setSelectedAssetId('')}
                      className="text-[11px] text-slate-400 hover:text-white"
                    >
                      Usar canvas procedural
                    </button>
                  )}
                </div>
                <div className="mt-2.5 grid grid-cols-2 gap-2 sm:grid-cols-3">
                  {reusableAssets.slice(0, 12).map((asset) => {
                    const active = selectedAssetId === asset.id;
                    const isVid = asset.asset_type === 'video' || asset.format === 'MP4';
                    const is3D = asset.asset_type === 'model_3d' || asset.format === 'GLB';
                    const url = previewAssetUrl(asset.project_slug, asset.local_path);
                    return (
                      <button
                        key={asset.id}
                        type="button"
                        onClick={() => setSelectedAssetId(active ? '' : asset.id)}
                        className={`overflow-hidden rounded-lg border text-left transition ${
                          active
                            ? 'border-cyan-400 ring-1 ring-cyan-400/50'
                            : 'border-white/10 hover:border-white/30'
                        }`}
                      >
                        {is3D ? (
                          <div className="flex h-16 w-full flex-col items-center justify-center bg-violet-950/60 text-violet-200">
                            <Layers className="h-4 w-4" />
                            <span className="mt-0.5 font-mono text-[9px]">3D GLB PBR</span>
                          </div>
                        ) : isVid ? (
                          <video
                            src={url}
                            muted
                            playsInline
                            preload="metadata"
                            className="h-16 w-full object-cover"
                          />
                        ) : (
                          <img
                            src={url}
                            alt={asset.generation_prompt}
                            className="h-16 w-full object-cover"
                            loading="lazy"
                          />
                        )}
                        <div className="bg-black/60 px-2 py-1">
                          <p className="truncate font-mono text-[10px] text-slate-200">
                            {asset.project_slug}
                          </p>
                          <p className="truncate text-[10px] text-slate-400">
                            {asset.asset_type} · {asset.format}
                          </p>
                        </div>
                      </button>
                    );
                  })}
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Right: Visual Editor Controls + Build */}
        <div className="space-y-5 lg:col-span-5">
          <div className="glass-panel space-y-4 rounded-2xl p-5">
            <h2 className="flex items-center gap-2 font-display text-base font-bold text-white">
              <SlidersHorizontal className="h-4 w-4 text-cyan-300" />
              5. Editor Visual (Orden, Estilos, Animaciones y CTAs)
            </h2>

            {/* Section Ordering */}
            <div>
              <p className="mb-2 text-xs font-medium text-slate-300">Orden de secciones:</p>
              <div className="space-y-1.5">
                {sectionOrder.map((sec, idx) => (
                  <div
                    key={sec}
                    className="flex items-center justify-between rounded-xl border border-white/10 bg-black/35 px-3 py-1.5 text-xs"
                  >
                    <span className="text-slate-200">
                      {idx + 1}. {SECTION_LABELS[sec] || sec}
                    </span>
                    <div className="flex gap-1">
                      <button
                        type="button"
                        onClick={() => moveSection(idx, -1)}
                        disabled={idx === 0}
                        className="rounded bg-white/5 p-1 text-slate-300 hover:bg-white/15 disabled:opacity-30"
                        aria-label={`Subir ${sec}`}
                      >
                        <ArrowUp className="h-3 w-3" />
                      </button>
                      <button
                        type="button"
                        onClick={() => moveSection(idx, 1)}
                        disabled={idx === sectionOrder.length - 1}
                        className="rounded bg-white/5 p-1 text-slate-300 hover:bg-white/15 disabled:opacity-30"
                        aria-label={`Bajar ${sec}`}
                      >
                        <ArrowDown className="h-3 w-3" />
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Colors, Typography & Animations */}
            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="mb-1 block text-[11px] text-slate-400">Fondo</label>
                <div className="flex items-center gap-2 rounded-xl border border-white/10 bg-black/40 px-2 py-1">
                  <input type="color" value={bgOverride} onChange={(e) => setBgOverride(e.target.value)} className="h-6 w-7 bg-transparent" />
                  <span className="font-mono text-[11px]">{bgOverride}</span>
                </div>
              </div>
              <div>
                <label className="mb-1 block text-[11px] text-slate-400">Color Acento</label>
                <div className="flex items-center gap-2 rounded-xl border border-white/10 bg-black/40 px-2 py-1">
                  <input type="color" value={accentOverride} onChange={(e) => setAccentOverride(e.target.value)} className="h-6 w-7 bg-transparent" />
                  <span className="font-mono text-[11px]">{accentOverride}</span>
                </div>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="mb-1 block text-[11px] text-slate-400">Fuente Titulares</label>
                <select
                  value={headingFont}
                  onChange={(e) => setHeadingFont(e.target.value)}
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-2.5 py-2 text-xs text-white"
                >
                  <option value="'Inter Tight', Inter, system-ui, sans-serif">Inter Tight (Tech)</option>
                  <option value="Georgia, 'Playfair Display', serif">Editorial Serif</option>
                  <option value="'Space Grotesk', system-ui, sans-serif">Space Grotesk</option>
                </select>
              </div>
              <div>
                <label className="mb-1 block text-[11px] text-slate-400">Animaciones</label>
                <select
                  value={animLevel}
                  onChange={(e) => setAnimLevel(e.target.value as 'cinematic' | 'subtle' | 'reduced')}
                  className="w-full rounded-xl border border-white/10 bg-black/40 px-2.5 py-2 text-xs text-white"
                >
                  <option value="cinematic">Cinematográficas</option>
                  <option value="subtle">Sutiles</option>
                  <option value="reduced">Reducidas (A11y)</option>
                </select>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-3">
              <input
                type="text"
                value={ctaLabel}
                onChange={(e) => setCtaLabel(e.target.value)}
                placeholder="Texto botón CTA"
                className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 text-xs text-white"
              />
              <input
                type="text"
                value={ctaHref}
                onChange={(e) => setCtaHref(e.target.value)}
                placeholder="Enlace CTA (#contacto)"
                className="rounded-xl border border-white/10 bg-black/40 px-3 py-2 font-mono text-xs text-white"
              />
            </div>

            {statusMsg && (
              <p className="rounded-xl border border-cyan-400/25 bg-cyan-500/10 px-3 py-2 text-xs text-cyan-100">
                {statusMsg}
              </p>
            )}

            <div className="flex flex-col gap-2">
              <button
                type="submit"
                disabled={busy || selectedSlugs.length === 0}
                className="inline-flex w-full items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-cyan-400 to-emerald-400 px-4 py-3 text-sm font-bold text-slate-950 hover:brightness-110 disabled:opacity-40"
              >
                <Wand2 className="h-4 w-4" />
                {busy ? 'Ensamblando...' : 'Ensamblar Proyecto Modular'}
              </button>

              {builtSlug && (
                <button
                  type="button"
                  onClick={handleApplyVisualEditor}
                  disabled={busy}
                  className="inline-flex w-full items-center justify-center gap-2 rounded-xl border border-cyan-400/35 bg-cyan-500/15 px-4 py-2.5 text-xs font-bold text-cyan-200 hover:bg-cyan-400 hover:text-slate-950"
                >
                  <Palette className="h-3.5 w-3.5" />
                  Guardar Cambios Visuales (Nueva Versión)
                </button>
              )}
            </div>
          </div>
        </div>
      </form>

      {/* Live Preview of Built Composed Project */}
      {builtSlug && (
        <div className="glass-panel overflow-hidden rounded-2xl">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-white/10 px-4 py-3">
            <div className="flex items-center gap-2">
              <Sparkles className="h-4 w-4 text-emerald-300" />
              <span className="font-display text-sm font-bold text-white">
                Resultado Compuesto: {builtSlug} (v{builtVersions[0]?.version ?? 1})
              </span>
            </div>
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => onOpenInEditor(builtSlug)}
                className="rounded-xl border border-white/10 bg-white/5 px-3 py-1.5 text-xs text-cyan-200 hover:bg-white/10"
              >
                Abrir en Editor / Versiones
              </button>
              <a
                href={previewPageUrl(builtSlug)}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-1 rounded-xl border border-white/10 bg-white/5 px-3 py-1.5 text-xs text-slate-200 hover:bg-white/10"
              >
                <ExternalLink className="h-3.5 w-3.5" /> Aislado
              </a>
              <a
                href={api.getExportUrl(builtSlug)}
                download={`${builtSlug}.zip`}
                className="inline-flex items-center gap-1 rounded-xl bg-emerald-400 px-3.5 py-1.5 text-xs font-bold text-slate-950 hover:bg-emerald-300"
              >
                <Download className="h-3.5 w-3.5" /> Exportar ZIP
              </a>
            </div>
          </div>
          <div className="flex justify-center bg-[#04060D] p-3">
            <iframe
              key={`${builtSlug}-${iframeKey}`}
              title={`Preview ${builtSlug}`}
              src={previewPageUrl(builtSlug, iframeKey)}
              sandbox="allow-scripts"
              referrerPolicy="no-referrer"
              className={`h-[520px] rounded-xl border border-white/10 bg-black transition-all ${frameWidth}`}
            />
          </div>
        </div>
      )}
    </div>
  );
}
