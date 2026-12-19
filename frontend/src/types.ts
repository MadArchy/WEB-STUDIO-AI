export interface HealthResponse {
  status: string;
  total_prompts: number;
  generated_prompts: number;
  duplicates_count?: number;
  total_projects: number;
  embeddings_count?: number;
  categories: { category: string; count: number }[];
  resource_types?: { resource_type: string; count: number }[];
  ollama: {
    online: boolean;
    endpoint: string;
    models: string[];
  };
}

export interface PromptItem {
  id: string;
  name: string;
  collection: string;
  category: string;
  resource_type: string;
  content_hash?: string;
  duplicate_of?: string | null;
  all_categories: string[];
  source_file: string;
  source_url: string;
  prompt_length: number;
  description: string;
  technologies: string[];
  visual_components: string[];
  colors: string[];
  typography: string[];
  style: string[];
  animations: string[];
  dependencies: string[];
  generation_status: 'indexed' | 'generated' | string;
  provenance_and_rights: string;
  preview_slug: string | null;
  thumbnail_url: string | null;
}

export interface ProjectReference {
  prompt_id: string;
  name: string;
  category: string;
  traits: string[];
  colors?: string[];
  style?: string[];
  animations?: string[];
}

export interface ProjectItem {
  slug: string;
  name: string;
  project_type: string;
  industry: string;
  source_prompt_id: string | null;
  references: ProjectReference[];
  company_brief: Record<string, unknown>;
  engine_used: string;
  generation_mode?: string;
  version?: number;
  validation?: Record<string, unknown>;
  preview_url: string;
  thumbnail_url: string | null;
  created_at: string;
  updated_at: string;
}

export interface ProjectVersion {
  id: number;
  project_slug: string;
  version: number;
  instruction: string;
  engine_used: string;
  bytes: number;
  created_at: string;
}

export interface IngestAnalysisResponse {
  files_processed: {
    filename: string;
    format: string;
    bytes: number;
    pages: number;
    chars_extracted: number;
  }[];
  assets: {
    filename: string;
    format: string;
    bytes: number;
    width: number | null;
    height: number | null;
    data_uri: string;
  }[];
  structured: {
    brand_identity: {
      company_name: string | null;
      tagline: string | null;
      colors: string[];
      has_logo: boolean;
    };
    sector: string | null;
    services: string[];
    products: string[];
    target_audience: string[];
    commercial_goals: string[];
    contact_info: {
      emails: string[];
      phones: string[];
      urls: string[];
      location: string | null;
    };
    functional_requirements: string[];
    page_content: string[];
  };
  missing_fields: string[];
  raw_excerpt: string;
}

export interface GenerationJob {
  id: string;
  prompt_id: string;
  prompt_name?: string;
  prompt_category?: string;
  prompt_resource_type?: string;
  project_slug: string | null;
  status: 'pending' | 'queued' | 'generating' | 'compiling' | 'validating' | 'available' | 'error';
  generation_mode: 'ai_ollama' | 'programmatic_composition' | 'template_blueprint' | string;
  version: number;
  technologies: string[];
  logs: { ts: string; msg: string }[];
  evidence: {
    ok?: boolean;
    thumbnail_bytes?: number;
    console_errors?: string[];
    viewports?: Record<string, { width: number; height: number; overflow_x: boolean }>;
  };
  error_message: string | null;
  duration_ms: number;
  created_at: string;
  updated_at: string;
}

export interface RecommendationItem {
  prompt: PromptItem;
  score: number;
  semantic_similarity: number;
  justification: string;
  suggested_traits: string[];
  extracted_features?: {
    navbar: boolean;
    hero: boolean;
    colors: string[];
    typography: string[];
    animations: string[];
    galleries: boolean;
    forms: boolean;
    dashboards: boolean;
    layout: string;
    interactive_effects: string[];
  };
}

export interface SelectedReference {
  prompt: PromptItem;
  traits: string[];
}

export interface UploadedDoc {
  filename: string;
  content: string;
}

export interface ProjectCodeResponse {
  slug: string;
  html: string;
  specification: string;
  antigravity_prompt: string;
}

export const REFERENCE_TRAITS: { id: string; label: string }[] = [
  { id: 'cover', label: 'Portada / Hero' },
  { id: 'navigation', label: 'Navegación' },
  { id: 'colors', label: 'Colores' },
  { id: 'typography', label: 'Tipografía' },
  { id: 'animations', label: 'Animaciones' },
  { id: 'layout', label: 'Distribución' },
  { id: 'gallery', label: 'Galería' },
  { id: 'overall_style', label: 'Estilo general' },
];

// Visual Asset Engine 1.0
export interface VisualSpec {
  prompt_id?: string;
  name?: string;
  category?: string;
  resource_type?: string;
  visual_style?: string[];
  palette?: string[];
  lighting_type?: string;
  materials?: string[];
  perspective?: string;
  composition?: string;
  framing?: string;
  depth?: string;
  camera_movement?: string;
  realism_level?: string;
  cinematic_traits?: string[];
  proportions?: string;
  scroll_behavior?: string;
  required_assets?: string[];
  original_rights_policy?: string;
  priority_tier?: string;
}

export interface VisualAssetItem {
  id: string;
  source_prompt_id: string;
  project_slug: string;
  asset_type: string;
  generation_prompt: string;
  engine_used: string;
  model_used: string;
  resolution: string;
  duration_sec: number;
  size_bytes: number;
  format: string;
  local_path: string;
  preview_url?: string;
  provenance_and_rights: string;
  integration_status: string;
  quality_status: 'technically_integrated' | 'pending_human_review' | 'visually_approved' | string;
  hardware_metrics?: Record<string, unknown>;
  created_at?: string;
  updated_at?: string;
}

export interface VisualProjectBundle {
  prompt_id: string;
  project_slug: string | null;
  priority_tier: string;
  quality_status: string;
  specification: VisualSpec;
  required_assets: string[];
  assets: VisualAssetItem[];
  before_after: {
    before_poster?: string;
    after_poster?: string;
    after_mobile_poster?: string;
    before_ok?: boolean;
    after_ok?: boolean;
    [key: string]: unknown;
  };
  updated_at?: string;
}

export interface MediaAdapterStatus {
  id: string;
  name: string;
  category: string;
  modalities: string[];
  status:
    | 'operational_local'
    | 'operational_session'
    | 'operational_procedural'
    | 'external_configured'
    | 'connector_only_unavailable'
    | string;
  verified_working: boolean;
  details: string;
  limitations: string[];
}

export interface VisualProductionJob {
  id: string;
  project_slug: string;
  prompt_id: string;
  batch_label: string;
  status: 'queued' | 'running' | 'completed' | 'error' | 'paused' | string;
  engine_used: string;
  model_used: string;
  artistic_prompt: string;
  files_produced: string[];
  duration_ms: number;
  hardware: Record<string, unknown>;
  error_message: string | null;
  quality_status: string;
  provenance_and_rights: string;
  created_at: string;
  updated_at: string;
}
