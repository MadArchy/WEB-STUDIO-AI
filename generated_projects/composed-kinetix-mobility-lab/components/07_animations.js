/* Module 07: Animations (Level: cinematic) */
(function () {
  const reduced = false || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const els = document.querySelectorAll('.reveal');
  if (reduced || !('IntersectionObserver' in window)) {
    els.forEach(e => e.classList.add('visible'));
  } else {
    const io = new IntersectionObserver(entries => entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('visible'); io.unobserve(en.target); } }), { threshold: 0.1 });
    els.forEach(e => io.observe(e));
  }
  const c = document.getElementById('composerCanvas');
  if (!c) return;
  const ctx = c.getContext('2d');
  const acc = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim() || '#22D3EE';
  const modes = ['orbital', 'wave', 'grid3d', 'particles'];
  let mIdx = Math.max(0, modes.indexOf(c.dataset.motion || 'orbital'));
  let t = 0;
  document.getElementById('toggleMotionBtn')?.addEventListener('click', () => { mIdx = (mIdx + 1) % modes.length; });
  function draw() {
    const w = c.width, h = c.height, m = modes[mIdx];
    ctx.fillStyle = '#050812'; ctx.fillRect(0, 0, w, h);
    if (m === 'wave') {
      for (let l = 0; l < 4; l++) { ctx.beginPath(); for (let x = 0; x <= w; x += 12) { const y = h/2 + Math.sin(x*0.02 + t + l*0.8)*(22+l*10); x===0?ctx.moveTo(x,y):ctx.lineTo(x,y); } ctx.strokeStyle = acc; ctx.globalAlpha = 0.25 + l*0.16; ctx.lineWidth = 2; ctx.stroke(); }
    } else if (m === 'grid3d') {
      ctx.strokeStyle = acc; ctx.globalAlpha = 0.26; ctx.lineWidth = 1;
      for (let i = -6; i <= 6; i++) { ctx.beginPath(); ctx.moveTo(w/2 + i*18, 16); ctx.lineTo(w/2 + i*58, h); ctx.stroke(); }
      for (let j = 0; j < 7; j++) { const y = 26 + ((j*38 + t*22) % (h-26)); ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(w,y); ctx.stroke(); }
    } else if (m === 'particles') {
      for (let i = 0; i < 24; i++) { const x = Math.abs((i*57 + Math.sin(t+i)*26) % w), y = Math.abs((i*39 + Math.cos(t+i)*24) % h); ctx.fillStyle = acc; ctx.globalAlpha = 0.45; ctx.beginPath(); ctx.arc(x, y, 3+(i%3), 0, Math.PI*2); ctx.fill(); }
    } else {
      for (let i = 0; i < 5; i++) { const r = 34 + i*24 + Math.sin(t+i)*5; ctx.strokeStyle = acc; ctx.globalAlpha = 0.16 + (5-i)*0.09; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(w/2 + Math.cos(t*0.6+i)*16, h/2 + Math.sin(t*0.5+i)*12, r, 0, Math.PI*2); ctx.stroke(); }
    }
    ctx.globalAlpha = 1;
    if (!reduced) { t += 0.024; requestAnimationFrame(draw); }
  }
  draw();
})();