/* Module 07: Procedural Canvas & Reduced-Motion Aware Reveal Animations */
(function () {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const reveals = document.querySelectorAll('.reveal');
  if (prefersReduced || !('IntersectionObserver' in window)) {
    reveals.forEach((el) => el.classList.add('visible'));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    reveals.forEach((el) => io.observe(el));
  }

  const canvas = document.getElementById('executiveCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  let t = 0;
  function drawFrame() {
    const w = canvas.width, h = canvas.height;
    ctx.fillStyle = '#060A14';
    ctx.fillRect(0, 0, w, h);
    // Subtle architectural grid
    ctx.strokeStyle = 'rgba(255,255,255,0.04)';
    ctx.lineWidth = 1;
    for (let x = 26; x < w; x += 36) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    for (let y = 26; y < h; y += 36) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
    // Concentric precision rings
    const cx = w * 0.52, cy = h * 0.5;
    for (let i = 0; i < 5; i++) {
      const r = 38 + i * 28 + Math.sin(t + i * 0.7) * 5;
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.strokeStyle = i % 2 === 0 ? 'rgba(200,169,106,0.34)' : 'rgba(56,189,248,0.22)';
      ctx.lineWidth = 1.5;
      ctx.stroke();
    }
    // Orbiting telemetry nodes
    for (let j = 0; j < 4; j++) {
      const angle = t * (0.45 + j * 0.12) + j * 1.57;
      const rad = 66 + j * 28;
      const nx = cx + Math.cos(angle) * rad;
      const ny = cy + Math.sin(angle) * rad;
      ctx.fillStyle = j % 2 === 0 ? '#C8A96A' : '#38BDF8';
      ctx.beginPath();
      ctx.arc(nx, ny, 4, 0, Math.PI * 2);
      ctx.fill();
    }
    if (!prefersReduced) {
      t += 0.015;
      requestAnimationFrame(drawFrame);
    }
  }
  drawFrame();
})();