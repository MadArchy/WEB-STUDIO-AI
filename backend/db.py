import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STUDIO_ROOT = os.path.dirname(BASE_DIR)
DATA_DIR = os.environ.get("WEB_STUDIO_DATA_DIR", os.path.join(BASE_DIR, "data"))
DB_PATH = os.path.join(DATA_DIR, "web_studio.db")
GENERATED_DIR = os.environ.get("WEB_STUDIO_GENERATED_DIR", os.path.join(STUDIO_ROOT, "generated_projects"))
THUMBNAILS_DIR = os.environ.get("WEB_STUDIO_THUMBNAILS_DIR", os.path.join(STUDIO_ROOT, "thumbnails"))
_LOCAL_PROMPTS = os.path.join(STUDIO_ROOT, "prompts")
_DESKTOP_PROMPTS = r"c:\Users\user\Desktop\set de paginas web\prompts"
PROMPTS_ROOT = os.environ.get(
    "WEB_STUDIO_PROMPTS_ROOT",
    _LOCAL_PROMPTS if os.path.isdir(_LOCAL_PROMPTS) else _DESKTOP_PROMPTS,
)

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(GENERATED_DIR, exist_ok=True)
os.makedirs(THUMBNAILS_DIR, exist_ok=True)


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=30.0)
    conn.row_factory = sqlite3.Row
    return conn


def _ensure_column(cur: sqlite3.Cursor, table: str, column: str, ddl: str) -> None:
    cols = {r[1] for r in cur.execute(f"PRAGMA table_info({table})").fetchall()}
    if column not in cols:
        cur.execute(f"ALTER TABLE {table} ADD COLUMN {column} {ddl}")


def init_db() -> None:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS prompts (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            collection TEXT NOT NULL,
            category TEXT NOT NULL,
            all_categories_json TEXT NOT NULL,
            source_file TEXT NOT NULL,
            source_url TEXT NOT NULL,
            prompt_length INTEGER NOT NULL,
            description TEXT NOT NULL,
            technologies_json TEXT NOT NULL,
            visual_components_json TEXT NOT NULL,
            colors_json TEXT NOT NULL,
            typography_json TEXT NOT NULL,
            style_json TEXT NOT NULL,
            animations_json TEXT NOT NULL,
            dependencies_json TEXT NOT NULL,
            generation_status TEXT NOT NULL DEFAULT 'indexed',
            provenance_and_rights TEXT NOT NULL,
            preview_slug TEXT,
            thumbnail_url TEXT,
            indexed_at TEXT NOT NULL
        )
        """
    )
    _ensure_column(cur, "prompts", "resource_type", "TEXT NOT NULL DEFAULT 'Sitio completo'")
    _ensure_column(cur, "prompts", "content_hash", "TEXT NOT NULL DEFAULT ''")
    _ensure_column(cur, "prompts", "duplicate_of", "TEXT")
    _ensure_column(cur, "prompts", "quality_status", "TEXT NOT NULL DEFAULT 'pending'")

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS projects (
            slug TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            project_type TEXT NOT NULL,
            industry TEXT NOT NULL,
            source_prompt_id TEXT,
            references_json TEXT NOT NULL,
            company_brief_json TEXT NOT NULL,
            engine_used TEXT NOT NULL,
            preview_url TEXT NOT NULL,
            thumbnail_url TEXT,
            spec_path TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )
    _ensure_column(cur, "projects", "generation_mode", "TEXT NOT NULL DEFAULT 'programmatic_composition'")
    _ensure_column(cur, "projects", "version", "INTEGER NOT NULL DEFAULT 1")
    _ensure_column(cur, "projects", "validation_json", "TEXT NOT NULL DEFAULT '{}'")
    _ensure_column(cur, "projects", "quality_status", "TEXT NOT NULL DEFAULT 'technically_approved'")

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS generation_jobs (
            id TEXT PRIMARY KEY,
            prompt_id TEXT NOT NULL,
            project_slug TEXT,
            status TEXT NOT NULL DEFAULT 'pending',
            generation_mode TEXT NOT NULL DEFAULT 'programmatic_composition',
            version INTEGER NOT NULL DEFAULT 1,
            technologies_json TEXT NOT NULL DEFAULT '[]',
            logs_json TEXT NOT NULL DEFAULT '[]',
            evidence_json TEXT NOT NULL DEFAULT '{}',
            error_message TEXT,
            duration_ms INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS prompt_embeddings (
            prompt_id TEXT PRIMARY KEY,
            model TEXT NOT NULL,
            dimensions INTEGER NOT NULL,
            vector_json TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS project_versions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_slug TEXT NOT NULL,
            version INTEGER NOT NULL,
            instruction TEXT NOT NULL,
            engine_used TEXT NOT NULL,
            html_content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS visual_specs (
            prompt_id TEXT PRIMARY KEY,
            project_slug TEXT,
            priority_tier TEXT NOT NULL DEFAULT 'P3_visual_upgrade',
            spec_json TEXT NOT NULL,
            needs_json TEXT NOT NULL,
            quality_status TEXT NOT NULL DEFAULT 'pending_human_review',
            updated_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS visual_assets (
            id TEXT PRIMARY KEY,
            source_prompt_id TEXT NOT NULL,
            project_slug TEXT NOT NULL,
            asset_type TEXT NOT NULL,
            generation_prompt TEXT NOT NULL,
            engine_used TEXT NOT NULL,
            model_used TEXT NOT NULL,
            resolution TEXT NOT NULL DEFAULT '',
            duration_sec REAL NOT NULL DEFAULT 0,
            size_bytes INTEGER NOT NULL DEFAULT 0,
            format TEXT NOT NULL,
            local_path TEXT NOT NULL,
            provenance_and_rights TEXT NOT NULL,
            integration_status TEXT NOT NULL DEFAULT 'generated',
            quality_status TEXT NOT NULL DEFAULT 'technically_integrated',
            hardware_metrics_json TEXT NOT NULL DEFAULT '{}',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS ai_provider_configs (
            provider_id TEXT PRIMARY KEY,
            display_name TEXT NOT NULL,
            supports_code INTEGER NOT NULL DEFAULT 1,
            supports_images INTEGER NOT NULL DEFAULT 0,
            base_url TEXT NOT NULL,
            code_model TEXT NOT NULL,
            image_model TEXT NOT NULL DEFAULT '',
            api_key TEXT NOT NULL DEFAULT '',
            enabled INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS visual_production_jobs (
            id TEXT PRIMARY KEY,
            project_slug TEXT NOT NULL,
            prompt_id TEXT NOT NULL,
            batch_label TEXT NOT NULL DEFAULT 'batch_queue',
            status TEXT NOT NULL DEFAULT 'queued',
            engine_used TEXT NOT NULL DEFAULT '',
            model_used TEXT NOT NULL DEFAULT '',
            artistic_prompt TEXT NOT NULL DEFAULT '',
            files_produced_json TEXT NOT NULL DEFAULT '[]',
            duration_ms INTEGER NOT NULL DEFAULT 0,
            hardware_json TEXT NOT NULL DEFAULT '{}',
            error_message TEXT,
            quality_status TEXT NOT NULL DEFAULT 'pending_human_review',
            provenance_and_rights TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()
