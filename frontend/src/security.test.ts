import assert from 'node:assert/strict';
import { describe, it } from 'node:test';
import { connectionPhase } from './connectionState.ts';
import { previewAssetUrl, previewPageUrl } from './previewUrl.ts';

describe('estado de conexión', () => {
  it('no inventa una sesión cuando la API no responde', () => {
    assert.equal(connectionPhase({ liveOk: false, authenticated: false }), 'offline');
  });

  it('pide el token cuando la API está viva y no hay sesión', () => {
    assert.equal(connectionPhase({ liveOk: true, authenticated: false }), 'login');
  });

  it('entra al estudio solo con sesión', () => {
    assert.equal(connectionPhase({ liveOk: true, authenticated: true }), 'ready');
  });
});

describe('vistas previas', () => {
  it('apunta al origen aislado y no a la API', () => {
    const url = previewPageUrl('demo-norte', 3);
    assert.equal(url.startsWith('http://127.0.0.1:8001/p/demo-norte/index.html'), true);
    assert.equal(url.includes('/api/'), false);
    assert.equal(url.includes('token'), false);
  });

  it('no construye una URL con un slug malformado', () => {
    assert.equal(previewPageUrl('../secret'), 'about:blank');
  });

  it('construye URLs de activos propios en origen aislado y bloquea traversal', () => {
    const ok = previewAssetUrl('prod-prisma', 'assets/videos/prisma-hero-cliff.mp4', 2);
    assert.equal(ok, 'http://127.0.0.1:8001/p/prod-prisma/assets/videos/prisma-hero-cliff.mp4?v=2');
    assert.equal(previewAssetUrl('prod-prisma', '../secret.txt'), 'about:blank');
    assert.equal(previewAssetUrl('../evil', 'assets/a.webp'), 'about:blank');
  });
});
