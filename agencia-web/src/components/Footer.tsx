import React, { useEffect, useRef, useState } from 'react';
import { Hexagon, Mail, MapPin, MessageCircle, X } from 'lucide-react';
import { AGENCY_CONFIG } from '../config/agency';
import { Lang } from '../data/demos';
import { TRANSLATIONS } from '../data/translations';

interface FooterProps {
  lang: Lang;
}

type LegalTopic = 'terms' | 'privacy' | 'cookies';

export const Footer: React.FC<FooterProps> = ({ lang }) => {
  const t = TRANSLATIONS[lang].footer;
  const tNav = TRANSLATIONS[lang].nav;
  const tServices = TRANSLATIONS[lang].services.items;
  const [legalModal, setLegalModal] = useState<LegalTopic | null>(null);
  const legalDialogRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    if (!legalModal) return;
    legalDialogRef.current?.focus();
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setLegalModal(null);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [legalModal]);

  return (
    <footer className="relative z-10 overflow-hidden border-t border-white/10 bg-[#05060A] pt-16 pb-12">
      {/* Discreet VANTIX luminous horizon arc */}
      <div
        aria-hidden="true"
        className="vantix-horizon-glow pointer-events-none absolute inset-x-0 top-0 mx-auto h-40 max-w-4xl rounded-full bg-gradient-to-r from-transparent via-[#38BDF8]/20 to-transparent blur-3xl"
      />
      <svg
        aria-hidden="true"
        viewBox="0 0 1440 80"
        preserveAspectRatio="none"
        className="pointer-events-none absolute inset-x-0 top-0 h-16 w-full opacity-45"
      >
        <defs>
          <linearGradient id="vantix-arc" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor="rgba(34,211,238,0)" />
            <stop offset="50%" stopColor="rgba(56,189,248,0.65)" />
            <stop offset="100%" stopColor="rgba(34,211,238,0)" />
          </linearGradient>
        </defs>
        <path
          d="M 0 60 Q 720 0 1440 60"
          fill="none"
          stroke="url(#vantix-arc)"
          strokeWidth="1.5"
        />
      </svg>

      <div className="relative mx-auto max-w-7xl px-5 sm:px-8 md:px-12">
        <div className="grid grid-cols-1 gap-10 md:grid-cols-2 lg:grid-cols-12">
          {/* Identity */}
          <div className="lg:col-span-4">
            <div className="flex items-center gap-2.5">
              <div className="flex h-8 w-8 items-center justify-center rounded-lg border border-[#22D3EE]/30 bg-[#0B0F1A]">
                <Hexagon className="h-4 w-4 text-[#22D3EE]" strokeWidth={1.8} />
              </div>
              <span className="font-display text-lg font-semibold tracking-tight text-white">
                {AGENCY_CONFIG.brandName}
              </span>
              <span className="font-mono text-[10px] uppercase tracking-[0.22em] text-[#38BDF8]">
                {AGENCY_CONFIG.brandTag}
              </span>
            </div>
            <p className="mt-4 max-w-sm text-xs leading-relaxed text-white/60">
              {t.description}
            </p>
          </div>

          {/* Navigation */}
          <div className="lg:col-span-2">
            <h3 className="font-mono text-[11px] uppercase tracking-wider text-white/85">
              {t.navTitle}
            </h3>
            <ul className="mt-3.5 space-y-2.5 text-xs text-white/60">
              <li>
                <a href="#services" className="transition-colors hover:text-[#22D3EE]">
                  {tNav.services}
                </a>
              </li>
              <li>
                <a href="#process" className="transition-colors hover:text-[#22D3EE]">
                  {tNav.process}
                </a>
              </li>
              <li>
                <a href="#demos" className="transition-colors hover:text-[#22D3EE]">
                  {tNav.demos}
                </a>
              </li>
              <li>
                <a href="#commercial" className="transition-colors hover:text-[#22D3EE]">
                  {tNav.commercial}
                </a>
              </li>
              <li>
                <a href="#contact" className="transition-colors hover:text-[#22D3EE]">
                  {tNav.contact}
                </a>
              </li>
            </ul>
          </div>

          {/* Services */}
          <div className="lg:col-span-3">
            <h3 className="font-mono text-[11px] uppercase tracking-wider text-white/85">
              {t.servicesTitle}
            </h3>
            <ul className="mt-3.5 space-y-2 text-xs text-white/60">
              {tServices.map((srv) => (
                <li key={srv.id}>
                  <a href="#services" className="transition-colors hover:text-[#22D3EE]">
                    {srv.title}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Contact & Legal */}
          <div className="lg:col-span-3">
            <h3 className="font-mono text-[11px] uppercase tracking-wider text-white/85">
              {t.contactTitle}
            </h3>
            <ul className="mt-3.5 space-y-2.5 text-xs text-white/65">
              <li className="flex items-center gap-2">
                <Mail className="h-3.5 w-3.5 text-[#22D3EE]" />
                <a
                  href={`mailto:${AGENCY_CONFIG.contactEmail}`}
                  className="transition-colors hover:text-white"
                >
                  {AGENCY_CONFIG.contactEmail}
                </a>
              </li>
              <li className="flex items-center gap-2">
                <MessageCircle className="h-3.5 w-3.5 text-[#10B981]" />
                <a href="#contact" className="transition-colors hover:text-white">
                  WhatsApp Directo
                </a>
              </li>
              <li className="flex items-center gap-2">
                <MapPin className="h-3.5 w-3.5 text-[#38BDF8]" />
                <span>{AGENCY_CONFIG.regionLabel[lang]}</span>
              </li>
            </ul>

            <h3 className="mt-6 font-mono text-[11px] uppercase tracking-wider text-white/85">
              {t.legalTitle}
            </h3>
            <div className="mt-2.5 flex flex-wrap gap-3 text-xs text-white/70">
              {(['terms', 'privacy', 'cookies'] as LegalTopic[]).map((topic) => (
                <button
                  key={topic}
                  type="button"
                  onClick={() => setLegalModal(topic)}
                  className="underline-offset-4 transition-colors hover:text-white hover:underline"
                >
                  {t.legalLinks[topic]}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="mt-12 border-t border-white/10 pt-6 text-center text-xs text-white/65 sm:text-left">
          © {new Date().getFullYear()} {AGENCY_CONFIG.legalName || `${AGENCY_CONFIG.brandName} ${AGENCY_CONFIG.brandTag}`}
          {AGENCY_CONFIG.legalTaxId ? ` · ${AGENCY_CONFIG.legalTaxId}` : ''}
          {AGENCY_CONFIG.legalAddress ? ` · ${AGENCY_CONFIG.legalAddress}` : ''}
          {' · '}
          {t.rights}
        </div>
      </div>

      {/* Legal Notice Modal */}
      {legalModal && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={t.legalLinks[legalModal]}
          className="fixed inset-0 z-[80] flex items-center justify-center bg-[#05060A]/85 p-4 backdrop-blur-md"
          onClick={() => setLegalModal(null)}
        >
          <div
            ref={legalDialogRef}
            tabIndex={-1}
            onClick={(e) => e.stopPropagation()}
            className="vantix-surface w-full max-w-lg rounded-2xl p-6 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#22D3EE]"
          >
            <div className="flex items-center justify-between gap-4 border-b border-white/10 pb-3">
              <h4 className="font-display text-lg font-semibold text-white">
                {t.legalLinks[legalModal]}
              </h4>
              <button
                type="button"
                onClick={() => setLegalModal(null)}
                aria-label={t.legalModalClose}
                className="rounded-lg p-1 text-white/60 hover:bg-white/10 hover:text-white"
              >
                <X className="h-4 w-4" />
              </button>
            </div>
            <p className="mt-4 text-sm leading-relaxed text-white/75">
              {t.legalContent[legalModal]}
            </p>
            <div className="mt-6 flex justify-end">
              <button
                type="button"
                onClick={() => setLegalModal(null)}
                className="rounded-xl bg-white px-4 py-2 text-xs font-semibold text-[#05060A]"
              >
                {t.legalModalClose}
              </button>
            </div>
          </div>
        </div>
      )}
    </footer>
  );
};
