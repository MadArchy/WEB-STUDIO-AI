import type {
  GenerationJob,
  HealthResponse,
  IngestAnalysisResponse,
  ProjectCodeResponse,
  ProjectItem,
  ProjectVersion,
  PromptItem,
  RecommendationItem,
  UploadedDoc,
  VisualAssetItem,
  VisualProductionJob,
  VisualProjectBundle,
  VisualSpec,
  MediaAdapterStatus,
} from './types';

async function requestJson<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, { credentials: 'include', ...init });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`HTTP ${res.status}: ${text.slice(0, 240)}`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  live: () => requestJson<{ status: string; service: string }>('/api/live'),

  session: () => requestJson<{ authenticated: boolean }>('/api/auth/session'),

  login: (token: string) =>
    requestJson<{ authenticated: boolean }>('/api/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ token }),
    }),

  logout: () =>
    requestJson<{ authenticated: boolean }>('/api/auth/logout', { method: 'POST' }),

  getHealth: () => requestJson<HealthResponse>('/api/health'),

  reindex: () =>
    requestJson<{ total_indexed: number; duplicates_found: number }>('/api/reindex', {
      method: 'POST',
    }),

  listPrompts: (params: {
    q?: string;
    category?: string;
    resource_type?: string;
    collection?: string;
    technology?: string;
    status?: string;
    hide_duplicates?: boolean;
    limit?: number;
    offset?: number;
  }) => {
    const sp = new URLSearchParams();
    Object.entries(params).forEach(([k, v]) => {
      if (v !== undefined && v !== '' && v !== 'all' && v !== false) {
        sp.set(k, String(v));
      }
    });
    return requestJson<{ total: number; items: PromptItem[] }>(
      `/api/prompts?${sp.toString()}`
    );
  },

  listProjects: () => requestJson<{ items: ProjectItem[] }>('/api/projects'),

  composeProject: (payload: {
    company_name: string;
    industry: string;
    tagline: string;
    description: string;
    services: string[];
    contact_email: string;
    contact_phone: string;
    primary_color: string;
    accent_color: string;
    language: string;
    engine: string;
    ollama_model?: string;
    references: { prompt_id: string; traits: string[] }[];
    documents: UploadedDoc[];
  }) =>
    requestJson<{
      project: ProjectItem;
      specification_markdown: string;
      antigravity_prompt: string;
    }>('/api/projects/compose', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  getProjectCode: (slug: string) =>
    requestJson<ProjectCodeResponse>(`/api/projects/${encodeURIComponent(slug)}/code`),

  updateProjectCode: (slug: string, html: string) =>
    requestJson<{ ok: boolean; slug: string; bytes: number; version?: number }>(
      `/api/projects/${encodeURIComponent(slug)}/code`,
      {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ html }),
      }
    ),

  importProject: (payload: { name: string; industry: string; html: string }) =>
    requestJson<{ project: ProjectItem }>('/api/projects/import', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  getExportUrl: (slug: string) => `/api/projects/${encodeURIComponent(slug)}/export`,

  // Phase 02: Production Engine
  listJobs: (limit = 80) =>
    requestJson<{
      paused: boolean;
      counts: Record<string, number>;
      items: GenerationJob[];
    }>(`/api/jobs?limit=${limit}`),

  enqueueJob: (payload: {
    prompt_id: string;
    generation_mode?: string;
    force?: boolean;
    run_now?: boolean;
  }) =>
    requestJson<{ skipped: boolean; reason?: string; job?: GenerationJob }>('/api/jobs/enqueue', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  processJobs: (max_jobs = 10) =>
    requestJson<{ paused: boolean; processed_count: number; processed: GenerationJob[] }>(
      '/api/jobs/process',
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ max_jobs }),
      }
    ),

  pauseJobs: () => requestJson<{ paused: boolean }>('/api/jobs/pause', { method: 'POST' }),
  resumeJobs: () => requestJson<{ paused: boolean }>('/api/jobs/resume', { method: 'POST' }),
  retryJob: (jobId: string) =>
    requestJson<{ job: GenerationJob }>(`/api/jobs/${encodeURIComponent(jobId)}/retry`, {
      method: 'POST',
    }),
  runJob: (jobId: string) =>
    requestJson<{ job: GenerationJob }>(`/api/jobs/${encodeURIComponent(jobId)}/run`, {
      method: 'POST',
    }),

  // Phase 02 + 03: Intelligent Recommendations
  indexEmbeddings: () =>
    requestJson<{ indexed_now: number; total_embeddings: number; model: string }>(
      '/api/embeddings/index',
      { method: 'POST' }
    ),

  getRecommendations: (payload: {
    description: string;
    sector: string;
    target_audience?: string;
    visual_identity?: string;
    required_features?: string[];
    technologies?: string[];
    animation_preference?: string;
    exclude_ids?: string[];
    scope?: 'all' | 'pages' | 'components';
    top_k?: number;
  }) =>
    requestJson<{
      used_embeddings: boolean;
      embedding_model: string;
      recommendations: RecommendationItem[];
      alternatives: RecommendationItem[];
    }>('/api/recommendations', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  // Phase 03: Smart Document Ingestion + AI Editor + Version History
  analyzeDocuments: (files: { filename: string; content_base64: string }[]) =>
    requestJson<IngestAnalysisResponse>('/api/ingest/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ files }),
    }),

  getProjectVersions: (slug: string) =>
    requestJson<{ slug: string; versions: ProjectVersion[] }>(
      `/api/projects/${encodeURIComponent(slug)}/versions`
    ),

  aiEditProject: (
    slug: string,
    payload: { instruction: string; engine: string; model?: string }
  ) =>
    requestJson<{
      version: number;
      engine_used: string;
      summary: string;
      html: string;
      versions: ProjectVersion[];
    }>(`/api/projects/${encodeURIComponent(slug)}/ai-edit`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  restoreProjectVersion: (slug: string, version: number) =>
    requestJson<{
      version: number;
      restored_from: number;
      html: string;
    }>(`/api/projects/${encodeURIComponent(slug)}/versions/${version}/restore`, {
      method: 'POST',
    }),

  // Phase 07: Design Composer
  inspectProjectComponents: (slug: string) =>
    requestJson<Record<string, unknown>>(`/api/composer/inspect/${encodeURIComponent(slug)}`),

  analyzeComposerCompatibility: (payload: {
    reference_slugs: string[];
    component_map: Record<string, string>;
  }) =>
    requestJson<{
      inspected: Record<string, unknown>;
      issues: string[];
      resolutions: string[];
      specialized_media_refs: { slug: string; name: string; quality_status: string }[];
    }>('/api/composer/analyze-compatibility', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  buildComposedProject: (payload: Record<string, unknown>) =>
    requestJson<{
      project: ProjectItem;
      traceability: Record<string, unknown>;
      versions: ProjectVersion[];
    }>('/api/composer/build', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  applyVisualUpdate: (slug: string, payload: Record<string, unknown>) =>
    requestJson<{
      slug: string;
      version: number;
      html: string;
      visual_state: Record<string, unknown>;
      versions: ProjectVersion[];
    }>(`/api/composer/visual-update/${encodeURIComponent(slug)}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  // Stage 2: External AI Providers (BYOK - Code + Images)
  listProviders: () =>
    requestJson<{
      items: {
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
      }[];
    }>('/api/providers'),

  saveProvider: (payload: {
    provider_id: string;
    api_key?: string;
    clear_key?: boolean;
    code_model?: string;
    image_model?: string;
    base_url?: string;
    enabled?: boolean;
  }) =>
    requestJson<{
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
    }>('/api/providers/save', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  testProvider: (providerId: string) =>
    requestJson<{
      ok: boolean;
      provider_id: string;
      status_code?: number;
      message: string;
    }>(`/api/providers/${encodeURIComponent(providerId)}/test`, {
      method: 'POST',
    }),

  enhanceProjectExternal: (
    slug: string,
    payload: { provider_id: string; instruction: string; model_override?: string }
  ) =>
    requestJson<{
      version: number;
      html: string;
      versions: ProjectVersion[];
    }>(`/api/projects/${encodeURIComponent(slug)}/enhance-external`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  generateImageExternal: (
    slug: string,
    payload: { provider_id: string; prompt: string; filename?: string }
  ) =>
    requestJson<{
      ok: boolean;
      slug: string;
      provider_id: string;
      filename: string;
      relative_asset_path: string;
      preview_url: string;
      bytes: number;
    }>(`/api/projects/${encodeURIComponent(slug)}/generate-image`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    }),

  // Visual Asset Engine 1.0
  getVisualHardware: () =>
    requestJson<Record<string, unknown>>('/api/visual/hardware'),

  getVisualProjectBundle: (slugOrPromptId: string) =>
    requestJson<VisualProjectBundle>(
      `/api/visual/project/${encodeURIComponent(slugOrPromptId)}`
    ),

  updateVisualSpec: (slugOrPromptId: string, updates: Partial<VisualSpec>) =>
    requestJson<VisualProjectBundle>(
      `/api/visual/project/${encodeURIComponent(slugOrPromptId)}/spec`,
      {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(updates),
      }
    ),

  listReusableVisualAssets: (limit = 80) =>
    requestJson<{ count: number; items: VisualAssetItem[] }>(
      `/api/visual/assets?limit=${limit}`
    ),

  regenerateVisualAsset: (assetId: string) =>
    requestJson<{ asset: VisualAssetItem }>(
      `/api/visual/assets/${encodeURIComponent(assetId)}/regenerate`,
      { method: 'POST' }
    ),

  replaceVisualAssetImage: (
    assetId: string,
    payload: { filename: string; content_base64: string }
  ) =>
    requestJson<{ asset: VisualAssetItem }>(
      `/api/visual/assets/${encodeURIComponent(assetId)}/replace`,
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      }
    ),

  updateVisualAssetQuality: (assetId: string, quality_status: string) =>
    requestJson<{ asset: VisualAssetItem }>(
      `/api/visual/assets/${encodeURIComponent(assetId)}/quality`,
      {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ quality_status }),
      }
    ),

  // Visual Asset Engine 2.0: Adapters & Multimedia Production Queue
  getVisualAdapters: () =>
    requestJson<{
      probed_at: string;
      summary: Record<string, number>;
      adapters: MediaAdapterStatus[];
    }>('/api/visual/adapters'),

  listVisualQueue: (limit = 80) =>
    requestJson<{
      paused: boolean;
      counts: Record<string, number>;
      pending_projects_without_assets: number;
      items: VisualProductionJob[];
    }>(`/api/visual/queue?limit=${limit}`),

  pauseVisualQueue: () =>
    requestJson<{ paused: boolean }>('/api/visual/queue/pause', { method: 'POST' }),

  resumeVisualQueue: () =>
    requestJson<{ paused: boolean }>('/api/visual/queue/resume', { method: 'POST' }),

  enqueueNextVisualBatch: (limit = 5, batch_label = 'progressive_queue') =>
    requestJson<{ enqueued_count: number; jobs: VisualProductionJob[] }>(
      '/api/visual/queue/enqueue-next',
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ limit, batch_label }),
      }
    ),

  retryVisualJob: (jobId: string) =>
    requestJson<{ job: VisualProductionJob }>(
      `/api/visual/queue/${encodeURIComponent(jobId)}/retry`,
      { method: 'POST' }
    ),
};
