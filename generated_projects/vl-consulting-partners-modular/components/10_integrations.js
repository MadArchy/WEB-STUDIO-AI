/* Module 10: Interactive Filters, Accessible Modal, Mobile Menu & Form Validation */
(function () {
  // Mobile menu
  const toggle = document.getElementById('menuToggle');
  const drawer = document.getElementById('mobileDrawer');
  if (toggle && drawer) {
    toggle.addEventListener('click', () => {
      const open = drawer.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    drawer.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => {
      drawer.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    }));
  }

  // Publication category filter
  document.querySelectorAll('.filter-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.filter-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      const f = btn.dataset.filter;
      document.querySelectorAll('.pub-item').forEach((item) => {
        item.style.display = (f === 'all' || item.dataset.category === f) ? '' : 'none';
      });
    });
  });

  // Accessible detail modal
  const modal = document.getElementById('detailModal');
  const mBadge = document.getElementById('modalBadge');
  const mTitle = document.getElementById('modalTitle');
  const mBody = document.getElementById('modalBody');
  const mClose = document.getElementById('modalClose');
  const mCta = document.getElementById('modalCta');
  function closeModal() { modal?.classList.remove('open'); }
  document.querySelectorAll('.service-detail-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      if (!modal) return;
      mBadge.textContent = btn.dataset.badge || '';
      mTitle.textContent = btn.dataset.title || '';
      mBody.textContent = btn.dataset.full || '';
      modal.classList.add('open');
      mClose?.focus();
    });
  });
  mClose?.addEventListener('click', closeModal);
  mCta?.addEventListener('click', closeModal);
  modal?.addEventListener('click', (e) => { if (e.target === modal) closeModal(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });

  // Executive form validation & local brief preparation
  const form = document.getElementById('consultForm');
  const status = document.getElementById('formStatus');
  if (form && status) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = form.querySelector('#fName').value.trim();
      const org = form.querySelector('#fOrg').value.trim();
      const area = form.querySelector('#fArea').value;
      const notes = form.querySelector('#fNotes').value.trim();
      if (name.length < 2 || org.length < 2 || notes.length < 8) {
        status.className = 'form-status ok';
        status.style.borderColor = 'rgba(244,63,94,0.45)';
        status.style.background = 'rgba(244,63,94,0.12)';
        status.style.color = '#FECDD3';
        status.textContent = 'Complete nombre, organización y un breve resumen de su requerimiento (mínimo 8 caracteres).';
        return;
      }
      status.className = 'form-status ok';
      status.removeAttribute('style');
      status.textContent = `Solicitud validada para ${org} (${area}). Resumen ejecutivo listo para envío en entorno de producción confirmado.`;
      form.reset();
    });
  }
})();