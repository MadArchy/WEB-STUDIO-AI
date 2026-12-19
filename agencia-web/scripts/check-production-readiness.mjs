// Verificación de requisitos para publicar VANTIX en producción.
// Uso: node scripts/check-production-readiness.mjs   (también se ejecuta en `npm run build`)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = (p) => (fs.existsSync(path.join(root, p)) ? fs.readFileSync(path.join(root, p), 'utf8') : '');

// Carga de variables en el mismo orden de prioridad que Vite (modo production)
function parseEnv(text) {
  const out = {};
  for (const line of text.split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (!m || line.trim().startsWith('#')) continue;
    out[m[1]] = m[2].replace(/^['"]|['"]$/g, '').trim();
  }
  return out;
}
const env = {
  ...parseEnv(read('.env')),
  ...parseEnv(read('.env.production')),
  ...parseEnv(read('.env.local')),
  ...parseEnv(read('.env.production.local')),
  ...Object.fromEntries(Object.entries(process.env).filter(([k]) => k.startsWith('VITE_'))),
};

const PLACEHOLDER_PHONE = '573001234567';
const PLACEHOLDER_EMAIL = 'contacto@vantixstudio.com';
const blockers = [];
const warnings = [];

// 1. Datos de contacto reales
const phone = (env.VITE_WHATSAPP_PHONE || '').trim();
if (!phone || phone === PLACEHOLDER_PHONE) blockers.push('VITE_WHATSAPP_PHONE no configurado (se usaría un número de ejemplo que podría pertenecer a un tercero).');
else if (!/^\d{8,15}$/.test(phone)) blockers.push('VITE_WHATSAPP_PHONE debe contener solo dígitos (8 a 15), sin "+" ni espacios.');

const email = (env.VITE_CONTACT_EMAIL || '').trim();
if (!email || email === PLACEHOLDER_EMAIL) blockers.push('VITE_CONTACT_EMAIL no configurado (el correo de ejemplo no es de la empresa).');
else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) blockers.push('VITE_CONTACT_EMAIL no es un correo válido.');

const site = (env.VITE_SITE_URL || '').trim();
if (!/^https:\/\/[^\s/]+\.[^\s/]+/.test(site) || site.endsWith('/')) blockers.push('VITE_SITE_URL debe ser la URL pública con https y sin barra final.');

// 2. Titular legal
for (const [key, label] of [['VITE_LEGAL_NAME', 'razón social / titular'], ['VITE_LEGAL_TAX_ID', 'identificación tributaria'], ['VITE_LEGAL_ADDRESS', 'domicilio legal']]) {
  if (!(env[key] || '').trim()) blockers.push(`${key} vacío: falta ${label} para el pie de página y los avisos legales.`);
}

// 3. Derechos de uso de los recursos multimedia
const demos = read('src/data/demos.ts');
const agency = read('src/config/agency.ts');
const pendingDemos = [];
const idMatches = [...demos.matchAll(/^\s{4}id:\s*'([^']+)'/gm)];
idMatches.forEach((m, i) => {
  const block = demos.slice(m.index, idMatches[i + 1]?.index ?? demos.length);
  if (/rights:\s*\{[^}]*status:\s*'pending'/.test(block)) pendingDemos.push(m[1]);
});
if (idMatches.length === 0) blockers.push('No se pudo leer el catálogo src/data/demos.ts.');
pendingDemos.forEach((id) => blockers.push(`Demo "${id}": derechos de uso comercial del video/imagen sin autorizar (rights.status = 'pending').`));
if (/mediaRights:\s*\{\s*status:\s*'pending'/.test(agency)) blockers.push('Video/póster del hero: derechos de uso comercial sin autorizar (mediaRights.status = pending).');

// 4. Avisos (no bloquean el build)
warnings.push('Los textos de Términos/Privacidad/Cookies son genéricos: requieren revisión por un abogado de la jurisdicción de la empresa antes de publicar.');
warnings.push('No hay imagen para Open Graph (og:image): las vistas previas al compartir el enlace no mostrarán imagen.');
if (!fs.existsSync(path.join(root, 'public', 'favicon.svg'))) warnings.push('Falta public/favicon.svg.');

console.log('\nVANTIX — verificación de publicación\n');
if (blockers.length) {
  console.log(`BLOQUEOS (${blockers.length}):`);
  blockers.forEach((b) => console.log('  ✗ ' + b));
}
if (warnings.length) {
  console.log(`\nAvisos (${warnings.length}):`);
  warnings.forEach((w) => console.log('  ! ' + w));
}
if (blockers.length) {
  console.log('\nBuild de producción detenido. Para una compilación de revisión (con datos de ejemplo) usa: npm run build:staging\n');
  process.exit(1);
}
console.log('\n✓ Sin bloqueos. Continúa el build de producción.\n');
