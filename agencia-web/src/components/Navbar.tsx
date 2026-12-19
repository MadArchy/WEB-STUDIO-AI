import React, { useEffect, useState } from 'react';
import { BookmarkCheck, Globe, Hexagon, Menu, X } from 'lucide-react';
import { AGENCY_CONFIG } from '../config/agency';
import { Lang } from '../data/demos';
import { TRANSLATIONS } from '../data/translations';

interface NavbarProps {
  lang: Lang;
  onToggleLang: () => void;
  selectedRefsCount: number;
}

export const Navbar: React.FC<NavbarProps> = ({
  lang,
  onToggleLang,
  selectedRefsCount,
}) => {
  const [mobileOpen, setMobileOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const t = TRANSLATIONS[lang].nav;

  useEffect(() => {
    const onScroll = () => {
      setScrolled(window.scrollY > 56);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  const navItems = [
    { href: '#services', label: t.services },
    { href: '#process', label: t.process },
    { href: '#demos', label: t.demos },
    { href: '#commercial', label: t.commercial },
    { href: '#contact', label: t.contact },
  ];

  return (
    <header
      className={`fixed inset-x-0 top-0 z-50 transition-all duration-300 ${
        scrolled ? 'px-4 pt-3 sm:px-6' : 'border-b border-white/10 bg-[#05060A]/65 backdrop-blur-xl'
      }`}
    >
      <div
        className={`mx-auto flex items-center justify-between transition-all duration-300 ${
          scrolled
            ? 'liquid-glass max-w-6xl rounded-full px-5 py-2.5 sm:px-6'
            : 'max-w-7xl px-5 py-4 sm:px-8 md:px-12'
        }`}
      >
        {/* VANTIX Identity */}
        <a
          href="#top"
          className="group flex items-center gap-2.5 text-white focus:outline-none focus-visible:ring-2 focus-visible:ring-[#22D3EE]"
        >
          <div className="flex h-8 w-8 items-center justify-center rounded-lg border border-[#22D3EE]/30 bg-[#0B0F1A]/90">
            <Hexagon className="h-4 w-4 text-[#22D3EE]" strokeWidth={1.8} />
          </div>
          <div className="flex items-baseline gap-2">
            <span className="font-display text-lg font-semibold tracking-tight text-white">
              {AGENCY_CONFIG.brandName}
            </span>
            <span className="hidden font-mono text-[10px] uppercase tracking-[0.22em] text-[#38BDF8]/80 sm:inline">
              {AGENCY_CONFIG.brandTag}
            </span>
          </div>
        </a>

        {/* Desktop Navigation */}
        <nav aria-label="Main navigation" className="hidden items-center gap-7 lg:flex">
          {navItems.map((item) => (
            <a
              key={item.href}
              href={item.href}
              className="text-sm text-white/75 transition-colors duration-200 hover:text-white"
            >
              {item.label}
            </a>
          ))}
        </nav>

        {/* Right Actions */}
        <div className="hidden items-center gap-2.5 lg:flex">
          {selectedRefsCount > 0 && (
            <a
              href="#references-engine"
              className="inline-flex items-center gap-1.5 rounded-full border border-[#22D3EE]/40 bg-[#22D3EE]/10 px-3 py-1.5 font-mono text-[11px] text-[#22D3EE] transition-colors hover:bg-[#22D3EE]/20"
            >
              <BookmarkCheck className="h-3.5 w-3.5" />
              <span>
                {t.referencesBtn} ({selectedRefsCount}/{AGENCY_CONFIG.maxVisualReferences})
              </span>
            </a>
          )}

          <button
            type="button"
            onClick={onToggleLang}
            title={t.langSwitchTitle}
            aria-label={`ES / EN — ${t.langSwitchTitle}`}
            className="inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-white/5 px-3 py-1.5 font-mono text-xs uppercase text-white transition-colors hover:border-[#22D3EE]/50 hover:bg-white/10"
          >
            <Globe className="h-3.5 w-3.5 text-[#22D3EE]" />
            <span className={lang === 'es' ? 'font-semibold text-white' : 'text-white/65'}>ES</span>
            <span className="text-white/40">/</span>
            <span className={lang === 'en' ? 'font-semibold text-white' : 'text-white/65'}>EN</span>
          </button>

          <a
            href="#contact"
            className="inline-flex items-center justify-center rounded-full bg-[#10B981] px-4 py-2 text-xs font-semibold text-[#05060A] transition-colors hover:bg-[#34D399]"
          >
            {t.ctaContact}
          </a>
        </div>

        {/* Mobile Controls */}
        <div className="flex items-center gap-2 lg:hidden">
          {selectedRefsCount > 0 && (
            <a
              href="#references-engine"
              aria-label={t.referencesBtn}
              className="inline-flex items-center gap-1 rounded-full border border-[#22D3EE]/40 bg-[#22D3EE]/10 px-2.5 py-1.5 font-mono text-[11px] text-[#22D3EE]"
            >
              <BookmarkCheck className="h-3.5 w-3.5" />
              <span>{selectedRefsCount}</span>
            </a>
          )}

          <button
            type="button"
            onClick={onToggleLang}
            aria-label={`${lang.toUpperCase()} — ${t.langSwitchTitle}`}
            className="inline-flex items-center gap-1 rounded-full border border-white/15 bg-white/5 px-2.5 py-1.5 font-mono text-[11px] uppercase text-white"
          >
            <Globe className="h-3.5 w-3.5 text-[#22D3EE]" />
            <span>{lang.toUpperCase()}</span>
          </button>

          <button
            type="button"
            onClick={() => setMobileOpen((prev) => !prev)}
            aria-label="Toggle Menu"
            aria-expanded={mobileOpen}
            className="flex h-9 w-9 items-center justify-center rounded-full border border-white/15 bg-white/5 text-white"
          >
            {mobileOpen ? <X className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
          </button>
        </div>
      </div>

      {/* Mobile Drawer */}
      {mobileOpen && (
        <div className="mx-auto mt-2 max-w-6xl rounded-2xl border border-white/15 bg-[#0B0F1A]/95 p-5 backdrop-blur-xl lg:hidden">
          <nav aria-label="Mobile navigation" className="flex flex-col gap-3.5">
            {navItems.map((item) => (
              <a
                key={item.href}
                href={item.href}
                onClick={() => setMobileOpen(false)}
                className="text-sm font-medium text-white/85 transition-colors hover:text-[#22D3EE]"
              >
                {item.label}
              </a>
            ))}
            <a
              href="#contact"
              onClick={() => setMobileOpen(false)}
              className="mt-2 inline-flex items-center justify-center rounded-xl bg-[#10B981] px-4 py-2.5 text-sm font-semibold text-[#05060A]"
            >
              {t.ctaContact}
            </a>
          </nav>
        </div>
      )}
    </header>
  );
};
