export const PREVIEW_ORIGIN = 'http://127.0.0.1:8001';

const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

/** URL del origen de previews. No incluye credenciales ni rutas de la API. */
export function previewPageUrl(slug: string, cacheKey?: string | number): string {
  if (!SLUG.test(slug)) return 'about:blank';
  const query =
    cacheKey === undefined || cacheKey === ''
      ? ''
      : `?v=${encodeURIComponent(String(cacheKey))}`;
  return `${PREVIEW_ORIGIN}/p/${slug}/index.html${query}`;
}

/** URL segura para activos estáticos propios (imágenes, videos, posters, glb) en el origen aislado. */
export function previewAssetUrl(slug: string, relativePath: string, cacheKey?: string | number): string {
  if (!SLUG.test(slug)) return 'about:blank';
  const clean = relativePath.replace(/^\/+/, '');
  if (!clean || clean.includes('..') || clean.includes('\\')) return 'about:blank';
  const encoded = clean
    .split('/')
    .map((seg) => encodeURIComponent(seg))
    .join('/');
  const query =
    cacheKey === undefined || cacheKey === ''
      ? ''
      : `?v=${encodeURIComponent(String(cacheKey))}`;
  return `${PREVIEW_ORIGIN}/p/${slug}/${encoded}${query}`;
}
