import { useState } from 'react';
import { FileUp, Upload, X } from 'lucide-react';
import { api } from '../api';
import type { ProjectItem } from '../types';

interface Props {
  onImported: (project: ProjectItem) => void;
  onClose: () => void;
}

export function ImportModal({ onImported, onClose }: Props) {
  const [name, setName] = useState('');
  const [industry, setIndustry] = useState('Proyecto Externo');
  const [html, setHtml] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    if (!name) {
      setName(file.name.replace(/\.html?$/i, ''));
    }
    const reader = new FileReader();
    reader.onload = () => setHtml(String(reader.result || ''));
    reader.readAsText(file);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    if (name.trim().length < 2 || html.trim().length < 20) {
      setError('Ingresa un nombre válido y un documento HTML completo.');
      return;
    }
    setLoading(true);
    try {
      const res = await api.importProject({
        name: name.trim(),
        industry: industry.trim() || 'Importado',
        html,
      });
      onImported(res.project);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error al importar el proyecto');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/80 p-4 backdrop-blur-md"
      role="dialog"
      aria-modal="true"
      aria-label="Importar proyecto HTML"
    >
      <div className="glass-panel w-full max-w-2xl rounded-2xl p-6 shadow-2xl">
        <div className="flex items-center justify-between border-b border-white/10 pb-4">
          <div className="flex items-center gap-2.5">
            <div className="rounded-xl bg-cyan-500/15 p-2 text-cyan-300">
              <FileUp className="h-5 w-5" />
            </div>
            <div>
              <h2 className="font-display text-lg font-bold text-white">
                Importar Proyecto Generado
              </h2>
              <p className="text-xs text-slate-400">
                Carga un archivo HTML generado con Antigravity u Ollama para previsualizarlo y editarlo.
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg p-1.5 text-slate-400 hover:bg-white/10 hover:text-white"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="mt-5 space-y-4">
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">
                Nombre del proyecto
              </label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Ej: Clínica Aura Landing"
                className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
                required
              />
            </div>
            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">
                Industria / Categoría
              </label>
              <input
                type="text"
                value={industry}
                onChange={(e) => setIndustry(e.target.value)}
                placeholder="Ej: Salud & Bienestar"
                className="w-full rounded-xl border border-white/10 bg-black/40 px-3.5 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:outline-none"
              />
            </div>
          </div>

          <div>
            <label className="mb-1.5 flex items-center justify-between text-xs font-medium text-slate-300">
              <span>Cargar archivo `.html` o pegar código</span>
              <label className="inline-flex cursor-pointer items-center gap-1.5 rounded-lg bg-white/5 px-2.5 py-1 text-xs text-cyan-300 hover:bg-white/10">
                <Upload className="h-3.5 w-3.5" /> Seleccionar HTML
                <input type="file" accept=".html,.htm" onChange={handleFile} className="hidden" />
              </label>
            </label>
            <textarea
              rows={8}
              value={html}
              onChange={(e) => setHtml(e.target.value)}
              placeholder="<!doctype html><html>...</html>"
              className="w-full rounded-xl border border-white/10 bg-black/50 p-3 font-mono text-xs text-slate-200 placeholder-slate-600 focus:border-cyan-400 focus:outline-none"
              required
            />
          </div>

          {error && (
            <p className="rounded-lg border border-rose-500/30 bg-rose-500/10 px-3 py-2 text-xs text-rose-200">
              {error}
            </p>
          )}

          <div className="flex justify-end gap-2 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="rounded-xl border border-white/10 px-4 py-2 text-xs font-medium text-slate-300 hover:bg-white/5"
            >
              Cancelar
            </button>
            <button
              type="submit"
              disabled={loading}
              className="rounded-xl bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
            >
              {loading ? 'Importando...' : 'Importar y Abrir en Estudio'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
