import { Code2, Download, ExternalLink, FileUp, FolderKanban } from 'lucide-react';
import { api } from '../api';
import { previewPageUrl } from '../previewUrl';
import type { ProjectItem } from '../types';

interface Props {
  projects: ProjectItem[];
  onOpenInEditor: (slug: string) => void;
  onOpenImport: () => void;
}

export function ProjectsView({ projects, onOpenInEditor, onOpenImport }: Props) {
  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="font-mono text-xs uppercase tracking-widest text-cyan-400">
            Directorios Aislados · generated_projects/
          </p>
          <h1 className="mt-1 font-display text-2xl font-bold tracking-tight text-white sm:text-3xl">
            Proyectos Generados ({projects.length})
          </h1>
          <p className="mt-1 text-sm text-slate-400">
            Incluye las 5 demostraciones ejecutables por categoría, proyectos empresariales generados y proyectos HTML importados.
          </p>
        </div>

        <button
          type="button"
          onClick={onOpenImport}
          className="inline-flex items-center gap-2 rounded-xl border border-cyan-400/30 bg-cyan-400/10 px-4 py-2 text-xs font-semibold text-cyan-200 hover:bg-cyan-400 hover:text-slate-950"
        >
          <FileUp className="h-4 w-4" /> Importar HTML externo
        </button>
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
        {projects.map((p) => (
          <article
            key={p.slug}
            className="glass-panel flex flex-col overflow-hidden rounded-2xl transition hover:border-cyan-400/40"
          >
            <div className="relative aspect-[16/10] w-full overflow-hidden border-b border-white/10 bg-[#040508]">
              {p.thumbnail_url ? (
                <img
                  src={p.thumbnail_url}
                  alt={`Miniatura ${p.name}`}
                  className="h-full w-full object-cover"
                />
              ) : (
                <div className="flex h-full w-full flex-col items-center justify-center bg-gradient-to-br from-[#0B0F1A] to-[#05060A] p-4 text-center">
                  <FolderKanban className="h-8 w-8 text-cyan-400/70" />
                  <p className="mt-2 font-display text-base font-bold text-white">{p.name}</p>
                  <p className="font-mono text-[11px] text-slate-400">{p.slug}</p>
                </div>
              )}
              <span className="absolute left-3 top-3 rounded-full bg-black/70 px-2.5 py-0.5 font-mono text-[10px] uppercase text-cyan-300 backdrop-blur">
                {p.project_type === 'catalog_demo'
                  ? 'Demo Categoría'
                  : p.project_type === 'imported'
                  ? 'Importado'
                  : 'Empresa Custom'}
              </span>
            </div>

            <div className="flex flex-1 flex-col p-4">
              <div className="flex items-center justify-between gap-2">
                <span className="truncate text-xs font-medium text-cyan-300">{p.industry}</span>
                <span className="truncate font-mono text-[10px] text-slate-500">
                  {p.engine_used}
                </span>
              </div>
              <h2 className="mt-1 font-display text-lg font-bold text-white">{p.name}</h2>
              <p className="mt-1 font-mono text-[11px] text-slate-400">
                Referencias: {p.references.length} · Slug: {p.slug}
              </p>

              <div className="mt-4 flex items-center gap-2 border-t border-white/10 pt-3">
                <button
                  type="button"
                  onClick={() => onOpenInEditor(p.slug)}
                  className="inline-flex flex-1 items-center justify-center gap-1.5 rounded-xl bg-cyan-400/15 px-3 py-2 text-xs font-semibold text-cyan-200 hover:bg-cyan-400 hover:text-slate-950"
                >
                  <Code2 className="h-3.5 w-3.5" /> Editar / Ver
                </button>
                <a
                  href={previewPageUrl(p.slug)}
                  target="_blank"
                  rel="noreferrer noopener"
                  className="rounded-xl border border-white/10 bg-white/5 p-2 text-slate-300 hover:bg-white/10 hover:text-white"
                  title="Abrir vista aislada"
                >
                  <ExternalLink className="h-4 w-4" />
                </a>
                <a
                  href={api.getExportUrl(p.slug)}
                  download={`${p.slug}.zip`}
                  className="rounded-xl border border-white/10 bg-white/5 p-2 text-emerald-300 hover:bg-emerald-500/20"
                  title="Descargar ZIP"
                >
                  <Download className="h-4 w-4" />
                </a>
              </div>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}
