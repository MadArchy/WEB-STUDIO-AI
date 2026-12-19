/* Module 10: Interactive Filters, Mobile Drawer & Lead Form */
(function () {
  const mb = document.getElementById('menuBtn'), mn = document.getElementById('mobileNav');
  mb?.addEventListener('click', () => { const o = mn.classList.toggle('open'); mb.setAttribute('aria-expanded', String(o)); });
  document.querySelectorAll('[data-g]').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('[data-g]').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    const g = b.dataset.g;
    document.querySelectorAll('.g-item').forEach(el => el.style.display = (g === 'all' || el.dataset.group === g) ? '' : 'none');
  }));
  const f = document.getElementById('leadForm'), st = document.getElementById('leadStatus');
  f?.addEventListener('submit', e => {
    e.preventDefault();
    const n = f.querySelector('#lName').value.trim(), em = f.querySelector('#lEmail').value.trim(), ms = f.querySelector('#lMsg').value.trim();
    if (n.length < 2 || !em.includes('@') || ms.length < 6) { st.textContent = 'Complete nombre, correo válido y mensaje.'; return; }
    st.textContent = `Solicitud preparada para ${n}. Validación local completada.`;
    f.reset();
  });
})();