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
